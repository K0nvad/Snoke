# -- Credits ---------------------------------------------------------------
"""

Author:         Konrad Stempczynski
Student_id:     100548190
Module:         Technology project
Academic_year:  2020/2021

"""
# -- Import ----------------------------------------------------------------
import pygame, gv, cl, fun
from pygame.locals import *

pygame.init()
# -- Declarations ----------------------------------------------------------
screen_size = gv.screen_size
screen = gv.screen
center = "center"
right = "right"
left = "left"
absolute = "absolute"
relative = "relative"
top = "top"
bottom = "bottom"


# -- Functions -------------------------------------------------------------
def per(input, max):    # percent
    output = input * max / 100
    return output


def rect_drawer(object):    # every element has 4 points defined as 2 dimension table xy[0 - 4][0-1]
    object.xy[1][0] = object.xy[0][0] + object.width                                          # x-y
    object.xy[1][1] = object.xy[0][1]
    object.xy[2][0] = object.xy[1][0]
    object.xy[2][1] = object.xy[0][1] + object.height
    object.xy[3][0] = object.xy[0][0]
    object.xy[3][1] = object.xy[2][1]
    try:                  # try because not every object has defined margins
        object.xy[1][0] += object.margin_right
        object.xy[2][0] += object.margin_right
        object.xy[2][1] += object.margin_bottom
        object.xy[3][1] += object.margin_bottom
    except AttributeError:
        pass


def id_style(object):       # if id has something that object doesn't have. Id will update empty data
    if object.margin is None:
        object.margin = object.id.margin
    if object.position is None:
        object.position = object.id.position
    if object.align is None:
        object.align = object.id.align
    if object.alignup is None:
        object.alignup = object.id.alignup
    try:                    # not every type of object has attribute sound
        if object.sound is None:
           object.sound = object.id.sound
    except AttributeError:
        pass
    try:                    # not every type of object has attribute border
        if object.border_size is None:
            object.border_size = object.id.border_size
        if object.border_color is None:
            object.border_color = object.id.border_color
    except AttributeError:
        pass


def margins(object, div):
    if object.margin_left is None:          # every empty margin_side is updating with margin value
        if object.id.margin_left is None:   # if there is no value checking if id has it
            object.margin_left = object.margin
        else:
            object.margin_left = object.id.margin_left

    if object.margin_right is None:
        if object.id.margin_right is None:
            object.margin_right = object.margin
        else:
            object.margin_right = object.id.margin_right

    if object.margin_top is None:
        if object.id.margin_top is None:
            object.margin_top = object.margin
        else:
            object.margin_top = object.id.margin_top

    if object.margin_bottom is None:
        if object.id.margin_bottom is None:
            object.margin_bottom = object.margin
        else:
            object.margin_bottom = object.id.margin_bottom

    object.margin_left = per(object.margin_left, div.width)     # calculating margins from % to px
    object.margin_right = per(object.margin_right, div.width)
    object.margin_top = per(object.margin_top, div.height)
    object.margin_bottom = per(object.margin_bottom, div.height)

    rect_drawer(object)


