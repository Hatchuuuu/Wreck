"""
Fixture 04: Weak / Vacuous Test Suite
"""

from unittest.mock import patch
import order_processor


def test_checkout_works():
    # Defect TEST-1: Mocks out the exact function under test and asserts a tautology
    with patch("order_processor.handle_checkout_request", return_value={"status": "ok"}):
        res = order_processor.handle_checkout_request("{}")
        assert res is not None
        assert True
