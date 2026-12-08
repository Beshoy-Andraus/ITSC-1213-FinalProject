import random
import textwrap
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
sword_upgrade = False
banned_baker = False
tavern_closed = False
#health
max_health = 10
health = 10
#inventory
inventory = {}
#add starter items to inventory
addtoinventory(inventory, "sword", ["You had this sword for a while. It aged a bit, but it gets the job done", 999])
addtoinventory(inventory, "gold", ["Can be used for trading", 5])


#main menu
print("===============================================================")
print("                   THE EMERALD MOUNTAIN                        ")
print("===============================================================")
while True:
    print("Type 1 to start a new game")
    print("Type 2 to learn how to play")
    print("Type 3 to quit")
    choice = int(input(" "))
    if choice == 1:
        print("Legend has it a sword was hidden at the peak of the emerald mountain, many a adventurer have attempted this journey but none have succeded, today you try.")
        break
    elif choice == 2:
        print("there are a few main commands, talk, fight, pet, slap, climb, eat, view, and run.")
        print("type any phrase you wish to make an action, so long as it contains some varryation of these words (for the most part so long as it means the same thing it is fine) and some valid target.")
        print("Have Fun!")
    elif choice == 3:
        print("\nGoodbye")
        exit()
    else:
        print("input not understood, please only enter 1, 2, or 3.")





