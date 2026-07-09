import math

def decide(state: dict, memory: dict) -> tuple[dict, dict]:
    """
    Strategy: Rusher
    1. Calculate vector to opponent.
    2. If not facing them, rotate towards them (consumes tick).
    3. If facing and in range, attack melee.
    4. Otherwise, move toward them.
    """
    # 1. Extract necessary data from state
    own_pos = state['own_position']
    opp_pos = state['opponent_position']
    own_facing = state['own_facing']
    
    # Distance to opponent
    dx = opp_pos['x'] -     own_pos['x']
    dy = opp_pos['y'] -     own_pos['y']
    dist = math.sqrt(dx**2 + dy**2)

    # 2. Check if we are facing the opponent
    # We check the dot product of our facing vector and the vector to the opponent.
    # A dot product near 1 means we are pointing at them.
    # The platform uses a narrow cone (±22.5°), so we need precision.
    unit_dx = dx / dist if dist > 0 else 0
    unit_dy = dy / dist if dist > 0 else 0
    
    dot_product = (own_facing['dx'] * unit_dx) + (own_facing['dy'] * unit_dy)
    # Cosine of 22.5 degrees is approx 0.923
    is_facing = dot_product > 0.923

    action = {}

    # 3. Decision Logic
    if not is_facing:
        # Action: Rotate towards the target vector
        action = {
            "type": "rotate",
            "dx": unit_dx,
            "dy": unit_dy
        }
    elif dist <= 5.0:
        # Within melee range, attack!
        action = {"type": "attack_melee"}
    else:
        # Move towards the target (capped at 5 units by platform)
        # We request a move of up to 5 units in the direction of the opponent
        move_dist = min(5.0, dist - 2.1) # Stay just outside collision radius (2.0)
        action = {
            "type": "move",
            "dx": unit_dx * move_dist,
            "dy": unit_dy * move_dist
        }

    # Return the action and keep memory unchanged for this simple bot
    return action, memory
