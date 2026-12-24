
# Task 04: State Value and Action Value Functions

# Discount factor
gamma = 0.90

# State-value calculations
safe_reward = 10
safe_future_reward = 20

risky_reward = 15
risky_future_reward = -10

# Calculate V(s)
V_safe = safe_reward + gamma * safe_future_reward
V_risky = risky_reward + gamma * risky_future_reward

print("WAREHOUSE ROBOT VALUE FUNCTION")

print("\nSTATE VALUE FUNCTION")
print("V(Safe) =", safe_reward, "+", gamma,
      "*", safe_future_reward, "=", V_safe)

print("V(Risky) =", risky_reward, "+", gamma,
      "*", risky_future_reward, "=", V_risky)

# Calculate Q(s,a) for two possible actions
Q_safe = safe_reward + gamma * safe_future_reward
Q_short = risky_reward + gamma * risky_future_reward

print("\nACTION VALUE FUNCTION")
print("Q(Safe Route) =", Q_safe)
print("Q(Short Route) =", Q_short)

# Select the better route
print("\nROUTE COMPARISON")

if Q_safe > Q_short:
    print("Best Route: Safe Route")
else:
    print("Best Route: Short Route")

print("\nConclusion:")
print("The robot selects the route with the higher expected value.")
