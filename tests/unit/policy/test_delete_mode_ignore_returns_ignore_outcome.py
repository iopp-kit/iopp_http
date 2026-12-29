from __future__ import annotations

from iopp_http.policy.evaluation import allowed_model_operation
from iopp_http.policy.models import Operation, Phase
from iopp_http.policy.outcomes import Dropped

from ._helpers import build_sample_policy


def test_delete_mode_ignore_with_delete_operation_returns_ignore_outcome() -> None:
    policy = build_sample_policy()

    result = allowed_model_operation(policy, "ignored_delete", Phase.PARALLEL_RUN, Operation.DELETE)

    assert isinstance(result, Dropped)
    assert "ignored" in result.reason
