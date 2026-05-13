# ----------------
# |  Functions   |
# ----------------
# -- Import --
import pygame, gv
from pygame.locals import *

# -- Declarations --
right = "right"
left = "left"
up = "up"
down = "down"


# -- Functions --
def mk(): #mouse and keyboard
    for event in pygame.event.get():        # detecting mouse and few buttons
        if event.type == QUIT:
            return "quit"

        elif event.type == KEYUP and event.key == K_ESCAPE:
            return "esc"

        elif event.type == KEYDOWN and event.key == 13: # it's enter. K_KP_ENTER doesn't works for some reason
            return "enter"

        elif event.type == MOUSEMOTION:
            gv.mouse = event.pos

        elif event.type == MOUSEBUTTONDOWN:
            gv.mouse = event.pos
            gv.mouse_click = True

        elif event.type == MOUSEBUTTONUP:
            gv.mouse = event.pos
            gv.mouse_click = False



def u(): #screen update
    pygame.display.update()
    pygame.time.Clock().tick(gv.fps)


def game_keyboard(direction):       # detecting direction buttons. Arrows or WASD
    for event in pygame.event.get():
        if event.type == QUIT or (event.type == KEYUP and event.key == K_ESCAPE):
            direction = "quit"
        elif event.type == KEYDOWN:
            if (event.key == K_LEFT or event.key == K_a) and direction != right: direction = left
            if (event.key == K_RIGHT or event.key == K_d) and direction != left: direction = right
            if (event.key == K_UP or event.key == K_w) and direction != down: direction = up
            if (event.key == K_DOWN or event.key == K_s) and direction != up: direction = down

    return direction


def control_relative(direction):   # detecting relative direction buttons. Only right or left
    for event in pygame.event.get():
        if event.type == QUIT or (event.type == KEYUP and event.key == K_ESCAPE):
            direction = "quit"
        elif event.type == KEYDOWN:
            if event.key == K_LEFT or event.key == K_a:
                if direction == right: direction = up
                elif direction == up: direction = left
                elif direction == left: direction = down
                else: direction = right
            if event.key == K_RIGHT or event.key == K_d:
                if direction == right: direction = down
                elif direction == down: direction = left
                elif direction == left: direction = up
                else: direction = right

    return direction


def moving(element, speed):     # changing x or y coord with constant value
    if element.direction == right:
        element.x += speed

    if element.direction == up:
        element.y -= speed

    if element.direction == left:
        element.x -= speed

    if element.direction == down:
        element.y += speed


