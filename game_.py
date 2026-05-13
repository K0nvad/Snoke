# -- Credits ---------------------------------------------------------------
"""

Author:         Konrad Stempczynski
Student_id:     100548190
Module:         Technology project
Academic_year:  2020/2021

"""
# -- Import ----------------------------------------------------------------
import pygame, menu, gv, cl, random, fun, sys
from pygame.locals import *

# -- Declarations ----------------------------------------------------------
pygame.init()
pygame.font.init()
global length, difficulty, score, show_score
screen = gv.screen
center = "center"
right = "right"
left = "left"
up = "up"
down = "down"
relative = "relative"

popup_font = cl.fonts("arial", gv.black, 6)
buttons = cl.button_style(100 / 35, 14, [gv.grey, gv.light_grey, gv.dark_grey], popup_font, margin_bottom=7, alignup="bottom", align=center, sound=gv.click)

game_body = cl.body(gv.bgcolor)

eat = gv.eat
lose_sound = gv.lose_sound


def redraw():
    global show_score
    screen.fill(gv.bgcolor)
    if show_score:
        score_value = menu.create(score_div, cl.label("Score: " + str(score), font1, align=right, margin_top=1, margin_right=1)) # creating label with a score
    menu.insert(canvas)
    i = 0
    while i <= length: screen.blit(snoke.element[i].image, (snoke.element[i].x, snoke.element[i].y)); i += 1    # drawing snake
    screen.blit(apple.apple, (apple.x, apple.y))

    menu.insert(score_div)                  # drawing score label after snake so snake will be always under text
    if show_score:
        menu.uncreate(score_value, score_div)   # removing score value is necessary for updating score


def create_snoke(head, body, tail, size):
    global snoke, apple, length

    head = pygame.transform.scale(pygame.image.load(head), (size, size))            # creating snake parts and rotate them in 4 directions
    head = cl.rotation(head, pygame.transform.rotate(head, 90), pygame.transform.rotate(head, 180), pygame.transform.rotate(head, -90))
    body = pygame.transform.scale(pygame.image.load(body), (size, size))
    body = cl.rotation(body, pygame.transform.rotate(body, 90), pygame.transform.rotate(body, 180), pygame.transform.rotate(body, -90))
    tail = pygame.transform.scale(pygame.image.load(tail), (size, size))
    tail = cl.rotation(tail, pygame.transform.rotate(tail, 90), pygame.transform.rotate(tail, 180), pygame.transform.rotate(tail, -90))

    snoke = cl.snoke(head, body, tail, size)

    random_position = 0
    while canvas.xy[0][0] + snoke.size * length > canvas.cell[random_position].x or canvas.cell[random_position].x > canvas.xy[1][0] - snoke.size * length - snoke.size * 3 or\
            canvas.xy[0][1] + snoke.size * 3 > canvas.cell[random_position].y or canvas.xy[3][1] - snoke.size * 3 < canvas.cell[random_position].y:
        # snake cannot spawn too close to the wall
        random_position = random.randint(0, canvas.cell_range[0] * canvas.cell_range[1] - 1)

    snoke.element += [cl.element(head.right, canvas.cell[random_position].x, canvas.cell[random_position].y, right)]

    i = 1
    while i < length: snoke.element += [cl.element(body.right, snoke.element[0].x - snoke.size * i, snoke.element[0].y, right)]; i += 1 # adding body to snake
    else: snoke.element += [cl.element(tail.right, snoke.element[0].x - snoke.size * length, snoke.element[0].y, right)] # adding tail

    apple = cl.apple(pygame.image.load("apple.png"), snoke.size)                # crating an apple
    apple.apple = pygame.transform.scale(apple.apple, (snoke.size, snoke.size))

    random_position = random.randint(0, (canvas.cell_range[0] * canvas.cell_range[1] - 1)) # placing apple in the random place on the map
    apple.x, apple.y = canvas.cell[random_position].x, canvas.cell[random_position].y

    canvas.cell[random_position].apple = True   # telling cell that it contain the apple
    apple.cell = random_position                # telling apple where it is


