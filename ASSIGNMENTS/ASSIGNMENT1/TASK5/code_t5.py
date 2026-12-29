
# Task 05: Bellman Expectation and Optimality Equations

gamma = 0.9

# Navigation Action 1: Given in the assignment
# Probabilities = 0.6 and 0.4
# Rewards = +10 and -5
# Next state values = 0 and 0

action1 = [
    (0.6, 10, 0),
    (0.4, -5, 0)
]

# Navigation Action 2: Assumed example for comparison
action2 = [
    (0.8, 6, 0),
    (0.2, -2, 0)
]

# Bellman expected return calculation
def calculate_value(action):
    total = 0

    for probability, reward, next_value in action:
        value = reward + gamma * next_value
        total += probability * value

    return total


# Calculate values for both actions
value1 = calculate_value(action1)
value2 = calculate_value(action2)

print("BELLMAN EQUATION DEMONSTRATION")

print("\nAction 1: Given numerical exercise")
print("Expected Return =", value1)

print("\nAction 2: Assumed navigation example")
print("Expected Return =", value2)

# Bellman Optimality Equation
optimal_value = max(value1, value2)

print("\nBELLMAN OPTIMALITY")
print("Optimal Value =", optimal_value)

if value1 > value2:
    print("Best Action: Action 1")
elif value2 > value1:
    print("Best Action: Action 2")
else:
    print("Both actions have equal value")

print("\nConclusion:")
print("The robot selects the action with the highest expected return.")
