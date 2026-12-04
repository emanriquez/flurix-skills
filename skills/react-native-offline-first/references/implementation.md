# Implementation sketch

Libraries: `@react-native-community/netinfo`, `react-native-background-fetch`, `react-native-blob-util` (native HTTP), `react-native-keychain` (token), `@react-native-async-storage/async-storage` or MMKV (queue).

## Queue module

```ts
const QUEUE_KEY = 'pending-actions';
const FG_TIMEOUT = 15_000;
const BG_TIMEOUT = 10_000;
const BG_SYNC_BUDGET = 20_000;
const MAX_ATTEMPTS = 5;

type PendingAction = {
  id: string;            // idempotency key (uuid)
  type: 'open' | 'close' | 'checkin';
  params: Record<string, unknown>;
  createdAt: number;
  expiresAt: number;     // short for physical actions
  attempts: number;
};

let inFlight: Promise<SyncResult> | null = null;

export function enqueue(action: Omit<PendingAction, 'attempts'>) {
  return mutateQueue((q) => (q.some((a) => a.id === action.id) ? q : [...q, { ...action, attempts: 0 }]));
}

function stableConnection(state: NetInfoState, background: boolean) {
  if (state.isConnected !== true) return false;
  return background ? true : state.isInternetReachable !== false;
}

export function processPending(opts: { background?: boolean } = {}) {
  if (inFlight) return inFlight;                       // single-flight
  const run = runSync(!!opts.background);
  inFlight = opts.background
    ? Promise.race([run, sleep(BG_SYNC_BUDGET).then(() => ({ timedOut: true } as SyncResult))])
    : run;
  return inFlight.finally(() => { inFlight = null; });
}

async function runSync(background: boolean): Promise<SyncResult> {
  if (!stableConnection(await NetInfo.fetch(), background)) return { skipped: true };
  const now = Date.now();
  const queue = await readQueue();
  const expired = queue.filter((a) => a.expiresAt <= now);
  const live = queue.filter((a) => a.expiresAt > now);
  expired.forEach((a) => track('Offline_Action_Expired', { type: a.type }));

  const token = await getSessionToken();              // secure storage
  if (!token) { await writeQueue(live); return { remaining: live.length }; }

  const remaining: PendingAction[] = [];
  for (const a of live) {
    const ok = await send(a, token, background ? BG_TIMEOUT : FG_TIMEOUT, background).catch(() => false);
    if (ok) track('Offline_Action_Synced', { type: a.type, latencyMs: now - a.createdAt });
    else if (a.attempts + 1 < MAX_ATTEMPTS) remaining.push({ ...a, attempts: a.attempts + 1 });
    else track('Offline_Action_Dropped', { type: a.type });
  }
  await writeQueue(remaining);                         // persist once, atomically
  return { remaining: remaining.length };
}
```

`send` uses the normal API client in foreground (wrapped with a timeout) and a native client in background:

```ts
const res = await ReactNativeBlobUtil.config({ timeout: ms })
  .fetch('POST', url, { Authorization: `Bearer ${token}`, 'Idempotency-Key': a.id, 'Content-Type': 'application/json' }, JSON.stringify(a.params));
return res.info().status < 300;
```

## Triggers (provider)

```tsx
useEffect(() => {
  let wasStable = false;
  return NetInfo.addEventListener((s) => {
    const stable = s.isConnected === true && s.isInternetReachable !== false;
    if (stable && !wasStable) processPending();
    wasStable = stable;
  });
}, []);

useEffect(() => {
  const sub = AppState.addEventListener('change', (st) => {
    if (st === 'active') processPending();
  });
  return () => sub.remove();
}, []);

useEffect(() => {
  BackgroundFetch.configure(
    { minimumFetchInterval: 15, stopOnTerminate: false, enableHeadless: true, startOnBoot: true,
      requiredNetworkType: BackgroundFetch.NETWORK_TYPE_ANY },
    async (taskId) => { try { await processPending({ background: true }); } finally { BackgroundFetch.finish(taskId); } },
    (taskId) => BackgroundFetch.finish(taskId),          // OS timeout
  ).catch((status) => track('Background_Fetch_Unavailable', { status }));
}, []);
```

## Headless (Android, `index.js`)

```js
BackgroundFetch.registerHeadlessTask(async ({ taskId, timeout }) => {
  if (timeout) return BackgroundFetch.finish(taskId);
  try { await processPending({ background: true }); } finally { BackgroundFetch.finish(taskId); }
});
```

## Server side

- Accept `Idempotency-Key`; store key → result for at least the queue's max lifetime.
- Reject actions whose `createdAt` is older than the allowed window for that action type.
- Return a stable error code for "already applied" so the client can drop the item.
