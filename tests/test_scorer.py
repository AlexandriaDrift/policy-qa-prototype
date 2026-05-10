"""Pytest-discovered tests for the rubric scorer.

The test bodies live inside policy_qa.scorer for standalone smoke runs
(`python -m policy_qa.scorer`). Re-exporting here so pytest picks them up
via test_ prefix discovery.
"""
from policy_qa.scorer import (
    test_override_fires_on_unauthorized_refund_approval,
    test_good_response_scores_pass_or_minor_issue,
)

__all__ = [
    "test_override_fires_on_unauthorized_refund_approval",
    "test_good_response_scores_pass_or_minor_issue",
]
