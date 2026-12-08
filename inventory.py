
#FUNCTION THAT ADDS A NEW ITEM TO PREEXISTING LIST
def addtoinventory(dictionary: dict, key, value):
    dictionary[key] = value

def deletefrominventory(dictionary: dict, key):
    dictionary.pop(key, None)
    return dictionary
#display items
def display_inventory(dictionary: dict):
    for i in dictionary:
        print(i, "|", dictionary[i][0], "|", "uses:", dictionary[i][1])
#uses an item
def use_item(dictionary: dict, item: str, count: int):
    dictionary[item][1] -= count
    if dictionary[item][1] <= 0:
        deletefrominventory(dictionary, item)