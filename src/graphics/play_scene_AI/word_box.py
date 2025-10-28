import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import BORDER_RADIUS,COLORS,FONT_PATH,WORD_BOX_RADIUS,WORD_TEXT_WORD_SIZE,WORD_TEXT_LABEL_SIZE
from graphics.base_graphics import Drawable
import pygame
class word_box(Drawable):
    def __init__(self, rect,scale = [1,1]):
        super().__init__(scale)
        self.rect = pygame.Rect(rect)
        self.font = pygame.font.Font(FONT_PATH,WORD_TEXT_LABEL_SIZE)
        self.font_word = pygame.font.Font(FONT_PATH,WORD_TEXT_WORD_SIZE)
        self.word = "Example"

    def update_layout(self, scale, window_width, window_height):
        self.scale = scale
        self.font = pygame.font.Font(FONT_PATH,round(WORD_TEXT_LABEL_SIZE*min(scale)))
        self.font_word = pygame.font.Font(FONT_PATH,round(WORD_TEXT_WORD_SIZE*min(scale)))

    def set_word(self,word):
        self.word = word
    def get_word(self):
        return self.word
    def get_size(self):
        return  [self.rect.width,self.rect.height]
    
    def draw(self, target):
     
        pygame.draw.rect(target, COLORS["word_box"], self.rect, border_radius= WORD_BOX_RADIUS)

        word_text_label = self.font.render("YOUR WORD IS", True, COLORS["word_box_text"])
        word_rect = word_text_label.get_rect(center=self.rect.center)
        word_rect.centery -= 20*self.scale[1]
        target.blit(word_text_label, word_rect)
        

        word_display = self.font_word.render(self.word, True, COLORS["word_box_text"])
        word_rect = word_display.get_rect(center=self.rect.center)

        word_rect.centery += 10*self.scale[1]
        target.blit(word_display, word_rect)

    def handle_event(self, event):
        return
