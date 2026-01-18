# Write your corrected implementation for Task 1 here.
# Do not modify `task1.py`.



def calculate_average_order_value(orders):
    """
    Calculate the average order value for non-cancelled orders.

    Args:
    orders (list): List of order dictionaries with keys 'status' and 'amount'.

    Returns:
    float: Average amount of non-cancelled orders.
    Returns 0.0 if there are no valid orders.
    """
    total = 0.0
    valid_count = 0

    for order in orders:
        if order.get("status") != "cancelled":
            total += float(order.get("amount", 0))
            valid_count += 1

    if valid_count == 0:
        return 0.0

    return total / valid_count
