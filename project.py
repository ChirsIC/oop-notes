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