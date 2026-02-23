class Hero:
    """A brave RPG hero character"""
    def __init__(self, name, health, attack):
        self.name = name
        self.health = health
        self.attack = attack
        self.is_alive = True

    def __str__(self):
        return (f"Name: {self.name}, "
                f"Attack: {self.attack}, "
                f"Health: {self.health}, "
                f"Alive: {self.is_alive}")


hero_leia = Hero("Leia", 100, 150)
hero_lando = Hero("Lando", 95, 175)
hero_aria = Hero("Aria", 200, 200)

'''
print(hero_leia.name)
print(hero_lando.name)
print(hero_aria.name)

print(hero_leia.health)
print(hero_leia.attack)
print(hero_leia.is_alive)
'''

num = 5

print(hero_leia)
print(hero_lando)
print(hero_aria)
print()

class Monster:
    def __init__(self, race, name, health, attack, weakness):
        self.race = race
        self.name = name
        self.health = health
        self.attack = attack
        self.weakness = weakness
        self.is_alive = True
    def __str__(self):
        return (f"Monster Class: {self.race}\n  "
                f"Monster Name: {self.name}\n    "
                f"{self.name} Health: {self.health}\n    "
                f"{self.name} Attack: {self.attack}\n"
                f"{self.name} Weakness: {self.weakness}\n")

monster_mushroom = Monster("Mushroom", "Shroom", 100, 50, "Fire")
monster_bird = Monster("Bird", "Eagle", 150, 35, "Rock")
monster_tree = Monster("Plant", "Tree", 300, 70, "Fire")


print(monster_mushroom)
print(monster_bird)
print(monster_tree)

print()

class Weapons:
    def __init__(self, type, name, attack, element):
        self.type = type
        self.name = name
        self.attack = attack
        self.element = element
    def __str__(self):
        return (f"Weapon Type: {self.type}\n  "
                f"Name: {self.name}\n  "
                f"Attack: {self.attack}\n  "
                f"Element: {self.element}\n")


weapon_basic_sword = Weapons("Sword", "Basic sword", 100, "Normal")
weapon_basic_staff = Weapons("Staff", "Basic staff", 75, "Fire")
weapon_stone_spear = Weapons("Spear", "Stone Spear", 120, "Stone")

print(weapon_basic_sword)
print(weapon_basic_staff)
print(weapon_stone_spear)