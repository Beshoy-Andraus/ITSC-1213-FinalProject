def change_max_health(max_health, num):
    max_health = num
    return max_health
def restore_health(max_health, health, num):
    old_health = health
    health += num
    if health > max_health:
        health = max_health
        print("The health was", old_health, "and", num, "points were added so its now:", old_health)
    return health
def take_damage(health, num):
    health += num
    if health <= 0:
        health = 0
    return health
def print_health(health):
    print("Health: ", ("I"*health))