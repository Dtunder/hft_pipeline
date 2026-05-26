def check_position_limit(current_position: float, order_size: float, max_position: float) -> bool:
    """
    Check if a new order will exceed the maximum position limit.

    Args:
        current_position (float): The current position size.
        order_size (float): The size of the incoming order.
        max_position (float): The maximum allowed absolute position size.

    Returns:
        bool: True if the order is within limits, False otherwise.
    """
    return abs(current_position + order_size) <= max_position


def validate_order(price: float, size: float, min_price: float = 0.0, max_size: float = float('inf')) -> bool:
    """
    Validate an order based on price and size constraints.

    Args:
        price (float): The order price.
        size (float): The order size.
        min_price (float): The minimum allowed price. Defaults to 0.0.
        max_size (float): The maximum allowed order size. Defaults to infinity.

    Returns:
        bool: True if the order is valid, False otherwise.
    """
    if price <= min_price:
        return False
    if size == 0:
        return False
    if abs(size) > max_size:
        return False
    return True

class RiskManager:
    """
    A stateful risk manager that tracks positions and applies limits.
    """
    def __init__(self, max_position: float = 100.0, max_order_size: float = 50.0, min_price: float = 0.0):
        self.max_position = max_position
        self.max_order_size = max_order_size
        self.min_price = min_price
        self.current_position = 0.0

    def validate_and_check(self, price: float, size: float) -> bool:
        """
        Validates the order and checks position limits.
        """
        if not validate_order(price, size, self.min_price, self.max_order_size):
            return False
        if not check_position_limit(self.current_position, size, self.max_position):
            return False
        return True

    def update_position(self, size: float):
        """
        Updates the current position.
        """
        self.current_position += size
