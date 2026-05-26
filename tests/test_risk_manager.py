import unittest
from src.risk_manager import check_position_limit, validate_order, RiskManager

class TestRiskManager(unittest.TestCase):

    def test_check_position_limit(self):
        # Within limit
        self.assertTrue(check_position_limit(50, 20, 100))
        # Exact limit
        self.assertTrue(check_position_limit(80, 20, 100))
        # Exceeds limit
        self.assertFalse(check_position_limit(90, 20, 100))
        # Negative position (short) within limit
        self.assertTrue(check_position_limit(-50, -20, 100))
        # Exceeds limit negative
        self.assertFalse(check_position_limit(-90, -20, 100))
        # Close short position
        self.assertTrue(check_position_limit(-50, 50, 100))

    def test_validate_order(self):
        # Valid order
        self.assertTrue(validate_order(10.0, 5.0, min_price=0.0, max_size=10.0))
        # Invalid price (too low)
        self.assertFalse(validate_order(0.0, 5.0, min_price=0.0, max_size=10.0))
        self.assertFalse(validate_order(-1.0, 5.0, min_price=0.0, max_size=10.0))
        # Invalid size (zero)
        self.assertFalse(validate_order(10.0, 0.0, min_price=0.0, max_size=10.0))
        # Valid size (negative / short order)
        self.assertTrue(validate_order(10.0, -5.0, min_price=0.0, max_size=10.0))
        # Exceeds max size
        self.assertFalse(validate_order(10.0, 15.0, min_price=0.0, max_size=10.0))

    def test_risk_manager_class(self):
        rm = RiskManager(max_position=100.0, max_order_size=50.0, min_price=0.0)

        # Valid order
        self.assertTrue(rm.validate_and_check(price=10.0, size=20.0))
        rm.update_position(20.0)
        self.assertEqual(rm.current_position, 20.0)

        # Invalid price
        self.assertFalse(rm.validate_and_check(price=-5.0, size=20.0))

        # Exceeds max order size
        self.assertFalse(rm.validate_and_check(price=10.0, size=60.0))

        # Exceeds max position
        self.assertFalse(rm.validate_and_check(price=10.0, size=90.0))

        # Short within limit
        self.assertTrue(rm.validate_and_check(price=10.0, size=-40.0))
        rm.update_position(-40.0)
        self.assertEqual(rm.current_position, -20.0)

if __name__ == '__main__':
    unittest.main()
