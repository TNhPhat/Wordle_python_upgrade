import sys, os, time
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from environment.setttings import BORDER_RADIUS,COLORS,FONT_PATH,TEXT_INPUT_SIZE,TEXT_INPUT_BOX_TITLE_SIZE,TEXT_INPUT_BOX_TITLE,TEXT_INPUT_BOX_TITLE_PADDING
from graphics.base_graphics import Drawable
import pygame
class TextInputBox(Drawable):
    def __init__(self,rect, max_lines=6,text = ""):
        super().__init__(scale=[1,1])
        self.rect = pygame.Rect(rect)
        self.font_title = pygame.font.Font(FONT_PATH,TEXT_INPUT_BOX_TITLE_SIZE)
        self.font = pygame.font.Font(FONT_PATH,TEXT_INPUT_SIZE)
        self.text = text
        self.active = False
        self.max_lines = max_lines
        self.cursor_pos = len(self.text)
        self.scroll_offset = 0

        self.place_holder = "Write your complete definition here..."
        self.cursor_visible = True
        self.cursor_timer = time.time()

        pygame.key.set_repeat(400, 40)

    def get_lines(self):
        lines = []
        words = self.text.split(' ')
        current_line = []
        max_width = self.rect.width - 20 
        for word in words:
            test_line = ' '.join(current_line + [word])
            if self.font.size(test_line)[0] <= max_width:
                current_line.append(word)
            else:
                lines.append(' '.join(current_line))
                current_line = [word]
        lines.append(' '.join(current_line))
        return lines
    
    def get_text(self):
        return self.text
    
    def update_layout(self, scale, window_width, window_height):
        self.scale = scale
        self.font_title = pygame.font.Font(FONT_PATH,round(TEXT_INPUT_BOX_TITLE_SIZE*min(scale)))
        self.font = pygame.font.Font(FONT_PATH,round(TEXT_INPUT_SIZE*min(scale)))
        return 
    
    def draw(self, target):
        word_title = self.font_title.render(TEXT_INPUT_BOX_TITLE, True, COLORS["word_box_text"])
        target.blit(word_title, (self.rect.x,round(self.rect.y - TEXT_INPUT_BOX_TITLE_PADDING*self.scale[1] - self.rect.height/2)))

        color = COLORS["input_click"]
        if not self.active:
            color = COLORS["input_not_click"]
        pygame.draw.rect(target, COLORS["white"], self.rect, border_radius=BORDER_RADIUS)
        pygame.draw.rect(target, color, self.rect, 2, border_radius=BORDER_RADIUS)

        text_rect = self.rect.inflate(-20, -20)
        lines = self.get_lines()
        line_height = self.font.get_linesize()

        if len(lines) > self.max_lines:
            self.scroll_offset = len(lines) - self.max_lines
        else:
            self.scroll_offset = 0

        y_pos = text_rect.top
        cursor_x, cursor_y = text_rect.left, text_rect.top

        if self.text.strip() == "" and not self.active:
            placeholder_color = COLORS["placeholder"]
            placeholder_surface = self.font.render(self.place_holder, True, placeholder_color)
            target.blit(placeholder_surface, (text_rect.left, text_rect.top))
        else:
            total_chars = 0
            for line in lines[self.scroll_offset:self.scroll_offset + self.max_lines]:
                text_surf = self.font.render(line, True, COLORS["text_color"])
                target.blit(text_surf, (text_rect.left, y_pos))
                line_len = len(line)
                if total_chars + line_len >= self.cursor_pos and cursor_y == text_rect.top:
                    rel_pos = self.cursor_pos - total_chars
                    cursor_x = text_rect.left + self.font.size(line[:rel_pos])[0]
                    cursor_y = y_pos
                total_chars += line_len + 1  
                y_pos += line_height


        if self.active:
            if time.time() - self.cursor_timer > 0.4:
                self.cursor_visible = not self.cursor_visible
                self.cursor_timer = time.time()
            if self.cursor_visible:
                pygame.draw.line(
                    target, COLORS["text_color"],
                    (cursor_x, cursor_y),
                    (cursor_x, cursor_y + self.font.get_height()), 2
                )
    def get_position(self):
        return [self.rect.x,self.rect.y]
    def get_size(self):
        return [self.rect.width,self.rect.height]
    def handle_event(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if self.rect.collidepoint(event.pos):
                self.active = True
            else:
                self.active = False
        
        if event.type == pygame.KEYDOWN and self.active:
            if event.key == pygame.K_BACKSPACE:
                if self.cursor_pos > 0:
                    self.text = self.text[:self.cursor_pos - 1] + self.text[self.cursor_pos:]
                    self.cursor_pos -= 1
            elif event.key == pygame.K_LEFT:
                self.cursor_pos = max(0, self.cursor_pos - 1)
            elif event.key == pygame.K_RIGHT:
                self.cursor_pos = min(len(self.text), self.cursor_pos + 1)
            elif event.key == pygame.K_RETURN:
                self.text += "\n"
                self.cursor_pos = len(self.text)
            else:
                self.text = self.text[:self.cursor_pos] + event.unicode + self.text[self.cursor_pos:]
                self.cursor_pos += 1