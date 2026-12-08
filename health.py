max_health = 15
health = 15

def change_max_health(max_health, num):
    max_health = num
    return max_health
test = change_max_health(max_health, 20)
print("The max health has been changed to: ", test)
def restore_health(max_health, health, num):
    health += num
    if health > max_health:
        health = max_health
    return health
test2 = restore_health(test, 15, 4)
print("The health was 15, and 4 points were added so its now:", test2)
def take_damage(health, num):
    health -= num
    if health <= 0:
        health = 0
    return health
test3 = take_damage(test2, 10)
print("The health was 19, and 10 points were removed, so the health is now: ", test3)
def print_health(health):
    healthamount = 0
    for i in range(health):
        healthamount += 1
    return "I" * healthamount
test4 = print_health(test3)
print("The final health is: ", test4)