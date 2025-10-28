import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from gameplay.game_logic_AI import game_process_AI

game_process = game_process_AI()

game_process.random_word()
print("word given is: {word}".format(word = game_process.get_word()))
print("meaning: {defi}".format(defi = game_process.get_meaning()))
while(True):
    user_input = input("input definition: ")
    scores = game_process.get_similarity_score(user_input)
    print("your score: {score}\n".format(score = scores))
    if(scores >= 0.8):
        break
    print("Hint: {hint}".format(hint = game_process.AI_hint(user_input)))
