# -- Credits ---------------------------------------------------------------
"""

Author:         Konrad Stempczynski
Student_id:     100548190
Module:         Technology project
Academic_year:  2020/2021

"""
# -- Import ----------------------------------------------------------------
import pygame, sys, menu, gv, cl, game_, fun
pygame.init()


# -- Declarations ----------------------------------------------------------
center = "center"                       # I won't have to use quotation marks later
right = "right"
left = "left"
absolute = "absolute"
relative = "relative"
top = "top"
bottom = "bottom"
play = "play"
settings = "settings"
exit = "exit"


# -- Screen ----------------------------------------------------------------
pygame.display.set_caption("Snoke")
screen = gv.screen

# -- Variables -------------------------------------------------------------
# -- sounds --
pygame.mixer.music.load(gv.theme_music)
pygame.mixer.music.play(-1, 0.0)
pygame.mixer.music.set_volume(gv.music_volume / 100)
click = gv.click

# -- main menu --
main_menu_body = cl.body(gv.bgcolor)
mmenu_font = cl.fonts("timesnewroman", gv.black, 4)


# -- Screens ---------------------------------------------------------------
# -- exit --
def exit_game():
    exit_popup = menu.create(main_menu_body, cl.popup(2 / 1, 40, gv.dark_grey, gv.black, 4, align=center, alignup=center, sound=click))

    exit_buttons = cl.button_style(100 / 35, 14, [gv.grey, gv.light_grey, gv.dark_grey], mmenu_font, margin_bottom=7, alignup=bottom, align=center, sound=click)    # crating a button style for this popup
    exit_popup_font = cl.fonts("timesnewroman", gv.black, 5)

    menu.create(exit_popup, cl.button("No", "cancel", exit_buttons, margin_right=20))
    menu.create(exit_popup, cl.button("Yes", "yes", exit_buttons, margin_left=20))
    menu.create(exit_popup, cl.label("Are you sure you want to exit?", exit_popup_font, align=center, margin_top=5))

    while exit_popup.visible:
        button = fun.mk()
        choice = menu.click(exit_popup)

        if choice == "cancel" or button == "esc":
            exit_popup.visible = False              # break the loop
            menu.uncreate(exit_popup, main_menu_body)   # cancel this popup

        if choice == "yes" or button == "enter":
            pygame.quit()
            print("\nThank you for game :)")
            sys.exit()

        menu.insert(exit_popup)         # update screen
        fun.u()


# -- settings --
settings_body = cl.body(gv.bgcolor)

div1 = menu.create(settings_body, cl.div(45, 60, align=center, bgcolor=gv.bgcolor, position=relative, margin_top=30))   # left column # bgcolor is necessary because something wil be moving
div2 = menu.create(settings_body, cl.div(45, 60, align=center, bgcolor=gv.bgcolor, position=relative, margin_top=30))   # right column

settings_font = cl.fonts("timesnewroman", [gv.black, gv.dark_grey, gv.light_grey], 5)
settings_font2 = cl.fonts("timesnewroman", [gv.black, gv.grey, gv.dark_grey], 3)

settings_button = cl.button_style(2 / 1, 10, [gv.grey, gv.light_grey, gv.dark_grey], mmenu_font, position=relative, margin_left=3, margin_top=4, sound=click)
settings_id = cl.id(position=relative, margin=5, sound=click)

menu.create(div1, cl.label("Music", settings_font, id=settings_id))
music_slider = menu.create(div1, cl.slider("music", gv.black, (gv.grey, gv.light_grey, gv.dark_grey), 18, (0, 1), default=gv.music_volume, id=settings_id))

menu.create(div1, cl.label("Difficulty", settings_font, id=settings_id))
difficulty_level = menu.create(div1, cl.switch("difficulty", ["Easy", "Medium", "Hard"], [gv.dark_grey, gv.light_grey, gv.dark_grey], gv.grey, 1 / 10, 4, 2, gv.black, settings_font, id=settings_id, default=gv.difficulty, margin_right=0, margin_left=0))

menu.create(div1, cl.label("Relative controls", settings_font, id=settings_id))
relative_tickbox = menu.create(div1, cl.tickbox("relative_control", 2, 'v', [gv.grey, gv.light_grey, gv.dark_grey], 3, gv.black, id=settings_id, default=gv.control_relative))

menu.create(div1, cl.label("Full screen", settings_font, id=settings_id))
full_screen_tickbox = menu.create(div1, cl.tickbox("screen", 2, 'v', [gv.grey, gv.light_grey, gv.dark_grey], 3, gv.black, id=settings_id, margin_left=19.7, default=gv.full_screen))
menu.create(div1, cl.label("(Restart required)", settings_font2,  alignup=bottom, margin_bottom=40, margin_left=7))

menu.create(div2, cl.label("Sound", settings_font, id=settings_id))
sound_slider = menu.create(div2, cl.slider("sound", gv.black, (gv.grey, gv.light_grey, gv.dark_grey), 18, (0, 1), default=gv.sounds_volume, id=settings_id))

menu.create(div2, cl.label("Draw cells", settings_font, id=settings_id))
cells_tickbox = menu.create(div2, cl.tickbox("cells", 2, 'v', [gv.grey, gv.light_grey, gv.dark_grey], 3, gv.black, id=settings_id, default=gv.cells, margin_left=10, margin_right=27))

menu.create(div2, cl.label("Show score", settings_font, id=settings_id))
score_tickbox = menu.create(div2, cl.tickbox("score", 2, 'v', [gv.grey, gv.light_grey, gv.dark_grey], 3, gv.black, id=settings_id, default=gv.score, margin_left=7, margin_right=27))


