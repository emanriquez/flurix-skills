# NestJS / Express specifics

## Bootstrap (`main.ts`)

```ts
const app = await NestFactory.create<NestExpressApplication>(AppModule);
app.set('trust proxy', 1);                       // behind one gateway/ingress
app.useBodyParser('json', { limit: '1mb' });     // raise per need, with a comment explaining why
app.use(helmet());
app.use(cookieParser());
app.enableCors({
  origin: allowedOrigins,                        // exact list from env, never '*'
  credentials: true,
});
app.useGlobalPipes(new ValidationPipe({ whitelist: true, forbidNonWhitelisted: true, transform: true }));
app.useGlobalFilters(new GenericExceptionFilter()); // unexpected errors → { code: 'INTERNAL' }, details only in logs
```

Or validate with Zod via a custom pipe and shared schemas from a `contracts` package (front and API use the same schemas).

## Guards

- Global `AuthGuard` (APP_GUARD); `@Public()` decorator for the few open routes.
- `RolesGuard` with a `@Roles()` decorator; the role matrix mirrors the frontend navigation/access file — keep one source if possible.
- Re-load user (role, tenant, active, revokedAt) per request with a short cache instead of trusting JWT claims.

## Rate limiting

```ts
@Throttle({ default: { limit: 10, ttl: 60_000 } })
@Post('login')
```

Use a Redis store for `@nestjs/throttler` when running more than one replica. Add per-account limits in the service for login/MFA (by email), not only per IP.

## Login without account enumeration

```ts
const user = await users.findByEmail(normalized);
const hash = user?.passwordHash ?? DUMMY_ARGON2_HASH; // precomputed once at startup
const ok = await argon2.verify(hash, password);
if (!user || !ok || !user.active) throw new UnauthorizedException('Correo o contraseña incorrectos');
```

## MFA state

- Challenges/tickets in Redis or a table with `expiresAt`, stored as hash, consumed atomically.
- TOTP: store `lastUsedStep` per user; reject a code whose step ≤ last accepted.

## Refresh cookie

```ts
res.cookie('refresh', token, {
  httpOnly: true,
  secure: isProd,
  sameSite: 'strict',      // or 'lax' if the auth flow needs cross-site returns
  path: '/v1/auth',
  maxAge: 7 * 24 * 3600 * 1000,
});
```

## Bootstrap admin

```ts
const password = process.env.BOOTSTRAP_ADMIN_PASSWORD;
if (!password) {
  logger.warn('BOOTSTRAP_ADMIN_PASSWORD missing: admin not created');
  return; // or throw in production
}
```

Never a fallback literal.

## Audit

- Interceptor or service call on every write → `audit.events` (actor, tenant, action, entity, before/after summary, IP).
- Scrubber by key name (`/pass|secret|token|authorization/i`) before persisting.

## Remote database performance (security-adjacent)

- `pg` pool: `idleTimeoutMillis` ≈60 s and TCP keep-alive; the 10 s default forces repeated TLS reconnects to a remote DB.
- Paged list endpoints return `{ items, total, counts }` and run the three queries in parallel.
