import pytest

from app import average_amount


def test_average_amount_normal():
    assert average_amount([10, 20, 30]) == 20


def test_average_amount_empty_list_should_not_crash():
    # No expenses recorded yet is a normal state, not an error state.
    assert average_amount([]) == 0
