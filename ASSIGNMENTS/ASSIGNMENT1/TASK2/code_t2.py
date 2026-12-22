
# Markov Decision Process for Warehouse Robot

# Define States
states = {
    0: "Starting Position",
    1: "Clear Aisle",
    2: "Obstacle Nearby",
    3: "Low Battery",
    4: "Goal Reached"
}

# Define Actions
actions = ["Forward", "Left", "Right", "Wait"]

# Define Transition Probabilities
transitions = {
    ("Clear Aisle", "Forward"): {
        "Next Cell": 0.80,
        "Same Cell": 0.10,
        "Side Cell": 0.10
    }
}

# Define Rewards
rewards = {
    "Goal Reached": 100,
    "Obstacle Nearby": -50,
    "Clear Aisle": 10,
    "Low Battery": -10,
    "Starting Position": 0
}

# Display MDP
print("WAREHOUSE ROBOT - MDP MODEL")
print("----------------------------")

print("\n1. STATE SPACE")
for key, value in states.items():
    print("S" + str(key), ":", value)

print("\n2. ACTION SPACE")
for action in actions:
    print(action)

print("\n3. TRANSITION PROBABILITY")
for (state, action), outcomes in transitions.items():
    print("\nCurrent State:", state)
    print("Action:", action)

    total = 0
    for outcome, probability in outcomes.items():
        print(outcome, ":", probability)
        total += probability

    print("Total Probability:", total)

print("\n4. REWARD VALUES")
for state, reward in rewards.items():
    print(state, ":", reward)

# Discount Factor
gamma = 0.90

print("\n5. DISCOUNT FACTOR")
print("Gamma =", gamma)

print("\nMDP MODEL CREATED SUCCESSFULLY")
