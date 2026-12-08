#words the game ignores
filler = {"i", "me", "my", "the", "a", "an", "this", "that", "some", "to", "at", "with", "on", "in", "into", "from", "for", "of", "around", "away", "up", "am", "want", "try", "going", "just", "please"}
#any and all variations of the action words
actions = {"pick":"grab", "draw":"grab", "grab":"grab", "pull":"grab", "leave": "leave", "purchase":"buy", "buy":"buy", "climb": "climb", "scale":"climb","run":"run","sprint":"run","dash":"run","speak":"talk","chat":"talk", "talk":"talk","chomp":"eat","eat":"eat","devour":"eat","fight":"fight","battle":"fight","swing":"fight","slash":"fight","strike":"fight","stab":"fight","hit":"fight","attack":"fight","inspect":"inspect", "visit":"inspect", "see":"inspect","consume":"inspect","examine":"inspect","view":"inspect", "go":"inspect", "look":"inspect","examine":"inspect", "pet":"pet", "slap":"slap"}
#a simple way of turning any plural words into their singular forms
alies = {
    "goblins" : "goblin",
    "apples": "apple",
    "pies": "pie",
    "man": "tavern"
}

def decode(line: str, things, default_target):
    current_action = None
    target = None
    for word in line.lower().split():
        if word in filler:
            pass
        elif word in actions and current_action is None:
            current_action = actions[word]
        else:
            singular = alies.get(word, word)
            if singular in things and target is None:
                target = singular
    #backup in case the user types just run or some variation of it
    if target == None and (current_action == "run" or current_action == "leave" or current_action == "talk"):
        target = default_target
    #handling any edge cases in the code
    if (target is None or current_action is None) or (target not in things or current_action not in things[target]): 
        if target and current_action:
            print("You cannot", current_action, "the", target)
        elif current_action:
            print("You cannot", current_action, "nothing")
        elif target:
            print("There is no valid action to do to", target)
        else:
            print("I do not understand this command")
    return current_action, target