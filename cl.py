# ----------------
# |   Classes    |
# ----------------

import gv, pygame
from pygame.locals import *
pygame.init()

# -- Declarations ---------------------------------------------------------
screen_size = gv.screen_size
left = "left"
right = "right"
bottom = "bottom"
top = "top"
center = "center"
relative = "relative"
absolute = "absolute"
"""
This is class file. It contains set of parameters for every object
Parameters like positioning, margins, sounds if interaction etc.
"""


# -- Classes ---------------------------------------------------------------
class relative:     # it's positioning occupied relative area
    def __init__(self):
        x = 0
        y = 0
        width, height = 0, 0
        self.width = width
        self.height = height
        xy = [[x, y], [width, y], [width, height], [x, height]]
        self.xy = xy
        self.x = xy[0][0]
        self.y = xy[0][1]
        self.object_tag = []


class id:           # if few object has the same parameters, we can use id as list of parameters for this object
    def __init__(self, position=absolute, align=left, alignup=top, margin=0, sound=None, margin_left=None,
                 margin_right=None, margin_top=None, margin_bottom=None, border_size=None, border_color=None):
        self.position = position
        self.align = align
        self.alignup = alignup
        self.sound = sound
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.border_color = border_color
        self.border_size = border_size


class body:
    def __init__(self, bgcolor, padding=None, padding_left=None, padding_right=None, padding_bottom=None, padding_top=None):
        width, height = screen_size
        self.width = width
        self.height = height
        x, y = 0, 0
        self.bgcolor = bgcolor
        self.x = x
        self.y = y
        self.xy = [[x, y], [width, y], [width, height], [x, height]]         # xy[0][0] - top left corner x, xy[0][1] - top left corner y, xy[1][0] top right corner x etc.
        self.lrelative = relative()
        self.crelative = relative()
        self.rrelative = relative()
        self.grelative = [0, 0, 0, 0]
        self.object = []
        self.position = None                                                # body always cover all screen so parameters are preassigned
        self.align = left
        self.alignup = top
        self.margin = 0
        self.margin_left = 0
        self.margin_right = 0
        self.margin_top = 0
        self.margin_bottom = 0
        self.padding = padding
        self.padding_left = padding_left
        self.padding_right = padding_right
        self.padding_bottom = padding_bottom
        self.padding_top = padding_top


class div:
    def __init__(self, width: int, height: int, bgcolor=None, border_size=None, border_color=None, x=None, y=None,
                 position=None, id=id(), align=None, alignup=None, margin=None,
                 margin_left=None, margin_right=None, margin_top=None, margin_bottom=None,
                 padding=None, padding_left=None, padding_right=None, padding_bottom=None, padding_top=None):
        self.width = width
        self.height = height
        self.bgcolor = bgcolor
        self.object = []
        self.x = x
        self.y = y
        self.id = id
        self.border_size = border_size
        self.border_color = border_color
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.lrelative = relative()
        self.crelative = relative()
        self.rrelative = relative()
        self.grelative = [0, 0, 0, 0]
        self.rect = None
        self.great_rect = Rect(0, 0, 0, 0)
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.padding = padding
        self.padding_left = padding_left
        self.padding_right = padding_right
        self.padding_bottom = padding_bottom
        self.padding_top = padding_top
        self.active = False                                       # active means ifg you can have interaction with this object, like press the button or slide the slider


class picture:
    def __init__(self, source: str, ratio: float, size: int, x=None, y=None, id=id(), position=None, align=None, alignup=None, margin=None,
                 margin_left=None, margin_right=None, margin_top=None, margin_bottom=None, rotate=None):
        self.div = div
        self.source = source
        self.ratio = ratio
        self.size = size
        self.transformed = None
        self.width = None
        self.height = None
        self.rotate = rotate
        self.id = id
        self.x = x
        self.y = y
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.position = position
        self.align = align
        self.alignup = alignup

        if margin_left is None:
            margin_left = margin
        if margin_right is None:
            margin_right = margin
        if margin_top is None:
            margin_top = margin
        if margin_bottom is None:
            margin_bottom = margin

        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.active = False


