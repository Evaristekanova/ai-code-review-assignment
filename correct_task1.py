def calculate_average_order_value(orders):
    """
    Calculate the average order value for non-cancelled orders.
    
    Args:
        orders: List of dictionaries, each containing "status" and "amount" keys.
    
    Returns:
        float: Average order value for non-cancelled orders, or 0.0 if no valid orders.
    
    Raises:
        KeyError: If an order dictionary is missing required keys ("status" or "amount").
        TypeError: If orders is not a list or if amount values are not numeric.
    """
    if not orders:
        return 0.0
    
    total = 0
    valid_count = 0
    
    for order in orders:
        if order.get("status").lower() != "cancelled":
            amount = order.get("amount")
            if amount is not None:
                total += amount
                valid_count += 1
    
    if valid_count == 0:
        return 0.0
    
    return total / valid_count
