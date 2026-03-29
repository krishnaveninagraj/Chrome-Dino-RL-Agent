import time
from dino_env import DinoGame
from agent import QLearningAgent

def main():
    # 1. Initialize the Game and the Brain
    game = DinoGame()
    agent = QLearningAgent()
    
    total_episodes = 1000 # Your "1k learning" requirement
    
    print("Starting Training... This will take a while!")

    for episode in range(1, total_episodes + 1):
        game.start_game()
        done = False
        
        # Get the first state
        dist = game.get_obstacle_distance()
        state = agent.get_state(dist)

        while not done:
            # AI chooses an action (Jump=1, Duck=2, Stay=0)
            action = agent.choose_action(state)

            # Perform action in the browser
            if action == 1:
                game.jump()
            elif action == 2:
                game.duck()

            # Wait a tiny bit for the game to react
            time.sleep(0.1)

            # See what happened
            next_dist = game.get_obstacle_distance()
            next_state = agent.get_state(next_dist)
            
            if game.is_crashed():
                reward = -100 # Huge penalty for hitting a cactus
                done = True
            else:
                reward = 1    # +1 point for every step alive
            
            # THE LEARNING STEP: Update the Brain
            agent.learn(state, action, reward, next_state)
            
            # Move to the next state
            state = next_state

        # Progress update every 10 games
        if episode % 10 == 0:
            print(f"Episode: {episode}/{total_episodes} | Brain Exploration (Epsilon): {agent.epsilon:.2f}")

    # 3. Save the Brain after 1,000 games
    agent.save_model("dino_brain.npy")
    print("Training Complete! Model saved.")
    game.stop()

if __name__ == "__main__":
    main()