def pause():    # pause the game
    pause_popup = menu.create(game_body, cl.popup(3 / 2, 30, gv.dark_grey, gv.black, 4, align=center, alignup=center, sound=gv.click))
    pause_id = cl.id(margin_top=6)
    popup_font = cl.fonts("arial", gv.black, 3)

    div1 = menu.create(pause_popup, cl.div(80, 70, align=center))

    menu.create(div1, cl.button("Resume", "resume", buttons, align=center, position=relative, id=pause_id))
    menu.create(div1, cl.button("Exit to menu", "exit", buttons, font=popup_font, align=center, position=relative, id=pause_id))
    menu.create(div1, cl.button("Exit to desktop", "total_exit", buttons, font=popup_font, align=center, position=relative, id=pause_id))

    pygame.mixer.music.load(gv.theme_music)
    pygame.mixer.music.play(-1, 0.0)

    while pause_popup.visible:
        button = fun.mk()

        choice = menu.click(pause_popup)

        if button == "esc" or choice == "resume" or choice == "cancel" or button == "enter":
            pause_popup.visible = False

            pygame.mixer.music.load(gv.game_music)
            pygame.mixer.music.play(-1, 0.0)
            result = "resume"

        if choice == "exit":
            pause_popup.visible = False
            result = "exit"

        if choice == "total_exit" or button == "quit":
            pause_popup_1 = menu.create(pause_popup, cl.popup(3 / 1, 30, gv.dark_grey, gv.black, 4, align=center, alignup="bottom", sound=gv.click))
            pause_buttons_1 = cl.button_style(100 / 35, 10, [gv.grey, gv.light_grey, gv.dark_grey], popup_font, margin_bottom=7, alignup="bottom", align=center, sound=gv.click)

            menu.create(pause_popup_1, cl.button("No", "no", pause_buttons_1, margin_right=20))
            menu.create(pause_popup_1, cl.button("Yes", "yes", pause_buttons_1, margin_left=20))
            menu.create(pause_popup_1, cl.label("Are you sure you want to exit?",  popup_font, align=center, margin_top=5))

            while pause_popup_1.visible:
                pause_popup.visible = False
                button = fun.mk()
                menu.insert(canvas)
                menu.insert(pause_popup_1)
                choice = menu.click(pause_popup_1)
                if choice == "yes" or button == "enter":
                    pygame.quit()
                    print("\nThank you for game :)")
                    sys.exit()
                if choice == "no" or button == "esc" or choice == "cancel":
                    pause_popup_1.visible = False
                    pause_popup.visible = True
                    menu.uncreate(pause_popup_1, pause_popup)
                fun.u()

        redraw()
        menu.insert(pause_popup)
        fun.u()

    return result


def game_lost():    # game over
    global length, score, difficulty

    lose_sound.play(1, 150)

    high_score_list = open("high_score", "r")   # read the high score for your difficulty
    i = 0
    j = 0
    score_table = high_score_list.read()
    loop = True
    while loop:
        if score_table[i] == ",":              # search or ','
            if score_table[j] == str(difficulty):   # if found difficulty is current one
                k = j
                while k < i:
                    if score_table[k] == "-":       # search for '-'
                        high_score = int(score_table[k + 2:i])  # every digit between '- ' and ',' is a high score value
                    k += 1
            j = i + 2

        if score_table[i] == "\n":
            loop = False
        i += 1
    high_score_list.close()

    popup_font_1 = cl.fonts("arial", gv.light_grey, 8)
    popup_font_2 = cl.fonts("arial", gv.black, 5)
    popup_font_3 = cl.fonts("arial", gv.black, 7)

    lost_popup = menu.create(game_body, cl.popup(6 / 4, 40, gv.dark_grey, gv.black, 4, align=center, alignup=center, sound=gv.click, x_sign=False))

    menu.create(lost_popup, cl.button("Exit", "exit", buttons, margin_right=20))
    menu.create(lost_popup, cl.button("Retry", "retry", buttons, margin_left=20))
    menu.create(lost_popup, cl.label("You lost!", popup_font_3, align=center, margin_top=5, position=relative))

    if score <= high_score:
        menu.create(lost_popup, cl.label("Your score is: " + str(score), popup_font_1, align=center, position=relative, margin_top=3))
        menu.create(lost_popup, cl.label("Highest score: " + str(high_score), popup_font_2, align=center, position=relative, margin_top=3))

    else:
        high_score_list = open("high_score", "w")
        i = 0
        while i < len(score_table):
            if score_table[i] == "-" and score_table[i - 2] == str(difficulty):
                j = i + 2
                while j < len(score_table):
                    if score_table[j] == ",":
                        k = j
                        j = len(score_table)        # if you found that you was looking for quit the loop
                    j += 1
                score_table = score_table[:i + 2] + str(score) + score_table[k:]   # keep everything overwrite only score
            i += 1
        high_score_list.write(score_table)
        high_score_list.close()

        menu.create(lost_popup, cl.label("New high score!", popup_font_1, align=center, position=relative, margin_top=3))
        menu.create(lost_popup, cl.label("Your score is: " + str(score), popup_font_3, align=center, position=relative, margin_top=3))

    while lost_popup.visible:
        button = fun.mk()

        choice = menu.click(lost_popup)

        if button == "quit":
            pause()
        if choice == "exit" or button == "esc":
            lost_popup.visible = False
            return "exit"
        if choice == "retry" or button == "enter":
            lost_popup.visible = False
            return "retry"

        redraw()
        menu.insert(lost_popup)
        fun.u()


