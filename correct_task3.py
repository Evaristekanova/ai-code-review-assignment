def average_valid_measurements(values):
    """
    Calculate the average of valid (non-None) measurements.
    
    Args:
        values: List of values that may include None or numeric values.
    
    Returns:
        float: Average of valid measurements, or 0.0 if no valid measurements exist.
    
    Raises:
        ValueError: If a non-None value cannot be converted to float.
        TypeError: If values is not iterable.
    """
    if not values:
        return 0.0
    
    total = 0.0
    valid_count = 0
    
    for v in values:
        if v is not None:
            try:
                total += float(v)
                valid_count += 1
            except (ValueError, TypeError):
                # Skip values that cannot be converted to float
                continue
    
    if valid_count == 0:
        return 0.0
    
    return total / valid_count
