import numpy as np
import random
import os

class QLearningAgent:
    def __init__(self, actions=[0, 1, 2]):
        self.actions = actions # 0: stay, 1: jump, 2: duck
        self.q_table = {}      # The "Brain" (Spreadsheet)
        self.epsilon = 1.0     # Starts at 1.0 (100% random exploration)
        self.epsilon_decay = 0.995 # How fast it stops being random
        self.alpha = 0.1       # Learning rate (how fast it updates)
        self.gamma = 0.9       # Importance of future rewards

    def get_state(self, distance):
        # We simplify distance (e.g., 124px becomes "12") 
        # This makes the "Brain" learn much faster.
        return str(int(distance // 10))

    def choose_action(self, state):
        # Exploration vs Exploitation
        if random.uniform(0, 1) < self.epsilon:
            return random.choice(self.actions) # Pick a random move
        
        # Look at the Q-table "Brain" to find the best move
        if state not in self.q_table:
            return random.choice(self.actions)
            
        return np.argmax(self.q_table[state])

    def learn(self, state, action, reward, next_state):
        # This is the "Learning Formula" (The math your guide mentioned)
        if state not in self.q_table:
            self.q_table[state] = np.zeros(len(self.actions))
        if next_state not in self.q_table:
            self.q_table[next_state] = np.zeros(len(self.actions))

        # Core Q-Learning Math
        predict = self.q_table[state][action]
        target = reward + self.gamma * np.max(self.q_table[next_state])
        self.q_table[state][action] += self.alpha * (target - predict)

        # Reduce randomness over time
        if self.epsilon > 0.01:
            self.epsilon *= self.epsilon_decay

    def save_model(self, filename="dino_brain.npy"):
        np.save(filename, self.q_table)
        print(f"Model saved to {filename}")

    def load_model(self, filename="dino_brain.npy"):
        if os.path.exists(filename):
            self.q_table = np.load(filename, allow_pickle=True).item()
            self.epsilon = 0 # Stop being random when using a saved brain
            print("Model loaded!")