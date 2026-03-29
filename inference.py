import time
from dino_env import DinoGame
from agent import QLearningAgent

def main():
    # 1. Initialize the Game and the Brain
    game = DinoGame()
    agent = QLearningAgent()
    
    # 2. LOAD the saved model
    try:
        agent.load_model("dino_brain.npy")
        # Ensure epsilon is 0 so it doesn't make random mistakes
        agent.epsilon = 0 
    except FileNotFoundError:
        print("Error: dino_brain.npy not found! Please run train.py first.")
        return

    print("Model Loaded. Starting Inference Mode (Playing perfectly)...")
    
    # Let's play 3 games to show off the AI
    for game_num in range(1, 4):
        game.start_game()
        done = False
        
        while not done:
            # 3. Observe the state
            dist = game.get_obstacle_distance()
            state = agent.get_state(dist)

            # 4. Choose the BEST action based on the Brain
            action = agent.choose_action(state)

            if action == 1:
                game.jump()
            elif action == 2:
                game.duck()

            time.sleep(0.1)

            if game.is_crashed():
                print(f"Game {game_num} Over. Score: {game.get_score()}")
                done = True
        
        time.sleep(2) # Wait before the next game

    # 5. Stop the browser
    game.stop()
    print("Inference Finished.")

if __name__ == "__main__":
    main()