menu.create(div2, cl.button("Reset", "reset", settings_button))
menu.create(div2, cl.button("Cancel", "cancel", settings_button))
menu.create(div2, cl.button("Save", "save", settings_button))


def settings():
    while True:
        screen.fill(gv.bgcolor)
        menu.insert(settings_body)
        button = fun.mk()
        choice = menu.click(settings_body)

        pygame.mixer.music.set_volume(music_slider.bar.value / 100)     # sliders hold value from 0 to 100, so '/ 100' is necessary
        click.set_volume(sound_slider.bar.value / 100 / 2)              # this sound is just very loud thats thy it's divided by 2

        if button == "quit":
            exit_game()

        if choice == "save" or button == "enter":    # overwriting text file with updated data
            setting = str(music_slider.bar.value) + ", " + str(sound_slider.bar.value) + ", " + \
                      str(difficulty_level.bar.value) + ", " + str(full_screen_tickbox.value) + ", " +\
                      str(relative_tickbox.value) + ", " + str(cells_tickbox.value) + ", " + str(score_tickbox.value) + ", "

            file = open("save_settings", "w")
            file.write(setting)
            file.close()

            gv.settings_update()    # updating variables
            return

        if choice == "cancel" or button == "esc":
            setting = []
            default_settings = open("save_settings", "r") # reading saved settings
            i = 0
            j = 0
            f = default_settings.read()
            file = True
            while file:
                if f[i] == ",":
                    if f[j: i] == "True":
                        setting += [True]
                    elif f[j: i] == "False":
                        setting += [False]
                    else:
                        setting += [f[j: i]]
                    j = i + 2
                i += 1
                if i == len(f):
                    file = False
            # updating previous settings to variables
            music_slider.bar.xy[0][0] = music_slider.xy[0][0] + float(setting[0]) * music_slider.width / 100 - music_slider.bar.width / 2
            sound_slider.bar.xy[0][0] = sound_slider.xy[0][0] + float(setting[1]) * sound_slider.width / 100 - sound_slider.bar.width / 2
            difficulty_level.default = int(setting[2])
            difficulty_level.bar.value = int(setting[2])
            full_screen_tickbox.value = setting[3]
            relative_tickbox.value = setting[4]
            cells_tickbox.value = setting[5]
            score_tickbox.value = setting[6]

            screen.fill(settings_body.bgcolor)
            menu.insert(settings_body)

            pygame.mixer.music.set_volume(music_slider.bar.value / 100)
            click.set_volume(sound_slider.bar.value / 100)

            return

        if choice == "reset":
            setting = []
            default_settings = open("default_settings", "r")    # reading default settings
            i = 0
            j = 0
            f = default_settings.read()
            file = True
            while file:
                if f[i] == ",":
                    if f[j: i] == "False":
                        setting += [False]
                    elif f[j: i] == "True":
                        setting += [True]
                    else:
                        setting += [f[j: i]]
                    j = i + 2
                i += 1
                if f[i] == "\n":
                    file = False
            default_settings.close()
            # updating variables
            music_slider.bar.xy[0][0] = music_slider.xy[0][0] + float(setting[0]) * music_slider.width / 100 - music_slider.bar.width / 2
            sound_slider.bar.xy[0][0] = sound_slider.xy[0][0] + float(setting[1]) * sound_slider.width / 100 - sound_slider.bar.width / 2

            difficulty_level.bar.value = int(setting[2])

            full_screen_tickbox.value = setting[3]
            relative_tickbox.value = setting[4]
            cells_tickbox.value = setting[5]
            score_tickbox.value = setting[6]

            screen.fill(settings_body.bgcolor)
            menu.insert(settings_body)

            pygame.mixer.music.set_volume(music_slider.bar.value / 100)
            click.set_volume(sound_slider.bar.value / 100)
            gv.music_volume = music_slider.bar.value
            gv.sounds_volume = sound_slider.bar.value
        fun.u()


# -- main menu --
mmenu_buttons = cl.button_style(100 / 35, 18, [gv.grey, gv.light_grey, gv.dark_grey], mmenu_font, margin_top=4, alignup=center, sound=click)
mmenu_id = cl.id(position=relative, align=center)

baner = menu.create(main_menu_body, cl.div(100, 40, id=mmenu_id))
buttons_div = menu.create(main_menu_body, cl.div(30, 60, id=mmenu_id))

menu.create(baner, cl.picture("logo.png", 350 / 250, 30, id=mmenu_id, margin=9))
menu.create(buttons_div, cl.button("Play", "play", mmenu_buttons, id=mmenu_id))
menu.create(buttons_div, cl.button("Settings", "settings", mmenu_buttons, id=mmenu_id))
menu.create(buttons_div, cl.button("Exit", "exit", mmenu_buttons, id=mmenu_id))


def main_menu():
    while True:
        button = fun.mk()
        screen.fill(gv.bgcolor)
        menu.insert(main_menu_body)
        choice = menu.click(main_menu_body)

        if choice == "play" or button == "enter":
            game_.game()

            pygame.mixer.music.load('background.mp3')
            pygame.mixer.music.play(-1, 0.0)

        if choice == "settings":
            settings()

        if choice == "exit" or button == "esc" or button == "quit":
            exit_game()

        fun.u()


main_menu() # I know I could use 'if __name__ == main', but there is no another way to start this program, so it is useless
