# Chrome Dino AI with Q-Learning

A Reinforcement Learning project using Python, Selenium, and Q-Learning to play the Chrome Dinosaur game.

## Project Requirements Met:
- **Selenium:** Controls the browser and Dino actions.
- **Q-Learning Agent:** Learns via trial and error over 1,000 games.
- **Actions:** Jump, Duck, and Do Nothing.
- **Model Storage:** Saves the learned Q-Table as a `.npy` file.
- **Inference:** Uses the saved model to play without further learning.

## How to Run
1. **Setup:** 
   Activate your virtual environment: 
   `source venv/bin/activate`
   
2. **Install Libraries:** 
   `pip install -r requirements.txt`

3. **Train the AI (1k Learning):** 
   `python train.py`

4. **Watch the AI Play (Inference):** 
   `python inference.py`