def align(object, div):
    # -- Left --
    if object.align == left:
        object.xy[0][0] = div.xy[0][0] + object.margin_left     # applying margins
        object.xy[0][1] = div.xy[0][1] + object.margin_top

        # -- Relative --
        if object.position == relative:
            div.grelative[0] = div.xy[0][0]  # creating rectangle of occupied space in y direction
            div.grelative[1] = div.xy[0][1]  # right now height is 0 because there is no objects
            div.grelative[2] = div.width

            if div.lrelative.height < object.height + object.margin_top + object.margin_bottom:
                div.lrelative.height = object.height + object.margin_top + object.margin_bottom # updating height to the tallest object in the row

            rect_drawer(div.lrelative)   # creating rectangle of occupied space in x direction

            if not div.lrelative.object_tag:    # if it's fist object in the row
                object.xy[0][0] = div.xy[0][0] + object.margin_left
            else:                               # if not move it to the end of previous object, remember about margins
                object.xy[0][0] = div.lrelative.object_tag[-1].xy[1][0] + object.margin_left + div.lrelative.object_tag[-1].margin_right

            rect_drawer(object)                 # keep all points updated
            object.xy[0][1] += div.grelative[3] # move object to the height of the line
            div.lrelative.object_tag += [object]    # add updated object to lists of left relative objects

            if div.xy[1][0] < object.xy[1][0]:   # if there is no more space on the right
                object.xy[0][0] = div.xy[0][0] + object.margin_left #move object to the beginning of the div
                rect_drawer(object)             # keep updated
                div.grelative[3] += div.lrelative.height    # add to occupied vertical space height of highest object of horizontal occupied space
                div.lrelative.height = 0        # reset the horizontal occupied space
                object.xy[0][1] = div.grelative[3] + div.xy[0][1] + object.margin_top   # move object to the next line

            if div.lrelative.height < object.height + object.margin_top + object.margin_bottom: # once more updating height to the tallest object in the row
                div.lrelative.height = object.height + object.margin_top + object.margin_bottom # it is necessary before and after positioning

    # -- Center --
    if object.align == center:
        # -- Absolute --
        if object.position == absolute: # calculating half of object width. Moving top left corner to the center and moving it half of its width in left direction
            object.xy[0][0] = round(((div.width - object.width) / 2), None) + div.xy[0][0] + object.margin_left - object.margin_right
        # -- Relative --
        if object.position == relative: # basically the same thing as with position relative on left, but with more calculations
            object.xy[0][1] = div.grelative[3] + object.margin_top + div.xy[0][1]
            rect_drawer(object)
            if not div.crelative.object_tag:
                object.xy[0][0] = div.width / 2 + div.xy[0][0] + object.margin_left
            else:
                object.xy[0][0] = div.crelative.object_tag[-1].xy[1][0] + object.margin_left
            rect_drawer(object)
            div.crelative.object_tag += [object]
            for event in div.crelative.object_tag:
                event.xy[0][0] -= round((object.width / 2), None) + event.margin_left
                rect_drawer(event)
                if event.xy[0][0] < div.xy[0][0]:
                    for event2 in div.crelative.object_tag:
                        event2.xy[0][0] += round((object.width / 2), None) + event2.margin_left
                    rect_drawer(event)
                    div.grelative[3] += div.crelative.height
                    div.crelative.height = 0
                    object.xy[0] = [div.width / 2 + div.xy[0][0] + object.margin_left,
                                    div.grelative[3] + object.margin_top + div.xy[0][1]]
                    div.crelative.object_tag = [object]
                    rect_drawer(object)
            if div.crelative.height < object.height + object.margin_top + object.margin_bottom:
                div.crelative.height = object.height + object.margin_top + object.margin_bottom

    if object.align == right:   # right relative wasn't necessary for this project
        object.xy[0][0] = div.width + div.xy[0][0] - object.width - object.margin_right
        if object.position == relative:
            object.xy[0][1] = div.xy[0][1] + object.margin_top

    rect_drawer(object)


def alignup(object, div):
    if object.position == absolute: # relative was unnecessary for this project
        if object.alignup == top:   #if object top add margins
            object.xy[0][1] = div.xy[0][1] + object.margin_top

        if object.alignup == center:    #if object center move to the center, move up half of height and add margins
            object.xy[0][1] = (div.height - object.height) / 2 + div.xy[0][1] - object.margin_bottom + object.margin_top

        if object.alignup == bottom:    # if bottom move to the bottom, move up whole height and add margins
            object.xy[0][1] = div.height - object.height + div.xy[0][1] - object.margin_bottom
    rect_drawer(object)


def position_absolute(object):  # if attribute x and y are defined move object there
    if object.position == absolute and object.x is not None and object.y is not None:
        object.xy[0] = [object.x, object.y]
        rect_drawer(object)


def positioning(object, div): # do everything above in right order
    id_style(object)
    margins(object, div)
    align(object, div)
    alignup(object, div)
    position_absolute(object)
    rect_drawer(object)


