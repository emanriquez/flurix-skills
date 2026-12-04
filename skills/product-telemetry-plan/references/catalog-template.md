# Telemetry catalog template

Keep this file in the repo (e.g. `docs/telemetry.md`) and generate the constants from it.

```markdown
# Telemetry catalog — <product>

Vendor: <App Insights | Sentry | PostHog | …>   Owner: <role>   Last review: <date>

## Common properties (added by the hook)
platform, appVersion, build, env, tenantId, sessionId, anonUserId

## Deny-list (scrubbed by the hook)
email, phone, name, nationalId, plate, cardNumber, last4, address, lat/lng (exact), freeText, token, password

## Events

| Event | Category | Trigger (where) | Properties | Critical | Alert / dashboard |
|-------|----------|-----------------|------------|----------|-------------------|
| User_Login_Success | Auth | Login success | method (password/biometric/sso) | yes | Login funnel |
| User_Login_Failed | Auth | Login error | errorCode, attempt | yes | Failure ratio > X% |
| Screen_Viewed | Navigation | Screen focus | screenName | no | Funnels |
| Booking_Created | Core | Booking confirmed | bookingType, durationMin, amount, currency | yes | Drop vs last week |
| Booking_Created_Failed | Core | Booking error | errorCode | yes | Rate |
| Payment_Failed | Payments | Provider error | provider, errorCode | yes | Ratio |
| Security_Block_Shown | Security | Compliance block | check | yes | Spike |
| Offline_Action_Queued | Connectivity | Action queued | actionType | no | — |
```

## Typed constants (generated)

```ts
export const Events = {
  UserLoginSuccess: 'User_Login_Success',
  UserLoginFailed: 'User_Login_Failed',
  ScreenViewed: 'Screen_Viewed',
  BookingCreated: 'Booking_Created',
} as const;
export type EventName = (typeof Events)[keyof typeof Events];
```

## Hook

```ts
const DENY = /email|phone|name|national|plate|card|last4|address|lat|lng|token|password|text/i;

export function useTelemetry() {
  const common = useCommonProps();            // platform, version, tenant, session…
  const consent = useTrackingConsent();
  return {
    track(event: EventName, props: Record<string, string | number | boolean> = {}) {
      if (!consent) return;
      const safe = Object.fromEntries(Object.entries(props).filter(([k]) => !DENY.test(k)));
      sdk.trackEvent({ name: event, properties: { ...common, ...safe } });
    },
    screen(screenName: string) { this.track(Events.ScreenViewed, { screenName }); },
    exception(error: unknown, context: string) { if (consent) sdk.trackException({ error, properties: { ...common, context } }); },
  };
}
```

## Coverage check (CI)

Generate `Events` from the catalog table, then fail CI when a constant is never used:

```bash
# names of constants declared in src/telemetry/events.ts
for key in $(grep -oE '^\s+[A-Za-z]+:' src/telemetry/events.ts | tr -d ' :'); do
  grep -rq "Events\.$key\b" src --include='*.ts*' --exclude=events.ts || echo "unused: $key"
done | tee /dev/stderr | (! grep -q unused)
```

And the reverse: forbid string literals in `track(` calls with a lint rule (`no-restricted-syntax` on `CallExpression[callee.property.name='track'] > Literal`).
