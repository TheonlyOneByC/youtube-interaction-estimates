import secrets

rng = secrets.SystemRandom()
views = 1827825181
chances = {"like": 19487804 / views, "dislike": 0.01, "comment": 0.0013, "subscribe": 0.01}
nothing = views
print(f"Video estimate {views} views")

for action, p in chances.items():
    print(f"Estimate {rng.binomialvariate(views, p)} {action}s")
    nothing = rng.binomialvariate(nothing, 1 - p) # Barly knew binoiavlratie existed

print(f"Estimate {nothing} of no interaction")