# -- Objects -------------------------------------------------------------
def create(div, object):    # declaration how object will look like
    if object.__class__ == cl.div:
        object.width = per(object.width, div.width)     # everything must be relative to size of the screen
        object.height = per(object.height, div.height)
        positioning(object, div)                        # place it in right place
        object.rect = Rect(object.xy[0][0], object.xy[0][1], object.width, object.height)   # draw rect for this

    if object.__class__ == cl.canvas:   # canvas works like div, but cell can be drawn on this
        if object.bgcolor is None:
            object.bgcolor = div.bgcolor
        positioning(object, div)
        object.rect = Rect(object.xy[0][0], object.xy[0][1], object.width, object.height)

    if object.__class__ == cl.button:
        object.style.width = screen_size[0] * object.style.size / 100      # button has a ratio, and percent of the screen it will cover
        object.style.height = object.style.width / object.style.ratio
        object.width = object.style.width
        object.height = object.style.height

        if object.font is None:                                         # if button is assigned to button_style, button parameters still can be changed
            object.font = object.style.font
        if object.sound is None:
            object.sound = object.style.sound
        if object.id is None:
            object.id = object.style.id
        try:
            object.color0 = object.style.color[0][:]                   # button can hold 3 colors, normal, selected (if mouse is above) and clicked (if mouse click)
        except TypeError:
            object.color0 = object.style.color                         # but it can be less than 3
        try:
            object.color1 = object.style.color[1][:]
        except TypeError:
            object.color1 = object.style.color
        try:
            object.color2 = object.style.color[2][:]
        except TypeError:
            object.color2 = object.style.color

        if object.position is None:
            object.position = object.style.position
        if object.align is None:
            object.align = object.style.align
        if object.alignup is None:
            object.alignup = object.style.alignup
        if object.margin is None:
            object.margin = object.style.margin
        if object.margin_left is None:
            object.margin_left = object.style.margin_left
        if object.margin_right is None:
            object.margin_right = object.style.margin_right
        if object.margin_top is None:
            object.margin_top = object.style.margin_top
        if object.margin_bottom is None:
            object.margin_bottom = object.style.margin_bottom

        positioning(object, div)                # finally positioning

        object.text_style = pygame.font.SysFont(object.font.family, object.font.size).render(object.text, True, object.font.color)
        object.rect = Rect(object.xy[0][0], object.xy[0][1], object.width, object.height)       # generating the text

    if object.__class__ == cl.picture:
        object.width = screen_size[0] * object.size / 100   # scale picture
        object.height = object.width / object.ratio
        positioning(object, div)
        object.transformed = pygame.transform.scale(pygame.image.load(object.source), (round(object.width, None), round(object.height, None)))

    if object.__class__ == cl.label:
        object.text_style = pygame.font.SysFont(object.font.family, object.font.size).render(object.text, True, object.font.color) # creating the text
        object.rect = object.text_style.get_rect()

        object.width = object.rect[2]   # it's necessary for right positioning
        object.height = object.rect[3]

        positioning(object, div)

        object.rect = Rect(object.xy[0][0], object.xy[0][1], object.width, object.height) # updating object rect

    if object.__class__ == cl.slider:
        positioning(object, div)
        object.height = round(per(object.height, screen_size[1]), None)
        object.width = round(per(object.width, screen_size[0]), None)
        object.bar.width = round(per(object.bar.width, screen_size[0]), None)
        object.bar.height = round(per(object.bar.height, screen_size[1]), None)

        object.xy[0][1] -= object.height / 2        # putting slider line in the center of slider bar
        object.xy[0][1] += object.bar.height / 2

        rect_drawer(object)

        object.bar.xy[0][0] = object.xy[0][0] + object.default * object.width / 100 - object.bar.width / 2 # placing bar in the default value
        object.bar.xy[0][1] = object.xy[0][1] - object.bar.height / 2

        try:                                    # same thing as with buttons
            object.bar.color0 = object.bar_color[0][:]
        except TypeError:
            object.bar.color0 = object.bar_color
        try:
            object.bar.color1 = object.bar_color[1][:]
        except TypeError:
            object.bar.color1 = object.bar_color
        try:
            object.bar.color2 = object.bar_color[2][:]
        except TypeError:
            object.bar.color2 = object.bar_color

    if object.__class__ == cl.popup:
        object.width = screen_size[0] * object.size / 100       # popup works like div, but with extra features
        object.height = round((object.width / object.ratio), None)

        positioning(object, div)

        if object.x_sign:               # if x sign in the right corner exist, create it
            object.cancel = create(object, cl.tickbox("cancel", 2, 'x', [gv.grey, gv.light_grey, gv.dark_grey], 0, (0, 0, 0), align=right))
            object.cancel.xy[0][1] = object.xy[0][1] - object.cancel.width * 1.1
            object.cancel.rect = Rect(object.cancel.xy[0][0], object.cancel.xy[0][1], object.cancel.width, object.cancel.width)

    if object.__class__ == cl.tickbox:
        object.value = object.default   # put it in the default position

        try:
            object.color0 = object.color[0][:]
        except TypeError:
            object.color0 = object.color
        try:
            object.color1 = object.color[1][:]
        except TypeError:
            object.color1 = object.color
        try:
            object.color2 = object.color[2][:]
        except TypeError:
            object.color2 = object.color

        object.width = object.size * screen_size[0] / 100
        object.height = object.width    # it's always a square
        positioning(object, div)
        rect_drawer(object)
        object.rect = Rect(object.xy[0][0], object.xy[0][1], object.width, object.height)

    if object.__class__ == cl.switch:
        object.height = screen_size[1] * object.size / 100
        object.width = object.height / object.ratio
        positioning(object, div)
        rect_drawer(object)

        if object.font_size is None:    # if font size in undeclared font size is height of object
            object.font_size = round(object.height, None)
        else:
            object.font_size = per(object.font_size, object.height)

        object.bar.xy[0][1] = object.xy[0][1]   # bar will be always in the same level as object
        object.bar.height = object.height       # bar will always has the same height as object
        object.bar.width = object.width / len(object.values) # bar will have width as an object divided by amount of options
        try:
            object.bar.color0 = object.color[0][:]
        except TypeError:
            object.bar.color0 = object.color
        try:
            object.bar.color1 = object.color[1][:]
        except TypeError:
            object.bar.color1 = object.color
        try:
            object.bar.color2 = object.color[2][:]
        except TypeError:
            object.bar.color2 = object.color

    div.object += [object]  # every div ( and canvas and popup) has a list of object inside of it
    return object           # you can hold object as a variable, but it is not necessary


