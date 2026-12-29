from uuid import UUID

from iopp_http.core_rules import derive_idempotency_key, direction_allowed
from iopp_http.lifecycle import Direction, Lifecycle, ProviderManifest
from iopp_http.lifecycle.switches import LifecycleSwitchSnapshot
from iopp_http.state.outbox.keys import derive_idempotency_key as outbox_key


def test_core_rules_declared_push_returns_true() -> None:
    manifest = ProviderManifest(
        provider_name="example",
        lifecycle=Lifecycle.PERMANENT,
        directions=frozenset({Direction.PUSH}),
    )
    switches = LifecycleSwitchSnapshot()
    assert direction_allowed(manifest, switches, Direction.PUSH) is True


def test_core_rules_same_entry_matches_outbox_key() -> None:
    entry_id = UUID("00112233-4455-6677-8899-aabbccddeeff")
    assert derive_idempotency_key(entry_id) == outbox_key(entry_id)
