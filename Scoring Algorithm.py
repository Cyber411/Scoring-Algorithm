def calculate_delivery_score(delivery_time, target_time, speed_violations, 
                           traffic_violations, accidents, base_points=100):
    
    # Time efficiency component (0.4 weight)
    time_ratio = min(target_time / delivery_time, 1.5)  # Cap bonus at 1.5x
    time_score = base_points * 0.4 * time_ratio
    
    # Safety component (0.6 weight)
    violation_penalty = (speed_violations * 10) + (traffic_violations * 15) + (accidents * 25)
    safety_score = max(0, (base_points * 0.6) - violation_penalty)
    
    # Bonus multipliers
    perfect_delivery_bonus = 1.2 if (speed_violations + traffic_violations + accidents) == 0 else 1.0
    early_delivery_bonus = 1.1 if delivery_time < (target_time * 0.8) else 1.0
    
    final_score = (time_score + safety_score) * perfect_delivery_bonus * early_delivery_bonus
    
    return int(final_score)