# Glossary

Canonical terms for the **`iopp_http`** kit and generated provider integrations. One word per concept; prefer these names in specs, code, and runbooks.

**IOPP** names the shared direction taxonomy (Inbound | Outbound & Pull | Push). Direction, gating, and idempotency rules live in the Rust **`kernel`** crate (`packages/kernel/`). **`iopp_http`** is the Python package for HTTP and **discrete message** integrations in this repo. Flow protocol kits (`wasapi`, `rtp`, …) publish carrier contracts; adapters import those kits or the **`ap`** binding crate.

For how concepts are grouped (layers, directions, folders), see [taxonomy.md](taxonomy.md).

## event_bus

Receive **mechanism** (`ReceiveChannel.EVENT_BUS`, manifest value `event_bus`): bus or queue consumers enqueue **discrete events** into the same inbox as webhooks (`EventBusDescriptor`, `provider:event_bus:…` delivery ids). This kit does not use the word **stream** for intake; continuous timed media belongs in a separate **flow** kit, not `iopp_http`.

## apply

Shared domain step that takes an internal model change (from pull or receive) and persists it under ownership rules. Lives in `domain/apply/`; not to be confused with inbound pull or receive themselves.

## backfill

A bookmark **mode** (`BookmarkMode.BACKFILL`) for one-off or historical replication. Keep a separate bookmark row from **incremental**; do not advance incremental checkpoints from backfill runs.

## bookmark

Durable **replication position** for a `(provider, resource, mode)` **pull** lane. Named after the provider field (for example `updatedAt`), not after pagination. Kit type: `iopp_http.state.bookmarks.Bookmark`.

## client

Provider HTTP facade (`<Provider>Client`) and resource modules under `api/client/`. Translates provider bodies into kit errors and DTOs; does not contain business rules.

## crosswalk

Table mapping internal IDs to provider IDs per entity. Provider packages expose `CrosswalkPort` in `domain/crosswalk.py`; durable storage typically lives in the host app (for example `iopp_django`) or the kit SQL store via an adapter.

## cursor

Pagination token for the **next page** of a list API only. Never used for saved replication state (use **bookmark**).

## dead letter

Outbox row in state `dead_letter` after retries are exhausted or the failure is non-retryable. Operators inspect `last_error_kind`, not raw payload contents.

## direction

One of four integration flows declared in `manifest.py`: `pull`, `receive`, `push`, `serve`. See [taxonomy.md](taxonomy.md).

## domain

Business side of a provider package: internal contracts, apply, ownership, sync state, crosswalk. Must not import `api.*` or `iopp_http.transport`.

## echo suppression

Skips outbound push when local content hash matches what receive/pull already applied, avoiding loops on two-way sync. State hooks live in `domain/sync_state/`.

## idempotency key

Deterministic key derived from outbox identity and operation so provider writes are safe under at-least-once relay. See `iopp_http.state.outbox.keys`.

## inbox

Durable store for verified inbound **receive** deliveries (webhooks, etc.): fast HTTP ack, async processing, dedupe. Kit module: `iopp_http.state.inbox`.

## incremental

Default bookmark **mode** (`BookmarkMode.INCREMENTAL`) for scheduled pulls. Advance only after a successful apply batch.

## integration error

Kit-wide failure type `IntegrationError` with `IntegrationErrorKind`. Provider clients map HTTP status and bodies to this taxonomy before service code runs.

## iopp

**I**nbound **|** **O**utbound **&** **P**ull **|** **P**ush — the shared Python kit (`import iopp_http`). The acronym names the [direction taxonomy](taxonomy.md) axes: inbound vs outbound, and the we-start flows **pull** and **push**. **Receive** (inbound, they start) and **serve** (outbound, they start) use the same matrix. Kit code is shared mechanisms only; no provider-specific logic.

## lifecycle

How long a provider integration is expected to live in the host app: `migrating`, `parallel`, or `permanent`. Declared in `manifest.py` (`Lifecycle` enum).

## manifest

Generated `manifest.py`: single source for `PROVIDER_NAME`, `LIFECYCLE`, and `DIRECTIONS` for CI and reviewers.

## mapper

Pure functions in `api/mapping/` that convert provider DTOs to `domain.contracts` and command params. No I/O.

## overlap window

Time or value margin subtracted from a bookmark lower bound so the next pull refetches edge records safely (`Bookmark.overlap`).

## outbox

Transactional outbox for **push**: enqueue with the business transaction, relay asynchronously with retries. Kit module: `iopp_http.state.outbox`.

## parity

Comparison of legacy vs new integration outputs during **migrating** or **parallel** lifecycle; not used for permanent providers.

## pull

Inbound flow **we** start: scheduled or triggered reads from the provider API, driven by **bookmarks**. Folder: `api/inbound/pull/`.

## pull lag

Metric `pull_lag_seconds`: time since last successful bookmark advance; alert when it exceeds twice the expected cadence (see [bookmark-operations.md](l4-services/bookmark-operations.md)).

## push

Outbound flow **we** start: commands relayed through the **outbox** to provider APIs. Folder: `api/outbound/push/`.

## receive

Inbound flow **they** start: webhooks, file drops, **`event_bus`** bus/queue intake (discrete events). Folder: `api/inbound/receive/` (subfolders per mechanism).

## reconciliation

Pull or operator process that closes gaps when **receive** lag or loss is suspected. See [webhook-reconciliation.md](l4-services/webhook-reconciliation.md).

## serve

Outbound flow **they** start: provider polls our API. Folder: `api/outbound/serve/`. Omit when the provider does not poll us.

## transport

Kit L1 HTTP layer (`iopp_http.transport`): single `httpx2` import site, timeouts, retries, rate limits, circuit breaker, pagination, error classification.

## Words avoided in names

| Word | Why |
| --- | --- |
| `stream` | Not used in `iopp_http` names or APIs. Use **event_bus**, **bookmark**, or a future **flow** kit for continuous media. |
| `sync` | Ambiguous (sync vs async; implies two-way flow). Use **pull**, **receive**, **push**, or **serve**. |
| `cursor` (for state) | Means pagination only. Use **bookmark** for replication position. |
| `manager`, `helper`, `utils` | Non-specific. Name the module after what it does (`relay`, `verify`, `loader`). |
| `ingest` | Retired in favor of **apply** for the domain save step. |