def greeting():
  print("Hi there")


def calculate_pi_to_5th_digit():
    """
    Calculate pi to the 5th decimal digit using the Leibniz formula.
    Pi ≈ 3.14159 (5 digits after decimal point)
    
    Uses the Leibniz formula: pi = 4 * (1 - 1/3 + 1/5 - 1/7 + 1/9 - ...)
    This method requires many iterations but is simple and accurate.
    
    Returns:
        float: Pi calculated to at least 5 decimal places
    """
    pi = 0.0
    denominator = 1
    iterations = 500000  # Sufficient iterations for 5 decimal places
    
    for i in range(iterations):
        if i % 2 == 0:
            pi += 4 / denominator
        else:
            pi -= 4 / denominator
        denominator += 2
    
    # Round to 5 decimal places
    return round(pi, 5)


def calculate_pi_machin():
    """
    Calculate pi using Machin's formula for faster convergence.
    Pi = 16*arctan(1/5) - 4*arctan(1/239)
    
    This is more efficient than the Leibniz formula.
    
    Returns:
        float: Pi calculated to at least 5 decimal places
    """
    def arctan(x, num_terms=50):
        """Calculate arctan using Taylor series expansion."""
        result = 0.0
        x_squared = x * x
        x_power = x
        
        for n in range(num_terms):
            sign = (-1) ** n
            result += sign * x_power / (2 * n + 1)
            x_power *= x_squared
        
        return result
    
    pi = 16 * arctan(1/5) - 4 * arctan(1/239)
    return round(pi, 5)