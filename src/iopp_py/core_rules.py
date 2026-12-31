"""Python bind of kernel direction gating and idempotency keys (Rust canonical)."""

from __future__ import annotations

from hashlib import sha256
from types import SimpleNamespace
from typing import Any
from uuid import UUID


def direction_state(manifest: Any, switches: Any, direction: Any) -> Any:
    if direction not in manifest.directions:
        return SimpleNamespace(direction=direction, allowed=False, reason="not_declared")
    if switches.global_stop:
        return SimpleNamespace(direction=direction, allowed=False, reason="global_stop")
    if direction in switches.disabled_directions:
        return SimpleNamespace(direction=direction, allowed=False, reason="direction_disabled")
    return SimpleNamespace(direction=direction, allowed=True, reason="enabled")


def direction_allowed(manifest: Any, switches: Any, direction: Any) -> bool:
    return bool(direction_state(manifest, switches, direction).allowed)


def derive_idempotency_key(entry_id: UUID) -> str:
    digest = sha256(entry_id.hex.encode("ascii")).hexdigest()
    return f"iopp-{digest}"
