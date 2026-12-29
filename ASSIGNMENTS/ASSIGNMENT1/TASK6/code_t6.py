
import random

# Possible warehouse robot navigation actions
actions = ["Forward", "Left", "Right"]

# Assumed probability of getting a positive reward
reward_probability = {
    "Forward": 0.70,
    "Left": 0.50,
    "Right": 0.30
}

# Epsilon-Greedy Algorithm
def epsilon_greedy(epsilon, steps=100):

    counts = {action: 0 for action in actions}
    total_rewards = {action: 0 for action in actions}

    for step in range(steps):

        # Exploration
        if random.random() < epsilon:
            action = random.choice(actions)

        # Exploitation
        else:
            average_rewards = {}

            for a in actions:
                if counts[a] == 0:
                    average_rewards[a] = 0
                else:
                    average_rewards[a] = (
                        total_rewards[a] / counts[a]
                    )

            highest = max(average_rewards.values())

            best_actions = [
                a for a in actions
                if average_rewards[a] == highest
            ]

            action = random.choice(best_actions)

        # Generate reward
        reward = 1 if random.random() < reward_probability[action] else 0

        counts[action] += 1
        total_rewards[action] += reward

    # Display results
    print("\nEpsilon =", epsilon)
    print("Action Selection and Average Rewards")

    for a in actions:
        average = total_rewards[a] / counts[a] if counts[a] else 0

        print(a, "- Selected:", counts[a],
              "times, Average Reward:", round(average, 2))

    print("Total Reward:", sum(total_rewards.values()))


# Main Program
print("EXPLORATION AND EXPLOITATION")
print("WAREHOUSE ROBOT NAVIGATION")

epsilon_values = [0, 1, 0.1]

for epsilon in epsilon_values:
    epsilon_greedy(epsilon)

print("\nProgram Completed Successfully")
