
import random

# Four warehouse navigation strategies
arms = [
    "Forward Route",
    "Left Route",
    "Right Route",
    "Alternative Route"
]

# Probability of receiving a reward for each strategy
reward_probability = [0.70, 0.50, 0.30, 0.60]

# Parameters
epsilon = 0.1
total_steps = 100

# Initialize counts and rewards
counts = [0, 0, 0, 0]
total_rewards = [0, 0, 0, 0]

random.seed(42)

# Multi-Armed Bandit using Epsilon-Greedy
for step in range(total_steps):

    # Try every arm once initially
    if step < len(arms):
        selected_arm = step

    # Exploration
    elif random.random() < epsilon:
        selected_arm = random.randrange(len(arms))

    # Exploitation
    else:
        average_rewards = []

        for i in range(len(arms)):
            average = total_rewards[i] / counts[i]
            average_rewards.append(average)

        best_reward = max(average_rewards)

        best_arms = [
            i for i in range(len(arms))
            if average_rewards[i] == best_reward
        ]

        selected_arm = random.choice(best_arms)

    # Generate reward
    reward = 1 if random.random() < reward_probability[selected_arm] else 0

    # Update results
    counts[selected_arm] += 1
    total_rewards[selected_arm] += reward


# Display results
print("MULTI-ARMED BANDIT ALGORITHM")
print("Total Steps:", total_steps)
print("Epsilon:", epsilon)

print("\nNavigation Strategy Results")

for i in range(len(arms)):
    average = total_rewards[i] / counts[i]

    print("\nStrategy:", arms[i])
    print("Number of Selections:", counts[i])
    print("Total Reward:", total_rewards[i])
    print("Average Reward:", round(average, 2))

# Identify the best strategy
average_rewards = [
    total_rewards[i] / counts[i]
    for i in range(len(arms))
]

best_arm = average_rewards.index(max(average_rewards))

print("\nBest Navigation Strategy:", arms[best_arm])
print("Highest Average Reward:", round(average_rewards[best_arm], 2))

print("\nProgram Completed Successfully")
