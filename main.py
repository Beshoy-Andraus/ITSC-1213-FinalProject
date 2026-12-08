from health import *
from inventory import *
from decoder import *
from text_and_scene_system import *

#the deciding factor for if youcan draw the sword or not
karma = 0
#current scene just tracks and decides which scene should be played next
current_scene = "lady"
#scene flags for deciding path for the story
bear = False
combat = True
intro = True

#keeps the game loop working so long as the game hasnt ended
while current_scene != "Game Over":
    #prints scene intro
    if intro == True:
        print(things[current_scene]["intro"])
        intro = False