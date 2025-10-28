import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import COLORS,FONT_PATH
from graphics.base_graphics import Drawable
from graphics.play_scene_AI.word_box import word_box
from graphics.play_scene_AI.text_input_box import TextInputBox
import pygame
class Button(Drawable):
    def __init__(self, rect, text, action):
        super().__init__(scale=[1,1])
        self.rect = pygame.Rect(rect)
        self.text = text
        self.font = pygame.font.Font(FONT_PATH,20)
        self.color = COLORS["button"]
        self.hover_color =  COLORS["button_hover"]
        self.action = action
        self.is_hovered = False

    def set_action(self,action):
        self.action = action
    
    def get_action(self):
        return self.action

    def draw(self, target):
        color = self.hover_color if self.is_hovered else self.color
        pygame.draw.rect(target, color, self.rect, border_radius=10)
        
        text_surf = self.font.render(self.text, True, COLORS["white"])
        text_rect = text_surf.get_rect(center=self.rect.center)
        target.blit(text_surf, text_rect)

    def update_layout(self, scale, window_width, window_height):
        self.scale = scale
        self.font = pygame.font.Font(FONT_PATH,round(20*min(scale)))
        return 
    def get_position(self):
        return [self.rect.x,self.rect.y]
    def get_size(self):
        return [self.rect.width,self.rect.height]

    def handle_event(self, event):
        if self.rect.collidepoint(pygame.mouse.get_pos()):
            self.is_hovered = True
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and (self.action != None):
                self.action()
        else:
            self.is_hovered = False
        return None