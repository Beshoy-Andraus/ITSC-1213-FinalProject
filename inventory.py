
#FUNCTION THAT ADDS A NEW ITEM TO PREEXISTING LIST
def addtoinventory(dictionary: dict, key, value):
    dictionary[key] = value

tools = {}

addtoinventory(tools, "pickaxe", ["A simple tool, could be used for woodcutting, but maybe combat", 5, 10])
addtoinventory(tools, "sword", ["You had this sword for a while. It aged a bit, but it gets the job done", 15, 30])
#ARMOR HAS A DURABILITY OF 10; ALL HITS TAKEN WHILE ARMOR DOESNT EQUAL 0 WILL BE NEGATED. WHEN ARMOR HITS 0 IT WILL BREAK AND HEALTH REDUCTION WILL BEGIN
addtoinventory(tools, "armor", ["Protects you from damage taken by any enemies or threats you may face during your travels.", 10, 0])
addtoinventory(tools, "health potion", ["Adds to your health when its low. One time use.", 1, 5])
addtoinventory(tools, "food", ["Adds to your health when its low. One time use.", 1, 2])
addtoinventory(tools, "gold", ["Can be used for trading", 1, 0])

# CREATES CONDITIONALS THAT MUST BE MET FOR ITEM INFORMATION FUNCTION TO WORK WHEN INPUTTING AN ITEM NAME
# IF THE ITEM NAME CANNOT BE FOUND IN THE DICTIONARY, THIS WILL RETURN "item not found"
def itemnamer(dictionary: dict, key):
    if key not in dictionary:
        return "item not found"
    return key
# PRINTS OUT ITEM NOT FOUND IF FUNCTION FAILS        
item = itemnamer(tools, input("Enter the name of your item: "))
if item == "item not found":
    print(item)

# CREATES CONDITIONALS THAT MUST BE MET FOR ITEM INFORMATION FUNCTION TO WORK WHEN INPUTTING WHAT INFORMATION USER WANTS ABOUT ITEM
# IF THE INDEX THE USER INPUTS IS NOT IN THE KEY THE USER SELECTED, FUNCTION WILL RETURN IT NOT BEING A VALID DESCRIPTOR
def descriptor(dictionary: dict, targetvalue):
    if targetvalue == "0":
        targetvalue = 0
    elif targetvalue == "1":
        targetvalue = 1
    elif targetvalue == "2":
        targetvalue = 2
    else:
        return "That's not a valid descriptor"
    return targetvalue
#THIS FUNCTION WILL ONLY RUN IF ITEM FUNCTION DIDNT FAIL
if item != "item not found":
    descriptor = descriptor(tools, input("What information would you like to know about this item? (0 for item description, 1  for item durability: , 2 for item damage/health restoration/potion effect: "))
    # THIS WILL PRINT WHAT DESCRIPTOR FUNCTION RETURNED IF IT FAILED
    if descriptor == "That's not a valid descriptor":
        print(descriptor)

# THIS RETURNS THE INFORMATION THE USER ASKED FOR BASED ON INFORMATION INPUTTED FROM PREVIOUS FUNCTIONS       
def iteminformation(dictionary: dict, key, targetvalue):
    return dictionary[key][targetvalue]

# THE ITEMINFORMATION FUNCTION WILL ONLY RUN IF INFO FROM PREVIOUS FUNCTIONS IS VALID
if item != "item not found" and descriptor != "That's not a valid descriptor":
    print(iteminformation(tools, item, descriptor))
