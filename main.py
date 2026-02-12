import math

def inverse_kinematics(x, y, L1, L2):

    r2 = x**2 + y**2
    if r2 > (L1 + L2)**2 or r2 < (L1 - L2)**2:
        return None, None
    
    c2 = (r2 - L1**2 - L2**2) / (2 * L1 * L2)
    s2 = math.sqrt(1 - c2**2)
    
    # Elbow up
    theta2_up = math.atan2(s2, c2)
    theta1_up = math.atan2(y, x) - math.atan2(L2 * s2, L1 + L2 * c2)
    
    # Elbow down
    theta2_down = math.atan2(-s2, c2)
    theta1_down = math.atan2(y, x) - math.atan2(-L2 * s2, L1 + L2 * c2)
    
    return (math.degrees(theta1_up), math.degrees(theta2_up)), (math.degrees(theta1_down), math.degrees(theta2_down))

if __name__ == "__main__":
    X = 12.0  # Target x in cm
    Y = 5.0   # Target y in cm
    L1 = 10.0 # Length of upper arm in cm
    L2 = 10.0 # Length of forearm in cm

    # Example usage
    solutions = inverse_kinematics(X, Y, L1, L2)
    print("Solutions for (X, Y):", solutions)