class fonts:
    def __init__(self, font_family: str, color: list, font_size: int):
        self.family = font_family
        color0 = color
        color1 = None
        color2 = None
        if type(color) == list:         # if button is selected or pressed font might change the color, but it's optional
            try:
                color0 = color[0][:]
            except TypeError:
                pass
            try:
                color1 = color[1][:]
            except TypeError:
                pass
            try:
                color2 = color[2][:]
            except IndexError:
                pass
        self.color = color0
        self.color1 = color1
        self.color2 = color2

        font_size = round(font_size * screen_size[1] / 100, None)
        self.size = font_size


class label:
    def __init__(self, text: str, font: object, color=None, id=id(), x=None, y=None, position=None, align=None,
                 alignup=None, margin=None, margin_left=None, margin_right=None, margin_top=None, margin_bottom=None):
        self.text = text
        self.font = font
        if color is None:               # label might has different color than given font
            color = font.color
        self.color = color
        self.rect = None
        self.width = None
        self.height = None
        self.text_style = None
        self.x = x
        self.y = y
        self.id = id
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.active = False


class button_style:
    def __init__(self, ratio: float, size: int, colors: list, font: object, x=None, y=None, id=id(), position=None,
                 align=None, alignup=None, margin=None, margin_left=None, margin_right=None, margin_top=None,
                 margin_bottom=None, sound=None):
        self.ratio = ratio
        self.size = size
        self.color = colors
        self.font = font
        self.id = id
        self.width = None
        self.height = None
        self.x = x
        self.y = y
        self.sound = sound
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.position = position
        self.align = align
        self.alignup = alignup

        if margin_left is None:
            margin_left = margin
        if margin_right is None:
            margin_right = margin
        if margin_top is None:
            margin_top = margin
        if margin_bottom is None:
            margin_bottom = margin

        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom


class button:
    def __init__(self, text: str, function: str, style: object, x=None, y=None, id=id(), position=None, align=None,
                 alignup=None, margin=None, margin_left=None, margin_right=None, margin_top=None, margin_bottom=None,
                 sound=None, font=None):
        self.style = style
        self.function = function
        self.color0 = None
        self.color1 = None
        self.color2 = None
        self.ratio = style.ratio
        self.size = style.size
        self.font = font
        self.text = text
        self.id = id
        self.sound = sound
        self.text_coord = None
        self.text_style = None
        self.selected = False
        self.clicked = False
        self.x = x
        self.y = y
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.rect = None                        # rect will be use to collide point function
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.active = True


class slider:
    def __init__(self, function: str, color: tuple, bar_color: tuple, width: int, value_range: tuple, thick=0.5, default=50,
                 x=None, y=None, id=id(), position=None, align=None, alignup=None, margin=None, margin_left=None,
                 margin_right=None, margin_top=None, margin_bottom=None, sound=None):
        class slider_bar:
            def __init__(self, color, value, width=1, height=4):    # as a default it is 1% of screen width and 4% of screen height
                self.color = color
                self.color0 = None
                self.color1 = None
                self.color2 = None
                self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
                self.value = value
                self.width = width
                self.height = height
        self.color = color
        self.bar_color = bar_color
        self.width = width
        self.height = thick
        self.default = default
        self.rect = None
        self.min = value_range[0]
        self.max = value_range[1]
        self.bar = slider_bar(bar_color, default)
        self.x = x
        self.y = y
        self.sound = sound
        self.id = id
        self.rect = None
        self.selected = False
        self.clicked = False
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.active = True
        self.function = function


class popup:
    def __init__(self, ratio: float, size: int, bgcolor: tuple, border_color=None, border_size=None, x=None, y=None,
                 id=id(),  position=None, align=None, alignup=None, margin=None, margin_left=None, margin_right=None,
                 margin_top=None, margin_bottom=None,padding=None, padding_left=None, padding_right=None,
                 padding_bottom=None, padding_top=None, sound=None, x_sign=True):
        self.ratio = ratio
        self.size = size
        self.width = None
        self.height = None
        self.bgcolor = bgcolor
        self.sound = sound
        self.border_color = border_color
        self.border_size = border_size
        self.object = []
        self.x = x
        self.y = y
        self.id = id
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.lrelative = relative()
        self.crelative = relative()
        self.rrelative = relative()
        self.grelative = [0, 0, 0, 0]
        self.great_rect = Rect(0, 0, 0, 0)
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.padding = padding
        self.padding_left = padding_left
        self.padding_right = padding_right
        self.padding_bottom = padding_bottom
        self.padding_top = padding_top
        self.x_sign = x_sign            # x cancel sign, as default True
        self.visible = True             # helps build the loop
        self.active = False             # it's just modified div so it is not active


