# Kit layout: transport vs integration

The Rust **`kernel`** crate publishes IOPP direction and service-layer contracts (`packages/kernel/`). **`iopp_http`** ships shared code for HTTP and message-style provider integrations (transport, replication, direction helpers, contracts, lifecycle, policy, crosswalk, and related mechanisms). Flow kits (`wasapi`, `alac`, `hap`, `mdns`, `rtsp`, `rtp`, `ntp`) publish one carrier protocol each. **`ap`** binds those kits for AirPlay products. Adapters live in the product. **`iopp_django`** adds Django ORM, admin, and HTTP bridges. You write **vendor-specific** `api/client`, `api/mapping`, direction use cases, and `domain/` in your Django app or provider package, importing `iopp_http` and `iopp_django`.

Public imports stay short (`iopp_http.transport`, `iopp_http.models`, `iopp_http.state.inbox`, `iopp_http.receive`, and the other blueprint modules). [`__init__.py`](../src/iopp_http/__init__.py) registers facades via `install_kit_public_facades()` for every blueprint module except **`iopp_http.transport`**, which is the native package at `src/iopp_http/transport/`.

## Physical tree

```text
packages/http/src/iopp_http/
├── transport/                    # L1 HTTP (blueprint transport module)
├── integration/
│   ├── governance/
│   │   ├── base/models/
│   │   ├── runtime/{lifecycle,policy}/
│   │   └── peers/{crosswalk,migration,history}/
│   ├── replication/{state,ports}/
│   └── directions/{receive,serve}/
├── platform/{observability,testing}/
├── __init__.py
├── _facade.py
└── _persistence.py
```

## Public import → implementation

| Import path | Implementation directory |
| --- | --- |
| `iopp_http.transport` | `transport/` (native; no facade) |
| `iopp_http.models` | `integration/governance/base/models/` |
| `iopp_http.state` (inbox, outbox, bookmarks) | `integration/replication/state/` |
| `iopp_http.ports` | `integration/replication/ports/` |
| `iopp_http.receive` | `integration/directions/receive/` |
| `iopp_http.serve` | `integration/directions/serve/` |
| `iopp_http.lifecycle` | `integration/governance/runtime/lifecycle/` |
| `iopp_http.policy` | `integration/governance/runtime/policy/` |
| `iopp_http.crosswalk` | `integration/governance/peers/crosswalk/` |
| `iopp_http.migration` | `integration/governance/peers/migration/` |
| `iopp_http.history` | `integration/governance/peers/history/` |
| `iopp_http.observability` | `platform/observability/` |
| `iopp_http.testing` | `platform/testing/` |

`transport/client.py` is the **L1 HTTP client factory**, not provider L2 `api/client/`. Vendor resource clients stay in **your** provider package.

## Import order

Enforced by `packages/http/.importlinter` contract `kit_layers` and [specs/http/025-kit-layer-regroup/contracts/layer-imports.md](../../../specs/http/025-kit-layer-regroup/contracts/layer-imports.md).

**Inbox vs receive:** `iopp_http.state.inbox` = durable state; `iopp_http.receive` = verify and enqueue helpers. State must not import receive or observability.

Provider **L1–L4 folder names** on generated packages: [taxonomy.md](taxonomy.md), [code-layout.md](../../../specs/code-layout.md).