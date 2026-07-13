def calculate_weight_progress(profile, current_weight):

    if not profile:
        return 0


    start_weight = profile.current_weight

    goal_weight = profile.goal_weight


    if not start_weight or not goal_weight:
        return 0


    progress = (
        (current_weight - start_weight)
        /
        (goal_weight - start_weight)
    ) * 100


    if progress < 0:
        progress = 0


    if progress > 100:
        progress = 100


    return round(progress, 2)