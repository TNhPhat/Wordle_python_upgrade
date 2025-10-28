#SCREEN CONFIG
BASE_SCREEN_WIDTH = 1080
BASE_SCREEN_HEIGHT = 720
TITLE = "wordle"
FPS = 60
#PATH
RAW_WORDLIST_PATH = "assets\word_list\\valid-wordle-words.txt"
PROCESSED_WORDLIST_PATH = "assets\word_list\words_len_5.txt"
ICON_PATH = "assets\images\image.png"
COLORS = {
    "green": (121, 184, 81),
    "yellow": (243, 194, 55),
    "gray": (61, 64, 84),
    "red": (237,67,55),
    "black": (0, 0, 0),
    "white": (255, 255, 255),
    "darker_white":(240,240,240),
    "background":(25, 26, 36),
    "light_black":(25, 26, 36),
    "text_color":(57,62,76),
    "border_color":(65,68,88),
    "border_color_with_text":(123,127,152),
    "keyboard_key_color":(101,103,128),
    "main_card": (232,237,241),
    "word_box": (160,211,242),
    "word_box_text": (36,42,46),
    "input_click": (51,132,228),
    "input_not_click": (127,131,136),
    "placeholder": (150, 150, 150),
    "button": (72,149,239),
    "button_hover": (63,198,126)
}


#keyboard settings
KEYBOARD_CHAR = [['Q','W','E','R','T','Y','U','I','O','P'],
                 ['A','S','D','F','G','H','J','K','L'],
                 ['BACKSPACE','Z','X','C','V','B','N','M','ENTER']]
ALPHA_KEY_LEN = 50
KEY_SPACE = 4

#FONTS settings
FONT_NAME = "ClearSans-Bold"
FONT_PATH = "assets\\fonts\ClearSans-Bold.ttf"

#play_scene_AI_config
MAIN_CARD_WIDTH = 700
MAIN_CARD_HEIGHT = 650
MAIN_CARD_PADDING = 30
WORD_BOX_HEIGHT = 120
WORD_BOX_RADIUS = 15
WORD_TEXT_LABEL_SIZE = 15
WORD_TEXT_WORD_SIZE = 40
TEXT_INPUT_SIZE = 15
WORD_BOX_TEXT_INPUT_BOX_PADDING = 50
TEXT_INPUT_BOX_HEIGHT = 50
TEXT_INPUT_BOX_TITLE = "YOUR DEFINITION"
TEXT_INPUT_BOX_TITLE_SIZE = 20
TEXT_INPUT_BOX_TITLE_PADDING = 2
SCORE_BAR_HEIGHT = 20
SCORE_BAR_BUTTON_PADDING = 20
SCORE_BAR_TEXT_BOX_PADDING = 50
SCORE_BAR_FONT_SIZE = 20
SCORE_BAR_TEXT_PADDING = 30
BUTTON_HEIGHT = 50


#game config
WIN_STRING = "CONGRATULATION. YOU WIN!"
LOSE_STRING = "YOU LOST!"
PRESS_ANY_KEY_SRING = "Press any key to play again"
WIN_LOSE_FONT_SIZE = 50
PRESSED_ANY_KEY_FONT_SIZE = 25
DEFAULT_BLUR_AMOUNT = 8
DEFAULT_DARK_ALPHA = 200
LINE_SPACE = 5
SQUARE_COLOR = "light_black"
SQUARE_COLOR_BORDER = "border_color"
SQUARE_BORDER_THIN = 2
COLOR_TRANSITION_DURATION = 4
SQUARELEN = 70
BORDER_RADIUS = 10


#Game play settings
WORD_LENGTH = 5
MAX_GUESSES = 6