class tickbox:
    def __init__(self, function: str, size: int, type: "v or x", color: list, border: int, border_color: tuple, default=False, x=None,
                 y=None, id=id(), position=None, align=None, alignup=None, margin=None, margin_left=None,
                 margin_right=None, margin_top=None, margin_bottom=None, sound=None):
        self.size = size
        self.color = color
        self.function = function
        self.default = default
        self.value = None
        self.border_color = border_color
        self.border = border
        self.type = type        # x or v means tick or cross
        self.x = x
        self.y = y
        self.sound = sound
        self.id = id
        self.width = None
        self.height = None
        self.color0 = None
        self.color1 = None
        self.color2 = None
        self.rect = None
        self.selected = False
        self.clicked = False
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.active = True


class switch:
    def __init__(self, function: str, values: list, color: list, bgcolor: tuple, ratio: float, size: int,
                 border: int, border_color: tuple, font, default=0, font_size=None, x=None, y=None, id=id(),
                 position=None, align=None, alignup=None, margin=None, margin_left=None, margin_right=None,
                 margin_top=None, margin_bottom=None, sound=None):

        class switch_bar:
            def __init__(self, bar_color, value):
                self.color = bar_color
                self.color0 = None      # color
                self.color1 = None      # selected color
                self.color2 = None      # clicked color
                self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
                self.value = value
                self.width = None
                self.height = None
        self.size = size
        self.color = color
        self.function = function
        self.default = default
        self.values = values
        self.bgcolor = bgcolor
        self.ratio = ratio
        self.font = font
        self.font_size = font_size
        self.border_color = border_color
        self.border_size = border
        self.bar = switch_bar(color, default)
        self.x = x
        self.y = y
        self.sound = sound
        self.id = id
        self.width = None
        self.height = None
        self.rect = None
        self.selected = False
        self.clicked = False
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.active = True


class cell:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.x_range = None
        self.y_range = None
        self.apple = False
        self.rect = None


class canvas:   # it's just modified div with cell option
    def __init__(self, width: int, height: int, bgcolor=None, border_size=None, border_color=None, x=None, y=None,
                 cells=False, cell_size=0, position=None, id=id(), align=None, alignup=None, margin=None,
                 margin_left=None, margin_right=None, margin_top=None, margin_bottom=None,
                 padding=None, padding_left=None, padding_right=None, padding_bottom=None, padding_top=None):
        self.width = width
        self.height = height
        self.bgcolor = bgcolor
        self.object = []
        self.x = x
        self.y = y
        self.id = id
        self.border_size = border_size
        self.border_color = border_color
        self.xy = [[0, 0], [0, 0], [0, 0], [0, 0]]
        self.lrelative = relative()
        self.crelative = relative()
        self.rrelative = relative()
        self.grelative = [0, 0, 0, 0]
        self.rect = None
        self.draw_cells = cells
        self.cell_size = cell_size
        self.cell = []
        self.cell_range = None
        self.great_rect = Rect(0, 0, 0, 0)
        self.position = position
        self.align = align
        self.alignup = alignup
        self.margin = margin
        self.margin_left = margin_left
        self.margin_right = margin_right
        self.margin_top = margin_top
        self.margin_bottom = margin_bottom
        self.padding = padding
        self.padding_left = padding_left
        self.padding_right = padding_right
        self.padding_bottom = padding_bottom
        self.padding_top = padding_top
        self.active = False


class rotation:     # it helps rotate snake parts
    def __init__(self, right, up, left, down):
        self.up = up
        self.right = right
        self.left = left
        self.down = down


class snoke:
    def __init__(self, head, body, tail, size):
        self.head = head
        self.body = body
        self.tail = tail
        self.size = size
        self.element = []   # list of snake parts form 0 to snake length
        self.turn_point = []
        self.mouth = [None, None] #x, y


class turn_point:
    def __init__(self, cell, odirection, direction):
        self.cell = cell
        self.odirection = odirection
        self.direction = direction


class element:      # snake parts
    def __init__(self, image, x, y, direction):
        self.image = image
        self.x = x
        self.y = y
        self.direction = direction


class apple:
    def __init__(self, apple, size):
        self.apple = apple
        self.size = size
        self.x = None
        self.y = None
        self.cell = None