#keeps the game loop working so long as the game hasnt ended
while current_scene not in ("Game Over", "victory"):
    print_health(health)
    #prints scene intro
    if intro == True:
        if bear and "intro_bear" in things[current_scene]:
            print("\n"+things[current_scene]["intro_bear"])
        else:
            print("\n" + things[current_scene]["intro"])
            intro = False
    #get players next action
    user_in = input("\nWhat would you like to do? ")
    action, target = decode(user_in, things, current_scene)
    if current_scene == "bear_revenge" and target == "bear":
        target = "bear_revenge"
    result = None
    #loop for part 2 of the game
    if current_scene == "village" and target in things["village"]:
        if target == "baker" and banned_baker:
            print("As you approach the baker's stall he looks at you with a look of anger. 'I TOLD YOU TO GET OUT!' you quickly head back to the entrance of the village.")
            continue
        elif target == "tavern" and tavern_closed:
            print("The tavern is empty. You quickly head back to the entrance of the village.")
            continue
        result = things["village"][target]
    elif current_scene == "baker" and action == "buy" and target in things["baker"]:
        result = things["baker"][target]
    #ensures command is valid for current scene
    elif target == current_scene and action in things[current_scene]:
        result = things[current_scene][action]
        #handles bear situations
    elif target == "inventory" and action == "inspect":
        display_inventory(inventory)
    #eating
    elif action == "eat" and target in ("apple", "bread", "pie"):
        if target in inventory and inventory[target][1] > 0:
            use_item(inventory, target, 1)
            health = restore_health(max_health, health, things[target]["eat"]["hp_mod"])
            print(f"You eat the {target}.")
        else:
            print(f"You dont have any {target}")
    if result:
        if bear and "lines_bear" in result:
            print(result["lines_bear"])    
        elif result.get("lines"):
            print(result["lines"])
        #handles old lady interaction if talk
        if result.get("lady_supplies"):
            answer = input(" ").lower().strip()
            if answer in ("yes", "y"):
                print("\nShe gives you 3 pieces of bread and wishes you good luck for your journey as you head into the forest at the base of the mountain.")
                addtoinventory(inventory, "bread", ["A nice fluffy loaf of bread", 3])
            else:
                print("\nShe sees you on your way with a wave as you head into the forest at the base of the mountain.")
        #handles blacksmith interaction
        if result.get("blacksmith_upgrade"):
            if sword_upgrade:
                print("'I’m afraid there isn't much more I can do for that sword of yours.' You head back to the village entrance as you ponder what to do next.")
            else:
                answer = input("'That's a mighty fine sword you've got there; for a few gold I could reforge and sharpen it if you'd like.' (Spend 3 gold for a better sword, y/n)")
                if answer.lower().strip() in ("yes", "y"):
                    if inventory["gold"][1]>=3:
                        use_item(inventory, "gold", 3)
                        sword_upgrade = True
                        print("You hand over your father's sword and 3 gold coins, and after an hour the blacksmith returns with the sword; it looks as if it were brand new. 'Pleasure doing business with you. Come again soon.' You head back to the village entrance as you ponder what to do next.")
                    else:
                        print("You do not have enough gold. You shake your head no and head back to the village entrance.")
                else:
                    print("'Ah, well, that's a shame; let me know if there's anything else you'd like to do.' You head back to the village entrance as you ponder what to do next.")
        #baker interactions
        if result.get("baker_talk"):
            if inventory["gold"][1] > 0:
                print("'Well, that's a mighty big money pouch you've got. Does anything here interest you.'")
            else:
                print("'It looks like you're low on funds right now; I’d go get some more coin first, then come back here and buy my wares.' You head back to the village entrance as you ponder what to do next.")
                current_scene = "village"
                intro = True
                continue
        if "buy_item" in result:
            item_name, qty, cost = result["buy_item"]
            if inventory["gold"][1] >= cost:
                use_item(inventory, "gold", cost)
                if item_name in inventory:
                    inventory[item_name][1]+=qty
                else:
                    addtoinventory(inventory, item_name, ["Food", qty])
            else:
                print("It looks like you are lacking the coin right now, come back later when you have the proper coid. You head back the entrance as you ponder what to do next.")
        if result.get("baker_banned"):
            banned_baker = True
        if result.get("tavern_closed"):
            tavern_closed = True
        if "gold_mod" in result:
            inventory["gold"][1] += result["gold_mod"]
        #tavern interactions
        if result.get("tavern_gamble"):
            answer = input(" ").lower().strip()
            while answer in ("yes", "y"):
                if inventory["gold"][1] <= 0:
                    break
                print("'Ah, perfect. The game is a simple coin flip; if you guess correctly, you double your money.'")
                try:
                    bet = int(input("'How much would you like to bet?' "))
                except ValueError:
                    print("Please enter a valid number.")
                    continue
                if bet <= 0 or bet > inventory["gold"][1]:
                    print("You do not have that much money.")
                    continue
                guess = input("what would you like to bet on? (heads or tails)").lower().strip()
                flip = random.choice(["heads", "tails"])
                if guess == flip:
                    inventory["gold"][1]+=bet
                    answer = input("After looking at the results of the coin flip, with a look of annoyance, the man hands you double your money back. 'Ah, I suppose I can't win every time; care to try again?' (y/n) ").lower().strip()
                else:
                    use_item(inventory, "gold", bet)
                    print("After looking at the results of the coin flip, with a look of happiness, the man takes your money and pockets it.")
                    break
            else:
                print("'I suppose now everyone likes to gamble, carry on then.' You head back to the village entrance as you ponder what to do next.")
        #take any damage or  healing
        if result.get("hp_mod"):
            if result.get("hp_mod")>0:
                health = restore_health(max_health, health, result.get("hp_mod"))
            else:
                health = take_damage(health, result.get("hp_mod"))
                if health <=0:
                    current_scene = "Game Over"
                    continue
        #updates karma
        karma += result.get("karma_mod", 0)
        #cliff roll
        if result.get("climb_chance"):
            if random.choice([True, False]):
                print("You climb the mountain, and manage to reach the top. You see the emerald sword right in front of you in a stone.")
                current_scene = "sword"
                intro = True
            else:
                print("You attempt to climb the mountain, but fall halfway. You get badly injured in the fall, losing 5 hp.")
                health = take_damage(health, -5)
                if health <= 0:
                    current_scene = "Game Over"
                    continue
                else:
                    print("You take the long way around and enter the forest once more.")
                    current_scene = "child"
                    intro = True
        #golem interactions
        if result.get("golem_fight"):
            if sword_upgrade:
                print("After countless strikes you find an exposed, emerald colored crystal on the back of the golem. You strike it, and then a giant flash of light shoots from its back. The golem evaporates into ashes under the beaming sun. Past it, you see the golden glow of the sword. take 4 damage")
                health = take_damage(health, -4)
                if health <= 0:
                    current_scene = "Game Over"
                    continue
                current_scene = "sword"
                intro = True
            else:
                print("Your blade doesnt seem to be sharp enough to hurt the stone golem, it attacks you dealing 4 damage.")
                health = take_damage(health, -4)
                if health <= 0:
                    current_scene = "Game Over"
                    continue
        if result.get("golem_run"):
            if random.choice([True, False]):
                print("You manage to evade the golem, and charge towards the sword.")
                current_scene = "sword"
                intro = True
            else:
                print("The golem catches you, knocking you back to where you came from & retaking its guarding position (-3 health).")
                health = take_damage(health, -3)
                if health <= 0:
                    current_scene = "Game Over"
                    continue
        #final sword check
        if result.get("sword_ending"):
            if karma >= 0:
                print("You grasp the sword.. After 2 firm pulls, you manage to pull it out of the ground! The blade shines beautifully in your hands. You’ve completed your adventure!")
                current_scene = "victory"
            else:
                print("You grasp the sword, and give it two hard pulls. It won’t budge. You try again and again but the sword seems stubborn. You become desperate, place two feet on either side, lean back, and pull as hard as you can. You pull until your arms go numb. You then grow tired, and fall flat on your back. As you lay, your overcome with massive guilt from every shameful action you’ve taken up to this point. Maybe the blade doesn’t choose you. Maybe you never deserved it. Sorrowfully, you walk back the way you came, though with a slight hope that one day, the time could come for you to weld it.")
                current_scene = "Game Over"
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
        elif bear and "next_scene_bear" in result:
            current_scene = result["next_scene_bear"]
            intro = True
        elif result.get("next_scene") == "bush":
            if bear:
                current_scene = "bear"
            else:
                current_scene = "rabbit"
            intro = True
        elif result.get("next_scene") != None:
            current_scene = result["next_scene"]
            intro = True
if current_scene == "victory":
    print("\n==================================Victory==================================")
else:
    print("\n================================+Game Over=================================")


input("\nPress Enter to exit...")