
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import BASE_SCREEN_HEIGHT,BASE_SCREEN_WIDTH,COLORS,MAX_GUESSES,FONT_PATH,MAIN_CARD_HEIGHT,MAIN_CARD_WIDTH
from gameplay.game_logic_AI import game_process
from graphics.play_scene_AI.main_card import main_card
from graphics.base_scene import Scene
import pygame

class PlayScene(Scene):
    def __init__(self, game,scale = [1,1]):
        super().__init__(game,scale)
        self.game_logic = game_process()
        self.win = False
        self.main_card = main_card()
        self.random_word()
        self.number_of_try = 0
        self.main_card.set_submit_button(self.submit)
        self.main_card.set_next_word_button(self.game_engine.set_lose)

    def submit(self):
        user_input = self.main_card.get_input()
        score = round(self.game_logic.get_similarity_score(user_input) * 100,2)
        self.main_card.set_score(score)
        self.number_of_try += 1
        if score > 80:
            self.game_engine.set_win()
        elif self.number_of_try > 6:
            self.number_of_try = 0
            self.game_engine.set_lose()
        else:
            self.main_card.set_hint(self.game_logic.AI_hint(user_input))
        

    def random_word(self):
        self.game_logic.random_word()
        print(self.game_logic.get_meaning())
        self.main_card.set_word(self.game_logic.get_word())


    def update_layout(self,scale, window_width, window_height):
        self.scale = scale
        self.main_card.update_layout(scale, window_width, window_height)
        return 
    
    def reset_state(self):
        self.win = False
        self.main_card.reset_state()
        self.random_word()
        

    def handle_event(self,event):
        self.main_card.handle_event(event)
        return

    def handle_input(self): 
       return

    def update(self, dt):
       
        return
    
    def render(self, surface):
        self.main_card.draw(surface)
        return