def applehit(snoke, apple):
    global length, score
    if canvas.cell[apple.cell].rect.collidepoint(snoke.mouth):
        canvas.cell[apple.cell].apple = False       # there is no more apple

        eat.play(1, 150)
        length += 1
        score += 1

        if snoke.element[length - 1].direction == right:    # add one more part of the snake with the direction of the previous one
            snoke.element[length - 1].image = snoke.body.right
            snoke.element += [cl.element(snoke.tail.right, snoke.element[length - 1].x - snoke.size, snoke.element[length - 1].y, right)]

        if snoke.element[length - 1].direction == up:
            snoke.element[length - 1].image = snoke.body.up
            snoke.element += [cl.element(snoke.tail.up, snoke.element[length - 1].x, snoke.element[length - 1].y + snoke.size, up)]

        if snoke.element[length - 1].direction == left:
            snoke.element[length - 1].image = snoke.body.left
            snoke.element += [cl.element(snoke.tail.left, snoke.element[length - 1].x + snoke.size, snoke.element[length - 1].y, left)]

        if snoke.element[length - 1].direction == down:
            snoke.element[length - 1].image = snoke.body.down
            snoke.element += [cl.element(snoke.tail.down, snoke.element[length - 1].x, snoke.element[length - 1].y - snoke.size, down)]

        random_position = random.randint(0, canvas.cell_range[0] * canvas.cell_range[1] - 1)        # spawn apple somewhere
        i = 0
        while i < length:       # if apple spawned on snake, spawn in somethere else
            while Rect(snoke.element[i].x, snoke.element[i].y, snoke.size, snoke.size).collidepoint(canvas.cell[random_position].x, canvas.cell[random_position].y):
                random_position = random.randint(0, canvas.cell_range[0] * canvas.cell_range[1] - 1)
            i += 1

        canvas.cell[random_position].apple = True   # wherever apple is this cell has an apple
        apple.x, apple.y = canvas.cell[random_position].x, canvas.cell[random_position].y
        apple.cell = random_position


def hityourself():
    for event in snoke.element:
        if snoke.element.index(event) != 0:
            hit_box = Rect(event.x, event.y, snoke.size, snoke.size) # creating a hit box
            if hit_box.collidepoint(snoke.mouth):                    # checking if snake hit it
                choice = game_lost()
                if choice == "exit":
                    return "exit"
                elif choice == "retry":
                    return "retry"


def restart():  # restart all game values
    global length, score
    length = default_length
    score = 0
    create_snoke("head.png", "body.png", "tail.png", snoke.size)
    snoke.turn_point = []
    mouth()
    return right


def create_cells():
    i = 0
    while i < canvas.height / canvas.cell_size:
        j = 0
        while j < canvas.width / canvas.cell_size:canvas.cell += [cl.cell(canvas.xy[0][1] + canvas.cell_size * j, canvas.xy[0][0] + canvas.cell_size * i)]; j += 1
        i += 1

    canvas.cell_range = (j, i)  # width, height

    i = 0 # giving rect attribute to every cell
    while i < canvas.cell_range[0] * canvas.cell_range[1]: canvas.cell[i].rect = Rect(canvas.cell[i].x, canvas.cell[i].y, canvas.cell_size, canvas.cell_size); i += 1


