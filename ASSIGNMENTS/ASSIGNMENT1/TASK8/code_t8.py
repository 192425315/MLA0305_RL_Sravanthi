
import random
import math

# Four warehouse navigation strategies
actions = ["Forward", "Left", "Right", "Wait"]

# Assumed reward probabilities
reward_probability = {
    "Forward": 0.70,
    "Left": 0.50,
    "Right": 0.40,
    "Wait": 0.30
}

TOTAL_ROUNDS = 1000


# UCB Algorithm
def run_ucb():
    random.seed(42)

    counts = {a: 0 for a in actions}
    rewards = {a: 0 for a in actions}
    total_reward = 0

    for t in range(1, TOTAL_ROUNDS + 1):

        # Select every action once initially
        if t <= len(actions):
            action = actions[t - 1]

        else:
            ucb_values = {}

            for a in actions:
                average = rewards[a] / counts[a]

                confidence = math.sqrt(
                    (2 * math.log(t)) / counts[a]
                )

                ucb_values[a] = average + confidence

            action = max(ucb_values, key=ucb_values.get)

        # Generate reward
        reward = (
            1 if random.random() < reward_probability[action]
            else 0
        )

        counts[action] += 1
        rewards[action] += reward
        total_reward += reward

    return counts, rewards, total_reward


# Epsilon-Greedy Algorithm
def run_epsilon_greedy():
    random.seed(43)

    epsilon = 0.1

    counts = {a: 0 for a in actions}
    rewards = {a: 0 for a in actions}
    total_reward = 0

    for t in range(TOTAL_ROUNDS):

        # Select every action once initially
        if t < len(actions):
            action = actions[t]

        # Exploration
        elif random.random() < epsilon:
            action = random.choice(actions)

        # Exploitation
        else:
            average_rewards = {
                a: rewards[a] / counts[a]
                for a in actions
            }

            best_value = max(average_rewards.values())

            best_actions = [
                a for a in actions
                if average_rewards[a] == best_value
            ]

            action = random.choice(best_actions)

        reward = (
            1 if random.random() < reward_probability[action]
            else 0
        )

        counts[action] += 1
        rewards[action] += reward
        total_reward += reward

    return counts, rewards, total_reward


# Display results
def display_results(name, result):
    counts, rewards, total = result

    print("\n", name)
    print("-" * 55)
    print("Strategy   Selections   Estimated Reward")

    for a in actions:
        estimate = rewards[a] / counts[a]

        print(
            a,
            "       ",
            counts[a],
            "        ",
            round(estimate, 3)
        )

    print("Cumulative Reward:", total)


# Main Program
ucb_result = run_ucb()
epsilon_result = run_epsilon_greedy()

print("UCB AND EPSILON-GREEDY COMPARISON")
print("Total Rounds:", TOTAL_ROUNDS)

display_results("UCB ALGORITHM", ucb_result)

display_results("EPSILON-GREEDY ALGORITHM",
                epsilon_result)

print("\nFINAL COMPARISON")
print("UCB Cumulative Reward:", ucb_result[2])
print("Epsilon-Greedy Cumulative Reward:",
      epsilon_result[2])

print("\nProgram Completed Successfully")
