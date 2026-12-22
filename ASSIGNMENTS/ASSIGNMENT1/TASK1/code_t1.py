
import random

# Warehouse Environment
class Warehouse:
    def __init__(self):
        self.position = 0
        self.goal = 4
        self.obstacles = [2]

    def reset(self):
        self.position = 0
        return self.position

    def move(self, action):
        new_position = self.position + action

        if new_position in self.obstacles:
            reward = -50
            print("Obstacle detected!")
        elif new_position < 0 or new_position > self.goal:
            reward = -10
            new_position = self.position
        elif new_position == self.goal:
            reward = 100
            print("Destination reached!")
        else:
            reward = -1

        self.position = new_position
        return self.position, reward


# Reinforcement Learning Agent
class RobotAgent:
    def __init__(self):
        self.actions = [-1, 1]

    def choose_action(self):
        return random.choice(self.actions)


# Main Program
environment = Warehouse()
agent = RobotAgent()

state = environment.reset()
total_reward = 0

print("AUTONOMOUS WAREHOUSE ROBOT")
print("--------------------------")

for step in range(10):

    print("\nCurrent State:", state)

    action = agent.choose_action()

    if action == 1:
        print("Action: Move Forward")
    else:
        print("Action: Move Backward")

    next_state, reward = environment.move(action)

    print("Next State:", next_state)
    print("Reward:", reward)

    total_reward += reward
    state = next_state

    if state == environment.goal:
        break

print("\nTotal Reward:", total_reward)
print("Navigation Completed")
