import random
import time

class Character:
    def __init__(self, name, max_hp, attack, defense):
        self.name = name
        self.max_hp = max_hp
        self.hp = max_hp
        self.attack = attack
        self.defense = defense
        self.special_used = False

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, amount):
        reduced = max(1, amount - self.defense)
        self.hp -= reduced
        return reduced

    def heal(self):
        heal_amount = random.randint(10, 25)
        self.hp = min(self.max_hp, self.hp + heal_amount)
        return heal_amount

    def special_attack(self):
        if self.special_used:
            return 0
        self.special_used = True
        return self.attack * 2 + random.randint(5, 15)

def delay_print(s):
    print(s)
    time.sleep(1)

def player_turn(player, enemy):
    print(f"\nYour HP: {player.hp}/{player.max_hp} | Enemy HP: {enemy.hp}/{enemy.max_hp}")
    print("Choose your action:")
    print("1. Attack")
    print("2. Heal")
    print("3. Special Attack (one-time use)")

    choice = input(">> ")

    if choice == "1":
        dmg = player.attack + random.randint(-3, 5)
        dmg_dealt = enemy.take_damage(dmg)
        delay_print(f"You attacked for {dmg_dealt} damage!")
    elif choice == "2":
        heal = player.heal()
        delay_print(f"You healed for {heal} HP!")
    elif choice == "3":
        if player.special_used:
            delay_print("You've already used your special attack!")
        else:
            dmg = player.special_attack()
            dmg_dealt = enemy.take_damage(dmg)
            delay_print(f"You used SPECIAL ATTACK for {dmg_dealt} damage!")
    else:
        delay_print("Invalid choice. You lose your turn!")

def enemy_turn(enemy, player):
    action = random.choice(["attack", "attack", "heal"])
    if action == "attack":
        dmg = enemy.attack + random.randint(-2, 4)
        dmg_dealt = player.take_damage(dmg)
        delay_print(f"The {enemy.name} attacks you for {dmg_dealt} damage!")
    else:
        heal = enemy.heal()
        delay_print(f"The {enemy.name} heals for {heal} HP!")

def main():
    delay_print("🧙 Welcome to the Text RPG Battle!")
    name = input("Enter your character's name: ")
    player = Character(name, max_hp=100, attack=20, defense=5)
    enemy = Character("Goblin Lord", max_hp=80, attack=15, defense=3)

    while player.is_alive() and enemy.is_alive():
        player_turn(player, enemy)
        if enemy.is_alive():
            enemy_turn(enemy, player)

    if player.is_alive():
        delay_print("\n🎉 You defeated the enemy! Victory is yours!")
    else:
        delay_print("\n💀 You have been defeated...")

if __name__ == "__main__":
    main()
