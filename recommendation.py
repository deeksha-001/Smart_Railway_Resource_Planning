import math
def recommend_coaches(passengers, capacity):

    if passengers > capacity:

        extra_passengers = passengers - capacity

        extra_coaches = math.ceil(extra_passengers / 72)

        return f"⚠ Add {extra_coaches} additional coaches to reduce overcrowding."

    return "✅ Current capacity is sufficient."