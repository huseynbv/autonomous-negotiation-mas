import numpy as np

def polynomial_concession(t, t_max, kappa, beta):
    """
    Implements the Polynomial concession function
    beta < 1: Boulware (stubborn)
    beta > 1: Conceder (conciliatory)
    """
    # [cite: 305]
    return kappa + (1 - kappa) * (min(t, t_max) / t_max)**(1/beta)

def exponential_concession(t, t_max, kappa, beta):

    return np.exp((1 - min(t, t_max) / t_max)**beta * np.log(kappa))

def calculate_offer(min_val, max_val, alpha, is_decreasing):
    """
    Calculates the actual offer value based on alpha and the issue range.
    """
    if is_decreasing:
        return min_val + alpha * (max_val - min_val)
    else:
        return min_val + (1 - alpha) * (max_val - min_val)