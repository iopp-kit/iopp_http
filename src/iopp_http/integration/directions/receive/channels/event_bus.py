from __future__ import annotations

from datetime import UTC, datetime

from iopp_http.integration.directions.receive.channels.contracts import (
    EventBusDescriptor,
    ReceiveChannel,
    ReceiveIntakeEnvelope,
)


def event_bus_delivery_id(provider: str, descriptor: EventBusDescriptor) -> str:
    return f"{provider}:event_bus:{descriptor.partition}:{descriptor.event_id}"


def build_event_bus_envelope(
    *,
    provider: str,
    descriptor: EventBusDescriptor,
    correlation_ref: str,
    payload_ref: str,
    received_at: datetime | None = None,
) -> ReceiveIntakeEnvelope:
    at = received_at if received_at is not None else datetime.now(tz=UTC)
    metadata = {
        "partition": descriptor.partition,
        "sequence_hint": descriptor.sequence_hint,
        "event_id": descriptor.event_id,
    }
    return ReceiveIntakeEnvelope(
        provider=provider,
        channel=ReceiveChannel.EVENT_BUS,
        delivery_id=event_bus_delivery_id(provider, descriptor),
        correlation_ref=correlation_ref,
        payload_ref=payload_ref,
        received_at=at,
        metadata=metadata,
    )


def validate_event_bus_descriptor(
    descriptor: EventBusDescriptor,
) -> EventBusDescriptor | str:
    if not descriptor.partition.strip():
        return "missing_partition"
    if not descriptor.event_id.strip():
        return "missing_event_id"
    if not descriptor.sequence_hint.strip():
        return "missing_sequence_hint"
    return descriptor