def insert(object):     # draw declared objects
    if object.__class__ == cl.body:
        for event in object.object: # if its body draw all object from the list of objects
            insert(event)

    if object.__class__ == cl.div or object.__class__ == cl.canvas:
        if object.border_size is not None:  # draw borders
            border_size = per(object.border_size, screen_size[1])
            pygame.draw.rect(screen, object.border_color, (object.xy[0][0] - border_size, object.xy[0][1] - border_size, object.width + border_size * 2 , object.height + border_size * 2))

        if object.bgcolor:  # fill with background color
            pygame.draw.rect(screen, object.bgcolor, (object.xy[0][0], object.xy[0][1], object.width, object.height))

        if object.__class__ == cl.canvas:
            if object.draw_cells:   # draw cells
                i = 1
                while i < object.width / object.cell_size: pygame.draw.line(screen, (100, 100, 100), (object.xy[0][0] + object.cell_size * i, object.xy[0][1]), (object.xy[3][0] + object.cell_size * i, object.xy[3][1])); i += 1
                i = 1
                while i < object.height / object.cell_size: pygame.draw.line(screen, (100, 100, 100), (object.xy[0][0], object.xy[0][1] + object.cell_size * i), (object.xy[1][0], object.xy[1][1] + object.cell_size * i)); i += 1

        for event in object.object: # draw all object in the list
            insert(event)

    if object.__class__ == cl.picture:
        screen.blit(object.transformed, (object.xy[0][0], object.xy[0][1]))
        # just a screen.blit

    if object.__class__ == cl.button:
        color = object.color0 # color the object in the right way
        if object.selected:
            color = object.color1
            if object.clicked:
                color = object.color2

        pygame.draw.rect(screen, color, (object.xy[0][0], object.xy[0][1], object.width, object.height)) # draw a rect

        rect = object.text_style.get_rect()
        rect_drawer(object)
        object.text_coords = (object.xy[0][0] + (object.width - rect[2]) / 2, object.xy[0][1] + (object.height - rect[3]) / 2)
        screen.blit(object.text_style, object.text_coords)  # put the text in

    if object.__class__ == cl.label:
        rect_drawer(object)
        object.text_coords = ((object.xy[0][0] + object.xy[1][0] - object.rect[2]) / 2, (object.xy[0][1] + object.xy[3][1] - object.rect[3]) / 2)
        screen.blit(object.text_style, object.text_coords) # put the text on the screen

    if object.__class__ == cl.slider:
        pygame.draw.line(screen, object.color, object.xy[0], object.xy[1], object.height) # draw slider line
        rect_drawer(object.bar)

        pygame.draw.rect(screen, object.bar.color0, (object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height)) # draw slider bar
        object.bar.value = ((object.bar.xy[0][0] - object.xy[0][0] - object.bar.width / 2) * 100 / object.width + object.bar.width / 2) # put it in the right place

        if object.bar.value < 0: # if somehow value will be less than 0 it will be 0
            object.bar.value = 0
        if object.bar.value > 100: # same thing, slider has value between 0 and 100
            object.bar.value = 100

        object.rect = Rect(object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height)

        if object.selected: # update right colors
            pygame.draw.rect(screen, object.bar.color1, (object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height))
        if object.clicked:
            pygame.draw.rect(screen, object.bar.color2, (object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height))

    if object.__class__ == cl.popup:
        if object.visible:
            if object.x_sign:   # create bigger border on the top if x sign is there
                pygame.draw.rect(screen, object.border_color, (object.xy[0][0] - object.border_size, object.xy[0][1] - object.cancel.width - object.border_size, object.width + object.border_size * 2, object.height + object.border_size * 2 + object.cancel.width))
            else:
                pygame.draw.rect(screen, object.border_color, (object.xy[0][0] - object.border_size, object.xy[0][1] - object.border_size, object.width + object.border_size * 2, object.height + object.border_size * 2))
            pygame.draw.rect(screen, object.bgcolor, (object.xy[0][0], object.xy[0][1], object.width, object.height))

            for event in object.object:     # update all object in the list
                insert(event)

    if object.__class__ == cl.tickbox:
        pygame.draw.rect(screen, object.border_color, (object.xy[0][0] - object.border, object.xy[0][1] - object.border,
                                                       object.width + object.border * 2, object.height + object.border * 2)) # draw a squere
        pygame.draw.rect(screen, object.color0, (object.xy[0][0], object.xy[0][1], object.width, object.height))

        if object.type == 'v':  # draw a tick
            lines = ((object.xy[0][0] / 0.99, object.xy[0][1] + object.height / 3),
                                            (object.xy[0][0] + object.width / 2, object.xy[0][1] + object.height / 1.2),
                                            (object.xy[0][0] + object.width * 1.3, object.xy[0][1] - object.width / 2))
        if object.type == 'x': # draw an x
            object.value = True # x will never change 
            lines = ((object.xy[0][0] + object.width * 0.2, object.xy[0][1] + object.width * 0.2),
                     (object.xy[0][0] + object.width - object.width * 0.2 - 1, object.xy[0][1] + object.width - object.width * 0.2),
                     (object.xy[0][0] + object.width / 2, object.xy[0][1] + object.width / 2),
                     (object.xy[0][0] + object.width - object.width * 0.2 - 1, object.xy[0][1] + object.width * 0.2),
                     (object.xy[0][0] + object.width * 0.2, object.xy[0][1] + object.width - object.width * 0.2)
                     )

        if object.value:    # updating the right colors and drawing tick 
            pygame.draw.lines(screen, object.border_color, False, lines, round(object.width / 5, None))
            
        if object.selected:
            pygame.draw.rect(screen, object.color1, (object.xy[0][0], object.xy[0][1], object.width, object.height))
            
            if object.value:
                pygame.draw.lines(screen, object.border_color, False, lines, round(object.width / 5, None))
                
        if object.clicked:
            pygame.draw.rect(screen, object.color2, (object.xy[0][0], object.xy[0][1], object.width, object.height))
            
            if object.value:
                pygame.draw.lines(screen, object.border_color, False, lines, round(object.width / 5, None))

    if object.__class__ == cl.switch:
        object.bar.xy[0][0] = object.xy[0][0] + object.width / len(object.values) * object.bar.value # placing bar in the right value
        object.rect = Rect(object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height)
        # drawing everything
        pygame.draw.rect(screen, object.border_color, (object.xy[0][0] - object.border_size, object.xy[0][1] - object.border_size, object.width + object.border_size * 2, object.height + object.border_size * 2))
        pygame.draw.rect(screen, object.bgcolor, (object.xy[0][0], object.xy[0][1], object.width, object.height))
        pygame.draw.rect(screen, object.bar.color0, (object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height))

        if object.selected: # color update
            pygame.draw.rect(screen, object.bar.color1, (object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height))
        if object.clicked:
            pygame.draw.rect(screen, object.bar.color2, (object.bar.xy[0][0], object.bar.xy[0][1], object.bar.width, object.bar.height))
            
        i = 0
        for event in object.values:
            if i != 0: # draw lines between values
                pygame.draw.line(screen, object.bar.color0, (object.width / len(object.values) * i + object.xy[0][0], object.xy[0][1]), (object.width / len(object.values) * i + object.xy[0][0], object.xy[0][1] + object.height), 1)
            if i == object.bar.value:
                color = object.font.color2
                if object.selected:
                    color = object.font.color1
                if object.clicked:
                    color = object.font.color2
            else:
                color = object.font.color

            text_style = pygame.font.SysFont(object.font.family, object.font_size).render(event, True, color)
            rect = text_style.get_rect()
            text_coords = (object.xy[0][0] + (object.bar.width - rect[2]) / 2 + object.width / len(object.values) * i, object.xy[0][1] + (object.bar.height - rect[3]) / 2)
            screen.blit(text_style, text_coords) # text update

            i += 1


