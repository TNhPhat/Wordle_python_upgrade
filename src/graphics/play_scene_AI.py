
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from graphics.base_scene import Scene
from graphics.square_table import square_table
from environment.setttings import BASE_SCREEN_HEIGHT,BASE_SCREEN_WIDTH,COLORS,MAX_GUESSES
from graphics.keyboard import keyboard
from gameplay.game_logic_AI import game_process_AI
import pygame

class PlayScene(Scene):
    def __init__(self, game,scale = [1,1]):
        super().__init__(game,scale)
        self.game_logic = game_process_AI()
        self.win = False
        self.game_logic.random_word()


    def update_layout(self,scale, window_width, window_height):
        self.scale = scale
        return 
    
    def reset_state(self):
        self.win = False
        self.game_logic.random_word()
        

    def handle_event(self,event):
        if event.type == pygame.KEYDOWN:
            return
        return

    def handle_input(self): 
       return

    def update(self, dt):
        
        return
    
    def render(self, surface):
        return
