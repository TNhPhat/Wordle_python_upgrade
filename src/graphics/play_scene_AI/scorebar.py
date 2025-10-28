import pygame
import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import FONT_PATH,SCORE_BAR_FONT_SIZE,SCORE_BAR_TEXT_PADDING
from graphics.base_graphics import Drawable

class ScoreBar(Drawable):
    def __init__(self, rect, max_score=100):
        super().__init__(scale=[1,1])
        self.rect = pygame.Rect(rect)
        self.score = 0
        self.max_score = max_score
        self.font = pygame.font.Font(FONT_PATH, SCORE_BAR_FONT_SIZE)
        self.bg_color = (235, 235, 235)
        self.text_color = (40, 40, 40)
        self.border_color = (180, 180, 180)

    def set_score(self, value):
        self.score = max(0, min(value, self.max_score))

    def get_score(self):
        return self.score
    
    def get_size(self):
        return [self.rect.width,self.rect.height]

    def get_position(self):
        return [self.rect.x,self.rect.y]

    def update_layout(self, scale, window_width, window_height):
        self.scale = scale
        self.font = pygame.font.Font(FONT_PATH, round(SCORE_BAR_FONT_SIZE*min(scale)))
        return 

    def lerp(self, start, end, t):
        return start + (end - start) * t

    def get_gradient_color(self, t):

        if t < 0.5:
            ratio = t / 0.5
            r = 255
            g = int(self.lerp(60, 200, ratio))
            b = int(self.lerp(60, 50, ratio))
        else:
            ratio = (t - 0.5) / 0.5
            r = int(self.lerp(255, 0, ratio))
            g = 200
            b = int(self.lerp(50, 100, ratio))
        return (r, g, b)

    def draw_gradient(self, surface, width):

        gradient_surface = pygame.Surface((width, self.rect.height), pygame.SRCALPHA)
        for x in range(width):
            t = x / max(1, self.rect.width - 1)
            color = self.get_gradient_color(t)
            pygame.draw.line(gradient_surface, color, (x, 0), (x, self.rect.height))
        
        mask = pygame.Surface((width, self.rect.height), pygame.SRCALPHA)
        pygame.draw.rect(mask, (255, 255, 255), (0, 0, width, self.rect.height), border_radius=100)
        gradient_surface.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)

        return gradient_surface

    def draw(self, target):
        pygame.draw.rect(target, self.bg_color, self.rect, border_radius=100)

        percent = self.score / self.max_score
        fill_width = int(self.rect.width * percent)
        if fill_width > 0:
            grad_target = self.draw_gradient(target, fill_width)
            target.blit(grad_target, (self.rect.x, self.rect.y))

        pygame.draw.rect(target, self.border_color, self.rect, 2, border_radius=100)

        label = f"YOUR SCORE: {self.score:.2f}%"
        text_target = self.font.render(label, True, self.text_color)
        target.blit(text_target, (self.rect.x, self.rect.y - SCORE_BAR_TEXT_PADDING*self.scale[1]))
