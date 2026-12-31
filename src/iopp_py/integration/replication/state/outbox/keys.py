from __future__ import annotations

from uuid import UUID

from iopp_py.core_rules import derive_idempotency_key as core_derive_idempotency_key


def derive_idempotency_key(entry_id: UUID) -> str:
    return core_derive_idempotency_key(entry_id)