def mouth():    # the point in which will eat apple and will hit your self
    global difficulty
    if difficulty == 0: # if the snake is moving very slowly and it turn this point has no time to escape from next part of the body
        if snoke.element[0].direction == right: # because of that this point must be closer to the snake edge
            snoke.mouth = [snoke.element[0].x + snoke.size - snoke.size / 10, snoke.element[0].y + snoke.size / 2]
        if snoke.element[0].direction == left:
            snoke.mouth = [snoke.element[0].x + snoke.size / 10, snoke.element[0].y + snoke.size / 2]
        if snoke.element[0].direction == up:
            snoke.mouth = [snoke.element[0].x + snoke.size / 2, snoke.element[0].y + snoke.size / 10]
        if snoke.element[0].direction == down:
            snoke.mouth = [snoke.element[0].x + snoke.size / 2, snoke.element[0].y + snoke.size - snoke.size / 10]
    else:
        if snoke.element[0].direction == right: # Otherwise is snake is moving very fast its hard to turn near map eadge, so this point is little bit deeper
            snoke.mouth = [snoke.element[0].x + snoke.size - snoke.size / 4, snoke.element[0].y + snoke.size / 2]
        if snoke.element[0].direction == left:
            snoke.mouth = [snoke.element[0].x + snoke.size / 4, snoke.element[0].y + snoke.size / 2]
        if snoke.element[0].direction == up:
            snoke.mouth = [snoke.element[0].x + snoke.size / 2, snoke.element[0].y + snoke.size / 4]
        if snoke.element[0].direction == down:
            snoke.mouth = [snoke.element[0].x + snoke.size / 2, snoke.element[0].y + snoke.size - snoke.size / 4]


# -- Game ------------------------------------------------------------------
snoke_size = 7 # its 7% of screen height; size of snake is the same value as size of cell
default_length = 4

length = default_length
score = 0

snoke_size = size = int(gv.screen_size[1] * snoke_size / 100)
canvas_width = 0
while canvas_width < gv.screen_size[0]: canvas_width += snoke_size # checking how many cells fit in current screen
canvas_width -= snoke_size # -1 to keep edges

canvas_height = 0
while canvas_height < gv.screen_size[1]: canvas_height += snoke_size
canvas_height -= snoke_size * 2 # -2 to have more keep more space on the top and bottom

canvas = menu.create(game_body, cl.canvas(canvas_width, canvas_height, bgcolor=gv.dark_grey, align=center, cell_size=snoke_size, margin_top=3, border_size=1, border_color=gv.black))
create_cells()
create_snoke("head.png", "body.png", "tail.png", snoke_size)
del snoke_size # won't need this any more

font1 = cl.fonts("arial", gv.white, 7)
score_div = menu.create(canvas, cl.div(18, 10, align=right))


def game():
    global length, score, difficulty, show_score

    difficulty, control_relative, full_screen, cells, music_volume, sounds_volume, show_score = gv.settings_update()

    pygame.mixer.music.load(gv.game_music)
    pygame.mixer.music.play(-1, 0.0)

    eat.set_volume(sounds_volume)
    lose_sound.set_volume(sounds_volume)

    if cells:
        canvas.draw_cells = True
    else:
        canvas.draw_cells = False

    direction = right

    if difficulty == 0:
        speed = snoke.size / 4
    elif difficulty == 1:
        speed = snoke.size / 3
    else:
        speed = snoke.size / 2

    while True: #main game loop

        mouth()
        applehit(snoke, apple)

        odirection = direction # original direction
        direction = fun.control_relative(direction) if control_relative else fun.game_keyboard(direction)

        if canvas.rect.collidepoint(snoke.mouth): # if snake is still in canvas check if he hit himself
            choice = hityourself()
            if direction == "quit":    # if pressed button is esc
                choice = pause()
                direction = odirection  # go back to original direction
        else:                                     # if he is not he hit the edge
            choice = game_lost()

        if choice == "exit":   # if game_lost returned exit
            restart()
            return

        elif choice == "retry": # if game_lost returned retry
            direction = restart()

        if direction != odirection: # it means turn has happened
            i = 0
            while i < canvas.cell_range[0] * canvas.cell_range[1]: # check every cell to find out where is the turn point
                mouth()
                if canvas.cell[i].rect.collidepoint(snoke.mouth): snoke.turn_point += [cl.turn_point(i, odirection, direction)] #it's here :) let's heep that information
                i += 1

        if snoke.turn_point: # if list of turn points exist turn your snake
            fun.turning(canvas, snoke, length)

        i = 0 # move forward
        while i <= length: fun.moving(snoke.element[i], speed); i += 1

        redraw() # input everytning on the screen
        fun.u()  # update the screen

