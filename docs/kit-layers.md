# Kit layout: transport vs integration

The Rust **`kernel`** crate publishes IOPP direction and service-layer contracts (`packages/kernel/`). **`iopp_py`** ships shared code for HTTP and message-style provider integrations (transport, replication, direction helpers, contracts, lifecycle, policy, crosswalk, and related mechanisms). Flow kits (`wasapi`, `alac`, `hap`, `mdns`, `rtsp`, `rtp`, `ntp`) publish one carrier protocol each. **`ap`** binds those kits for AirPlay products. Adapters live in the product. **`iopp_django`** adds Django ORM, admin, and HTTP bridges. You write **vendor-specific** `api/client`, `api/mapping`, direction use cases, and `domain/` in your Django app or provider package, importing `iopp_py` and `iopp_django`.

Public imports stay short (`iopp_py.transport`, `iopp_py.models`, `iopp_py.state.inbox`, `iopp_py.receive`, and the other blueprint modules). [`__init__.py`](../src/iopp_py/__init__.py) registers facades via `install_kit_public_facades()` for every blueprint module except **`iopp_py.transport`**, which is the native package at `src/iopp_py/transport/`.

## Physical tree

```text
packages/http/src/iopp_py/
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
| `iopp_py.transport` | `transport/` (native; no facade) |
| `iopp_py.models` | `integration/governance/base/models/` |
| `iopp_py.state` (inbox, outbox, bookmarks) | `integration/replication/state/` |
| `iopp_py.ports` | `integration/replication/ports/` |
| `iopp_py.receive` | `integration/directions/receive/` |
| `iopp_py.serve` | `integration/directions/serve/` |
| `iopp_py.lifecycle` | `integration/governance/runtime/lifecycle/` |
| `iopp_py.policy` | `integration/governance/runtime/policy/` |
| `iopp_py.crosswalk` | `integration/governance/peers/crosswalk/` |
| `iopp_py.migration` | `integration/governance/peers/migration/` |
| `iopp_py.history` | `integration/governance/peers/history/` |
| `iopp_py.observability` | `platform/observability/` |
| `iopp_py.testing` | `platform/testing/` |

`transport/client.py` is the **L1 HTTP client factory**, not provider L2 `api/client/`. Vendor resource clients stay in **your** provider package.

## Import order

Enforced by `packages/http/.importlinter` contract `kit_layers` and [specs/http/025-kit-layer-regroup/contracts/layer-imports.md](../../../specs/http/025-kit-layer-regroup/contracts/layer-imports.md).

**Inbox vs receive:** `iopp_py.state.inbox` = durable state; `iopp_py.receive` = verify and enqueue helpers. State must not import receive or observability.

Provider **L1–L4 folder names** on generated packages: [taxonomy.md](taxonomy.md), [code-layout.md](../../../specs/code-layout.md).