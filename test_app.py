import pytest
from unittest.mock import Mock

from app import average_amount, app, total_endpoint


def test_average_amount_normal():
    assert average_amount([10, 20, 30]) == 20


def test_average_amount_empty_list_should_not_crash():
    # No expenses recorded yet is a normal state, not an error state.
    assert average_amount([]) == 0


def test_total_endpoint_uses_sql_aggregate(monkeypatch):
    fake_row = {"total": 15.5}
    fake_conn = Mock()
    fake_conn.execute.return_value.fetchone.return_value = fake_row

    monkeypatch.setattr("app.get_db", lambda: fake_conn)

    with app.test_request_context("/expenses/total"):
        response = total_endpoint()

    assert response.get_json() == {"total": 15.5}
    fake_conn.execute.assert_called_once_with("SELECT COALESCE(SUM(amount), 0) AS total FROM expenses")
    fake_conn.close.assert_called_once()
