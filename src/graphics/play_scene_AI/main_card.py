import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import BORDER_RADIUS,COLORS,MAIN_CARD_PADDING,WORD_BOX_HEIGHT,BASE_SCREEN_HEIGHT,BASE_SCREEN_WIDTH,MAIN_CARD_HEIGHT,MAIN_CARD_WIDTH,WORD_BOX_TEXT_INPUT_BOX_PADDING,TEXT_INPUT_BOX_HEIGHT,SCORE_BAR_HEIGHT,SCORE_BAR_BUTTON_PADDING,SCORE_BAR_TEXT_BOX_PADDING,SCORE_BAR_TEXT_PADDING,BUTTON_HEIGHT
from graphics.base_graphics import Drawable
from graphics.play_scene_AI.word_box import word_box
from graphics.play_scene_AI.text_input_box import TextInputBox
from graphics.play_scene_AI.scorebar import ScoreBar
from graphics.play_scene_AI.button import Button
from graphics.play_scene_AI.gemini_hint_box import AIHintBox
import pygame
class main_card(Drawable):
    def __init__(self,scale = [1,1]):
        super().__init__(scale)
        posx = (BASE_SCREEN_WIDTH - MAIN_CARD_WIDTH)/2
        posy = (BASE_SCREEN_HEIGHT- MAIN_CARD_HEIGHT)/2 
        self.rect = pygame.Rect(pygame.Rect(posx,posy,MAIN_CARD_WIDTH,MAIN_CARD_HEIGHT))
        width = self.rect.width - (2*MAIN_CARD_PADDING)
        posx = self.rect.x + MAIN_CARD_PADDING
        posy = self.rect.y + MAIN_CARD_PADDING
        self.word_box = word_box(pygame.Rect(posx,posy,width,WORD_BOX_HEIGHT))
        self.input_text_box = TextInputBox(pygame.Rect(posx,posy + self.word_box.get_size()[1] + WORD_BOX_TEXT_INPUT_BOX_PADDING,width,TEXT_INPUT_BOX_HEIGHT))
        self.score_bar = ScoreBar(pygame.Rect(posx + width/2 + SCORE_BAR_BUTTON_PADDING,self.input_text_box.get_position()[1] + self.input_text_box.get_size()[1]+ SCORE_BAR_TEXT_BOX_PADDING,width/2 - SCORE_BAR_BUTTON_PADDING,SCORE_BAR_HEIGHT))
        self.submit_button = Button(pygame.Rect(posx,self.score_bar.get_position()[1] - SCORE_BAR_TEXT_PADDING,width/2 - SCORE_BAR_BUTTON_PADDING,BUTTON_HEIGHT),"SUBMIT",None)
        self.next_word_button = Button(pygame.Rect(posx,self.rect.y + self.rect.height - MAIN_CARD_PADDING - BUTTON_HEIGHT,width,BUTTON_HEIGHT),"GIVE UP",None)
        posy = self.submit_button.get_position()[1] + self.submit_button.get_size()[1] + SCORE_BAR_TEXT_BOX_PADDING
        self.hint_box = AIHintBox(pygame.Rect(posx,posy,width,self.rect.height + self.rect.y - posy - MAIN_CARD_PADDING - self.next_word_button.get_size()[1] - SCORE_BAR_TEXT_BOX_PADDING))

    def reset_state(self):
        posx = (BASE_SCREEN_WIDTH - MAIN_CARD_WIDTH)/2
        posy = (BASE_SCREEN_HEIGHT- MAIN_CARD_HEIGHT)/2 
        self.rect = pygame.Rect(pygame.Rect(posx,posy,MAIN_CARD_WIDTH,MAIN_CARD_HEIGHT))
        width = self.rect.width - (2*MAIN_CARD_PADDING)
        posx = self.rect.x + MAIN_CARD_PADDING
        posy = self.rect.y + MAIN_CARD_PADDING
        self.word_box = word_box(pygame.Rect(posx,posy,width,WORD_BOX_HEIGHT))
        self.input_text_box = TextInputBox(pygame.Rect(posx,posy + self.word_box.get_size()[1] + WORD_BOX_TEXT_INPUT_BOX_PADDING,width,TEXT_INPUT_BOX_HEIGHT))
        self.score_bar = ScoreBar(pygame.Rect(posx + width/2 + SCORE_BAR_BUTTON_PADDING,self.input_text_box.get_position()[1] + self.input_text_box.get_size()[1]+ SCORE_BAR_TEXT_BOX_PADDING,width/2 - SCORE_BAR_BUTTON_PADDING,SCORE_BAR_HEIGHT))
        posy = self.submit_button.get_position()[1] + self.submit_button.get_size()[1] + SCORE_BAR_TEXT_BOX_PADDING
        self.hint_box = AIHintBox(pygame.Rect(posx,posy,width,self.rect.height + self.rect.y - posy - MAIN_CARD_PADDING - self.next_word_button.get_size()[1] - SCORE_BAR_TEXT_BOX_PADDING))

    def set_word(self,word):
        self.word_box.set_word(word)

    def set_submit_button(self,action):
        self.submit_button.set_action(action)

    def set_hint(self,hint):
        self.hint_box.set_hint(hint)

    def set_next_word_button(self,action):
        self.next_word_button.set_action(action)

    def set_score(self,score):
        self.score_bar.set_score(score)

    def get_input(self):
        return self.input_text_box.get_text()

    def update_layout(self, scale, window_width, window_height):
        self.scale = scale

        self.rect.x = (BASE_SCREEN_WIDTH - MAIN_CARD_WIDTH)/2 *scale[0]
        self.rect.y = (BASE_SCREEN_HEIGHT- MAIN_CARD_HEIGHT)/2 *scale[1]
        self.rect.width = MAIN_CARD_WIDTH *scale[0]
        self.rect.height = MAIN_CARD_HEIGHT * scale[1]

        width = (self.rect.width - (2*MAIN_CARD_PADDING* scale[0])) 
        posx = (self.rect.x + MAIN_CARD_PADDING*scale[0])
        posy = (self.rect.y + MAIN_CARD_PADDING*scale[1])
        word = self.word_box.get_word()
        self.word_box = word_box(pygame.Rect(posx,posy,width,WORD_BOX_HEIGHT*scale[1]))
        self.word_box.set_word(word)
        self.word_box.update_layout(scale, window_width, window_height)

        text = self.input_text_box.get_text()
        self.input_text_box = TextInputBox(pygame.Rect(posx,posy + self.word_box.get_size()[1] + WORD_BOX_TEXT_INPUT_BOX_PADDING*scale[1],width,TEXT_INPUT_BOX_HEIGHT*scale[1]),text = text)
        self.input_text_box.update_layout(scale, window_width, window_height)

        score = self.score_bar.get_score()
        self.score_bar = ScoreBar(pygame.Rect(posx + width/2 + SCORE_BAR_BUTTON_PADDING*scale[0],self.input_text_box.get_position()[1] + self.input_text_box.get_size()[1]+ SCORE_BAR_TEXT_BOX_PADDING*scale[0],width/2 - SCORE_BAR_BUTTON_PADDING,SCORE_BAR_HEIGHT*scale[1]))
        self.score_bar.set_score(score)
        self.score_bar.update_layout(scale, window_width, window_height)
        
        action = self.submit_button.get_action()
        self.submit_button = Button(pygame.Rect(posx,self.score_bar.get_position()[1] - SCORE_BAR_TEXT_PADDING*scale[1],width/2 - SCORE_BAR_BUTTON_PADDING*scale[0],BUTTON_HEIGHT*scale[1]),"SUBMIT",None)
        self.submit_button.set_action(action)
        self.submit_button.update_layout(scale, window_width, window_height)

        action = self.next_word_button.get_action()
        self.next_word_button = Button(pygame.Rect(posx,self.rect.y + self.rect.height - MAIN_CARD_PADDING*scale[1] - BUTTON_HEIGHT*scale[1],width,BUTTON_HEIGHT*scale[1]),"GIVE UP",None)
        self.next_word_button.set_action(action)
        self.next_word_button.update_layout(scale, window_width, window_height)

        posy = self.submit_button.get_position()[1] + self.submit_button.get_size()[1] + SCORE_BAR_TEXT_BOX_PADDING*scale[1]
        self.hint_box = AIHintBox(pygame.Rect(posx,posy,width,self.rect.height + self.rect.y - posy - MAIN_CARD_PADDING*scale[1] - self.next_word_button.get_size()[1] - SCORE_BAR_TEXT_BOX_PADDING*scale[1]))
        self.hint_box.update_layout(scale, window_width, window_height)

        
    def get_position(self):
        return [self.rect.x,self.rect.y]
    
    def get_size(self):
        return [self.rect.width,self.rect.height]

    def draw(self, target):
        pygame.draw.rect(target, COLORS["main_card"], self.rect, border_radius=BORDER_RADIUS)
        self.word_box.draw(target)
        self.input_text_box.draw(target)
        self.score_bar.draw(target)
        self.submit_button.draw(target)
        self.hint_box.draw(target)
        self.next_word_button.draw(target)

    def handle_event(self, event):
        self.next_word_button.handle_event(event)
        self.submit_button.handle_event(event)
        self.input_text_box.handle_event(event)
        return
    
    
