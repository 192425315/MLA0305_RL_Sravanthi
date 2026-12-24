
import random

# Possible actions
actions = ["Forward", "Left", "Right"]

# Deterministic Policy
def deterministic_policy(state):
    if state == "Clear Path":
        return "Forward"
    elif state == "Obstacle on Front":
        return "Left"
    elif state == "Destination on Right":
        return "Right"
    else:
        return "Wait"


# Stochastic Policy
def stochastic_policy():
    action = random.choices(
        ["Forward", "Left", "Right"],
        weights=[0.70, 0.20, 0.10]
    )
    return action[0]


# Main Program
print("WAREHOUSE ROBOT POLICY DEMONSTRATION")

state = "Clear Path"

print("\nCurrent State:", state)

# Deterministic policy
action1 = deterministic_policy(state)
print("Deterministic Policy Action:", action1)

# Stochastic policy
print("\nStochastic Policy Actions:")
for i in range(5):
    action2 = stochastic_policy()
    print("Attempt", i + 1, ":", action2)