def turning(canvas, snoke, length): # turning function
    i = 0
    while i < len(snoke.turn_point):    # until there is still any turn point
        j = 0
        while j < len(snoke.turn_point):    # defence against having 2 turn points in the same place
            if canvas.cell[snoke.turn_point[i].cell].y == canvas.cell[snoke.turn_point[j].cell].y \
                    and canvas.cell[snoke.turn_point[i].cell].x == canvas.cell[snoke.turn_point[j].cell].x and i != j:
                if snoke.turn_point[j].odirection == right: # if it happens, move the second one one cell foreword
                    snoke.turn_point[j].cell += 1
                if snoke.turn_point[j].odirection == left:
                    snoke.turn_point[j].cell -= 1
                if snoke.turn_point[j].odirection == up:
                    snoke.turn_point[j].cell -= canvas.cell_range[0]
                if snoke.turn_point[j].odirection == down:
                    snoke.turn_point[j].cell += canvas.cell_range[0]
            j += 1
        i += 1

        i = 0
        while i < len(snoke.turn_point):        # another loop checking every turn point
            j = 0
            while j <= length:                  # loop checking every part of snake
                try:
                    # -- --                     # checking if given element reached turn point
                    if snoke.turn_point[i].odirection == right and \
                            canvas.cell[snoke.turn_point[i].cell].x + snoke.size > snoke.element[j].x >= canvas.cell[snoke.turn_point[i].cell].x and \
                            snoke.element[j].y == canvas.cell[snoke.turn_point[i].cell].y:

                        snoke.element[j].x = canvas.cell[snoke.turn_point[i].cell].x    # just in case if element moved little bit to much foreword
                        snoke.element[j].direction = snoke.turn_point[i].direction      # turning the element

                        if snoke.turn_point[i].direction == up:                         # changing the element picture orientation
                            if j == 0:
                                snoke.element[j].image = snoke.head.up
                            elif j == length:
                                snoke.element[j].image = snoke.tail.up
                            else:
                                snoke.element[j].image = snoke.body.up

                        if j != 0:
                            snoke.element[j].y = snoke.element[j - 1].y + snoke.size    # it is necessary to keep the same gap between elements

                        if snoke.turn_point[i].direction == down:
                            if j == 0:
                                snoke.element[j].image = snoke.head.down
                            elif j == length:
                                snoke.element[j].image = snoke.tail.down
                            else:
                                snoke.element[j].image = snoke.body.down
                            if j != 0:
                                snoke.element[j].y = snoke.element[j - 1].y - snoke.size

                        if j == length:                                                 # if last element of snake turned delete this turn point
                            del snoke.turn_point[i]

                    # -- --
                    if snoke.turn_point[i].odirection == up and \
                            canvas.cell[snoke.turn_point[i].cell].y - snoke.size < snoke.element[j].y <= canvas.cell[snoke.turn_point[i].cell].y and \
                            snoke.element[j].x == canvas.cell[snoke.turn_point[i].cell].x:

                        snoke.element[j].y = canvas.cell[snoke.turn_point[i].cell].y
                        snoke.element[j].direction = snoke.turn_point[i].direction

                        if snoke.turn_point[i].direction == left:
                            if j == 0:
                                snoke.element[j].image = snoke.head.left
                            elif j == length:
                                snoke.element[j].image = snoke.tail.left
                            else:
                                snoke.element[j].image = snoke.body.left

                        if j != 0:
                            snoke.element[j].x = snoke.element[j - 1].x + snoke.size

                        if snoke.turn_point[i].direction == right:
                            if j == 0:
                                snoke.element[j].image = snoke.head.right
                            elif j == length:
                                snoke.element[j].image = snoke.tail.right
                            else:
                                snoke.element[j].image = snoke.body.right
                            if j != 0:
                                snoke.element[j].x = snoke.element[j - 1].x - snoke.size

                        if j == length:
                            del snoke.turn_point[i]

                    # -- --
                    if snoke.turn_point[i].odirection == left and \
                            canvas.cell[snoke.turn_point[i].cell].x - snoke.size < snoke.element[j].x <= canvas.cell[snoke.turn_point[i].cell].x and \
                            snoke.element[j].y == canvas.cell[snoke.turn_point[i].cell].y:

                        snoke.element[j].x = canvas.cell[snoke.turn_point[i].cell].x
                        snoke.element[j].direction = snoke.turn_point[i].direction

                        if snoke.turn_point[i].direction == down:
                            if j == 0:
                                snoke.element[j].image = snoke.head.down
                            elif j == length:
                                snoke.element[j].image = snoke.tail.down
                            else:
                                snoke.element[j].image = snoke.body.down
                            if j != 0:
                                snoke.element[j].y = snoke.element[j - 1].y - snoke.size

                        if snoke.turn_point[i].direction == up:
                            if j == 0:
                                snoke.element[j].image = snoke.head.up
                            elif j == length:
                                snoke.element[j].image = snoke.tail.up
                            else:
                                snoke.element[j].image = snoke.body.up
                            if j != 0:
                                snoke.element[j].y = snoke.element[j - 1].y + snoke.size

                        if j == length:
                            del snoke.turn_point[i]

                    # -- --
                    if snoke.turn_point[i].odirection == down and \
                            canvas.cell[snoke.turn_point[i].cell].y + snoke.size > snoke.element[j].y >= canvas.cell[snoke.turn_point[i].cell].y and \
                            snoke.element[j].x == canvas.cell[snoke.turn_point[i].cell].x:

                        snoke.element[j].y = canvas.cell[snoke.turn_point[i].cell].y
                        snoke.element[j].direction = snoke.turn_point[i].direction

                        if snoke.turn_point[i].direction == right:
                            if j == 0:
                                snoke.element[j].image = snoke.head.right
                            elif j == length:
                                snoke.element[j].image = snoke.tail.right
                            else:
                                snoke.element[j].image = snoke.body.right
                            if j != 0:
                                snoke.element[j].x = snoke.element[j - 1].x - snoke.size

                        if snoke.turn_point[i].direction == left:
                            if j == 0:
                                snoke.element[j].image = snoke.head.left
                            elif j == length:
                                snoke.element[j].image = snoke.tail.left
                            else:
                                snoke.element[j].image = snoke.body.left
                            if j != 0:
                                snoke.element[j].x = snoke.element[j - 1].x + snoke.size

                        if j == length:
                            del snoke.turn_point[i]

                except IndexError:          # except Index error, because when one element table is deleted it cause the error
                    pass
                j += 1
            i += 1
