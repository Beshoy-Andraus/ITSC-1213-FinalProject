
#FUNCTION THAT ADDS A NEW ITEM TO PREEXISTING LIST
def addtoinventory(dictionary: dict, key, value):
    dictionary[key] = value

def deletefrominventory(dictionary: dict, key):
    dictionary.pop(key, None)
    return dictionary
tools = {}
# KEEP DURABILITY
addtoinventory(tools, "sword", ["You had this sword for a while. It aged a bit, but it gets the job done", 999])
addtoinventory(tools, "gold", ["Can be used for trading", 5])
#display items
def display_inventory(dictionary: dict):
    for i in dictionary:
        print(i, "|", dictionary[i][0], "|", "uses:", dictionary[i][1])
#uses an item
def use_item(dictionary: dict, item: str, count: int):
    dictionary[item][1] -= count
display_inventory(tools)
use_item(tools, "gold", 3)
display_inventory(tools)