def uncreate(object, div):
    del div.object[div.object.index(object)] # remove object from list of objects


def click(div):     # mouse click function
    choice = None   # choice is None as a default

    if div.__class__ == cl.body or div.__class__ == cl.div or div.__class__ == cl.popup:    # if given div is body
        main_body = div             # it's main body

    for event in div.object:        # checking every element of object list

        if event.__class__ == cl.div or event.__class__ == cl.popup: # if it's div or popup check their list too
            choice = click(event)

        if event.active:            # if object form the list is acitive
            if event.rect.collidepoint(gv.mouse):   # checking if mouse collide with object
                event.selected = True               # status change
                if gv.mouse_click:
                    try:  # try to play click sound
                        event.sound.play(1, 100)
                    except AttributeError:
                        pass
                while gv.mouse_click:               # as long as mouse is clicked..
                    event.clicked = True            # .. mouse is clicked
                    if event.__class__ == cl.button:        # if it's button
                        for event2 in pygame.event.get():   # for which check mouse actions
                            if event2.type == MOUSEBUTTONUP:    # if mouse in unclicked
                                gv.mouse = event2.pos       # give me mouse coords
                                gv.mouse_click = False      # set mouse as unclicked

                                if event.rect.collidepoint(gv.mouse):       # only if mouse is still colliding with button chose it
                                    event.clicked = False                   # back to normal status
                                    event.selected = False
                                    return event.function

                    if event.__class__ == cl.slider:
                        while event.xy[0][0] <= gv.mouse[0] <= event.xy[1][0] and gv.mouse_click:   # slider cannot leave his line
                            if main_body.__class__ == cl.body:
                                screen.fill(main_body.bgcolor)      # screen update # necessary because something is moving
                                insert(main_body)
                            if main_body.__class__ == cl.div or main_body.__class__ == cl.popup:
                                insert(main_body)

                            for event2 in pygame.event.get():   # every object must has it, one big for for all doesn't work
                                gv.mouse = event2.pos
                                if event2.type == MOUSEBUTTONUP:
                                    gv.mouse = event2.pos
                                    gv.mouse_click = False
                            insert(div)
                            fun.u()

                            event.bar.xy[0][0] = gv.mouse[0] - event.bar.width / 2
                            rect_drawer(event.bar)

                        rect_drawer(event)

                        if event.bar.xy[0][0] < event.xy[0][0]: # blockade on left
                            event.bar.xy[0][0] = event.xy[0][0] - event.bar.width / 2

                        if event.bar.xy[1][0] > event.xy[1][0]: # blockade on right
                            event.bar.xy[0][0] = event.xy[1][0] - event.bar.width / 2

                        event.rect = Rect(event.bar.xy[0][0], event.bar.xy[0][1], event.bar.width, event.bar.height) # updating the rect
                        event.bar.value = (event.bar.xy[0][0] - event.xy[0][0] - event.bar.width / 2) * 100 / event.width + event.bar.width / 2 # updating the value

                        event.selected = False
                        event.clicked = False # updating status
                        return event.function

                    if event.__class__ == cl.tickbox:
                        for event2 in pygame.event.get():   # mouse control
                            if event2.type == MOUSEBUTTONUP:
                                gv.mouse = event2.pos
                                gv.mouse_click = False
                                if event.rect.collidepoint(gv.mouse):
                                    event.clicked = False
                                    event.selected = False

                                    if event.value:     # if it's ticked
                                        if event.type == 'v': # if its v type, change the value
                                            event.value = False # if its x do nothing
                                        return event.function

                                    else:       # if it's unticked change the value
                                        event.value = True
                                        return event.function

                    if event.__class__ == cl.switch:
                        for event2 in pygame.event.get():   # mouse control
                            if event2.type == MOUSEBUTTONUP:
                                gv.mouse = event2.pos
                                gv.mouse_click = False

                                if event.rect.collidepoint(gv.mouse):
                                    event.clicked = False
                                    event.selected = False
                                    event.bar.value += 1    # move one value foreword

                                    if event.bar.value == len(event.values):    # if it's end, go back to the begging
                                        event.bar.value = 0

                                    return event.function

                    insert(div)
                    fun.u()
                    event.clicked = False   # after all of that unclik the object

                fun.u() # screen update
            else:
                event.selected = False      # status change

    return choice                   # return choice
