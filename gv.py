# -----------------------
# |  Global Variables   |
# -----------------------
import pygame, pyautogui

pygame.init()


def settings_update():          # reading settings from text file
    settings = []
    with open("save_settings", "r") as f:
        for event in f:
            i = 0
            j = 0
            while i < len(event):
                if event[i] == ",":     # searching for ','
                    if event[j: i] == "True":   #everything between last ',' or and next one
                        settings += [True]
                    elif event[j: i] == "False":
                        settings += [False]
                    else:
                        settings += [event[j: i]]
                    j = i + 2
                i += 1
    f.close()

    # -- Volume --------------------------------------
    music_volume = float(settings[0])
    sounds_volume = float(settings[1])

    # -- Game ----------------------------------------
    difficulty = int(settings[2])
    full_screen = settings[3]
    control_relative = settings[4]
    cells = settings[5]
    score = settings[6]

    return difficulty, control_relative, full_screen, cells, music_volume, sounds_volume, score


difficulty, control_relative, full_screen, cells, music_volume, sounds_volume, score = settings_update()

# -- Music --------------------------------------
theme_music = 'background.mp3' # https://www.bensound.com/
game_music = 'background_1.mp3' # https://www.bensound.com/


click = pygame.mixer.Sound("click.wav")  # https://soundbible.com
click.set_volume(sounds_volume / 2 / 100)
eat = pygame.mixer.Sound("eat.wav")  # https://mixkit.co/
lose_sound = pygame.mixer.Sound("lose.wav") # https://mixkit.co/

# -- Screen --------------------------------------
if full_screen:
    screen_size = (pyautogui.size())
    screen = pygame.display.set_mode(screen_size, pygame.NOFRAME)
else:
    screen_size = (1000, 600)
    screen = pygame.display.set_mode(screen_size)
fps = 60

# -- Mouse ---------------------------------------
mouse = [0, 0]
mouse_click = False

# -- Colors --------------------------------------
bgcolor = (65, 65, 65)
light_grey = (180, 180, 180)
grey = (150, 150, 150)
dark_grey = (50, 50, 50)
black = (0, 0, 0)
white = (255, 255, 255)

