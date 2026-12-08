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
#health
max_health = 10
health = 10
#inventory
inventory = {}
#add starter items to inventory
addtoinventory(inventory, "sword", ["You had this sword for a while. It aged a bit, but it gets the job done", 999])
addtoinventory(inventory, "gold", ["Can be used for trading", 5])
#keeps the game loop working so long as the game hasnt ended
while current_scene != "Game Over":
    print_health(health)
    #prints scene intro
    if intro == True:
        print("\n" + things[current_scene]["intro"])
        intro = False
    #get players next action
    user_in = input("\nWhat would you like to do? ")
    action, target = decode(user_in, things, current_scene)
    #ensures command is valid for current scene
    if target == current_scene and action in things[current_scene]:
        result = things[current_scene][action]
        #handles bear situations
        if bear and "lines_bear" in result:
            print(result["lines_bear"])    
        else:
            print(result["lines"])
        #handles old lady interaction if talk
        if result.get("lady_supplies"):
            answer = input(" ").lower().strip()
            if answer in ("yes", "y"):
                print("\nShe gives you 3 pieces of bread and wishes you good luck for your journey as you head into the forest at the base of the mountain.")
                addtoinventory(inventory, "bread", ["A nice fluffy loaf of bread", 3])
            else:
                print("\nShe sees you on your way with a wave as you head into the forest at the base of the mountain.")
        #take any damage or  healing
        if result.get("hp_mod"):
            if result.get("hp_mod")>0:
                health = restore_health(max_health, health, result.get("hp_mod"))
            else:
                health = take_damage(health, result.get("hp_mod"))
                if health <=0:
                    current_scene = "Game Over"
        #updates karma
        karma += result.get("karma_mod", 0)
        #updates bear flag if needed
        if "bear" in result:
            bear = result["bear"]
        #if combat
        if result.get("combat"):
            things[current_scene]["enemies"] -= 1
            remaining = things[current_scene]["enemies"]

            #if bear scenes werent triggered
            if current_scene == "goblin" and not bear:
                print("\nAs you back away from the remaining 2 goblins, one of them gets cleanly cut in half by an axe; it is the lumberjack; he has come to save you. You nod in thanks as you quickly get to the safety of the town.")
                current_scene = result["next_scene"]
                intro = True
            #if enemies still alive, no way out
            elif remaining > 0:
                print(f"\nThere are till {remaining} {current_scene}(s) left.")
            else:
                print("\nYou have defeated all enemies and press onward.")
                current_scene = result["next_scene"]
                intro = True
        #changes scene if not
        elif result["next_scene"] == "bush":
            if bear:
                current_scene = "bear"
            else:
                current_scene = "rabbit"
            intro = True
        elif result["next_scene"] != None:
            current_scene = result["next_scene"]
            intro = True
    elif target == "inventory" and action == "inspect":
        display_inventory(inventory)