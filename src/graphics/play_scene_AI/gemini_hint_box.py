import pygame
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import COLORS
from graphics.base_graphics import Drawable
class AIHintBox(Drawable):
    def __init__(self, rect, hint_text=""):
        self.rect = pygame.Rect(rect)
        self.hint_text = hint_text
        self.font_title = pygame.font.Font(None, 28)
        self.font_text = pygame.font.Font(None, 26)
        self.bg_color = (255, 248, 225)  
        self.text_color = (40, 40, 40)
        self.border_radius = 12
        self.padding = 16

    def set_hint(self, text):
        self.hint_text = text

    def update_layout(self, scale, window_width, window_height):
        self.scale = scale
        self.padding *= scale[1]
        self.font_title = pygame.font.Font(None, round(28*min(scale)))
        self.font_text = pygame.font.Font(None, round(26*min(scale)))
        return 

    def draw(self,target):

        pygame.draw.rect(target, self.bg_color, self.rect, border_radius=self.border_radius)

        
        title_surf = self.font_title.render("FEEDBACK AND HINT:", True, (80, 70, 0))
        target.blit(title_surf, (self.rect.x + self.padding, self.rect.y + self.padding))

        
        text_area_width = self.rect.width - 2 * self.padding
        words = self.hint_text.split(" ")
        lines = []
        current_line = ""
        for word in words:
            test_line = current_line + word + " "
            if self.font_text.size(test_line)[0] > text_area_width:
                lines.append(current_line)
                current_line = word + " "
            else:
                current_line = test_line
        lines.append(current_line)

        y = self.rect.y + self.padding + 30
        for line in lines:
            line_surf = self.font_text.render(line, True, self.text_color)
            target.blit(line_surf, (self.rect.x + self.padding, y))
            y += self.font_text.get_linesize()