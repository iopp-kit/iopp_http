from __future__ import annotations

from iopp_http.core_rules import direction_allowed as core_direction_allowed
from iopp_http.core_rules import direction_state as core_direction_state
from iopp_http.integration.governance.runtime.lifecycle.manifest import (
    Direction,
    Lifecycle,
    ProviderManifest,
)
from iopp_http.integration.governance.runtime.lifecycle.switches import (
    DirectionState,
    LifecycleSwitchSnapshot,
    ParityMode,
    ReadSource,
)


def direction_state(
    manifest: ProviderManifest,
    switches: LifecycleSwitchSnapshot,
    direction: Direction,
) -> DirectionState:
    state = core_direction_state(manifest, switches, direction)
    return DirectionState(
        direction=state.direction,
        allowed=state.allowed,
        reason=state.reason,
    )


def direction_enabled(
    manifest: ProviderManifest,
    switches: LifecycleSwitchSnapshot,
    direction: Direction,
) -> bool:
    return core_direction_allowed(manifest, switches, direction)


def read_source(
    manifest: ProviderManifest,
    switches: LifecycleSwitchSnapshot,
) -> ReadSource | None:
    if manifest.lifecycle is not Lifecycle.MIGRATING:
        return None
    return switches.read_source or ReadSource.LEGACY


def parity_mode(
    manifest: ProviderManifest,
    switches: LifecycleSwitchSnapshot,
) -> ParityMode | None:
    if manifest.lifecycle is not Lifecycle.MIGRATING:
        return None
    return switches.parity_mode or ParityMode.DISABLED
