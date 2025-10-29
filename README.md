# Wordle Python

### Faculty of Information Technology  
**University of Science – VNUHCM**  
**Course:** Computational Thinking Lab  
**Author:** Trương Nhật Phát  
**Language:** Python (Pygame)

---

## Project Overview
This is a Python implementation of a game similar to wordle but instead of guess the word, player have to guess the meaning of a given word. Then AI give the similarity score to the original meaning, gemini API give player some feedback and hint.

---
## Project Structure
```
    Wordle_python_upgrade/
    ├── assets/
    │ ├── fonts/
    │ ├── images/
    │ ├── wordlist/
    ├── models/...
    ├── src/
    │ ├── engine/
    │ │ └── game_engine.py 
    │ ├── graphics/
    │ │ ├── square.py 
    │ │ ├── square_table.py 
    │ │ ├── keyboard.py 
    │ │ └── play_scene.py 
    │ ├── environment/
    │ │ └── settings.py 
    │ └── main.py 
    │
    ├── requirements.txt
    └── README.md
```
## How to run game
### Prepare 
Assets and model folder can be downloaded from the link below:

Assets and model Drive: [Assets and model Drive link](https://drive.google.com/drive/folders/1wv3oK9XuN39NmIGoCOv9aj4wf9FemBbv?usp=sharing)

After downloading, extract and place all assets folders into:
```
Wordle_python_upgrade/
```
The folder structure should look like:
```
Wordle_python_upgrade/
├── assets/
│ ├── fonts/
│ ├── images/
│ ├── wordlist/
│ ├── ...
├── models/...
├── src/
│ ├── ...
```
### Run the game
Open the terminal and run main.py file
```
cd src
python main.py
```
