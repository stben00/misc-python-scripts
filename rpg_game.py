import json
import random
import os

SAVE_FILE = "save.json"

# ---------- UTILS ----------
def clear():
    print("\n" * 3)

def save_game(player):
    with open(SAVE_FILE, "w") as f:
        json.dump(player, f, indent=4)
    print("💾 Game saved!")

def load_game():
    if not os.path.exists(SAVE_FILE):
        return None
    with open(SAVE_FILE, "r") as f:
        return json.load(f)

# ---------- PLAYER ----------
def create_player():
    name = input("Enter your hero name: ")
    return {
        "name": name,
        "level": 1,
        "xp": 0,
        "xp_to_next": 100,
        "health": 100,
        "max_health": 100,
        "attack": 15,
        "gold": 50,
        "inventory": ["Healing Potion"],
        "skills": {"Power Strike": 1, "Shield": 1, "Heal": 1},
        "location": "Town"
    }

def show_status(player):
    print("📊 PLAYER STATUS")
    print(f"Name: {player['name']} | Level: {player['level']} | XP: {player['xp']}/{player['xp_to_next']}")
    print(f"Health: {player['health']}/{player['max_health']} | Attack: {player['attack']} | Gold: {player['gold']}")
    print(f"Inventory: {player['inventory']}")
    print(f"Skills: {player['skills']}")
    print(f"Location: {player['location']}")
    print("-" * 40)

# ---------- LEVEL SYSTEM ----------
def check_level_up(player):
    while player["xp"] >= player["xp_to_next"]:
        player["level"] += 1
        player["xp"] -= player["xp_to_next"]
        player["xp_to_next"] += 50
        player["max_health"] += 20
        player["attack"] += 5
        player["health"] = player["max_health"]
        print(f"🆙 LEVEL UP! You are now level {player['level']}!")

# ---------- ITEMS ----------
def use_potion(player):
    if "Healing Potion" in player["inventory"]:
        heal = random.randint(25, 40)
        player["health"] = min(player["max_health"], player["health"] + heal)
        player["inventory"].remove("Healing Potion")
        print(f"🧪 You healed for {heal} HP")
    else:
        print("❌ No potions left!")

# ---------- SKILLS ----------
def use_skill(player, enemy):
    print("\nAvailable Skills:")
    for i, skill in enumerate(player["skills"], 1):
        print(f"{i}. {skill} (Level {player['skills'][skill]})")
    choice = input("Choose skill: ")
    skills_list = list(player["skills"].keys())
    if choice.isdigit() and 1 <= int(choice) <= len(skills_list):
        skill = skills_list[int(choice)-1]
        level = player["skills"][skill]
        if skill == "Power Strike":
            dmg = random.randint(player["attack"] + 5*level, player["attack"] + 10*level)
            enemy["health"] -= dmg
            print(f"🗡️ You used Power Strike for {dmg} damage!")
        elif skill == "Shield":
            reduce = random.randint(5*level, 10*level)
            print(f"🛡️ Shield activated! Next enemy attack reduced by {reduce} HP")
            return reduce
        elif skill == "Heal":
            heal = random.randint(15*level, 25*level)
            player["health"] = min(player["max_health"], player["health"] + heal)
            print(f"🧪 You healed for {heal} HP")
    else:
        print("Invalid skill choice")
    return 0

# ---------- COMBAT ----------
def fight(player, boss=False):
    if boss:
        enemy = {
            "name": random.choice(["🐉 Dragon", "🗡 Dark Knight", "💀 Necromancer"]),
            "health": random.randint(150, 200),
            "attack": random.randint(15, 25),
            "xp": 150,
            "gold": 100
        }
    else:
        enemy = {
            "name": random.choice(["Goblin", "Skeleton", "Bandit"]),
            "health": random.randint(50, 80),
            "attack": random.randint(10, 15),
            "xp": random.randint(30, 50),
            "gold": random.randint(15, 30)
        }

    print(f"⚔️ {enemy['name']} appears!")
    shield = 0

    while enemy["health"] > 0 and player["health"] > 0:
        print("\n1. Attack")
        print("2. Use Potion")
        print("3. Use Skill")
        print("4. Run" if not boss else "4. Wait")

        choice = input("Choose action: ")

        if choice == "1":
            dmg = random.randint(player["attack"] - 3, player["attack"] + 4)
            enemy["health"] -= dmg
            print(f"🗡️ You deal {dmg} damage")

        elif choice == "2":
            use_potion(player)

        elif choice == "3":
            shield = use_skill(player, enemy)

        elif choice == "4" and not boss:
            if random.random() < 0.5:
                print("🏃 You escaped!")
                return
            else:
                print("❌ Escape failed!")
        else:
            print("Invalid choice")
            continue

        if enemy["health"] > 0:
            enemy_dmg = random.randint(enemy["attack"] - 3, enemy["attack"] + 3)
            enemy_dmg = max(0, enemy_dmg - shield)
            shield = 0
            player["health"] -= enemy_dmg
            print(f"💥 {enemy['name']} hits you for {enemy_dmg}")

    if player["health"] <= 0:
        print("💀 You died. Game Over.")
        exit()

    print(f"🏆 You defeated {enemy['name']}!")
    player["gold"] += enemy["gold"]
    player["xp"] += enemy["xp"]
    print(f"+{enemy['gold']} gold | +{enemy['xp']} XP")
    check_level_up(player)

# ---------- SHOP ----------
def shop(player):
    while True:
        print("\n🏪 SHOP")
        print("1. Buy Healing Potion (20 gold)")
        print("2. Exit shop")
        choice = input("Choose: ")

        if choice == "1":
            if player["gold"] >= 20:
                player["gold"] -= 20
                player["inventory"].append("Healing Potion")
                print("🧪 Potion added!")
            else:
                print("❌ Not enough gold")
        elif choice == "2":
            break
        else:
            print("Invalid choice")

# ---------- MAP ----------
locations = ["Town", "Forest", "Cave"]

def move_location(player):
    print("\nWhere do you want to go?")
    for i, loc in enumerate(locations, 1):
        print(f"{i}. {loc}")
    choice = input("Choose location: ")
    if choice.isdigit() and 1 <= int(choice) <= len(locations):
        player["location"] = locations[int(choice)-1]
        print(f"🏞️ You moved to {player['location']}")
    else:
        print("Invalid choice")

# ---------- EXPLORE ----------
def explore(player):
    if player["location"] == "Town":
        print("🏘️ You are in Town. Safe place. You can visit shop or rest.")
    else:
        event = random.choice(["enemy", "treasure", "nothing"])
        if event == "enemy":
            fight(player)
        elif event == "treasure":
            gold = random.randint(20, 50)
            player["gold"] += gold
            if random.random() < 0.5:
                player["inventory"].append("Healing Potion")
                print(f"🎁 You found {gold} gold and a Healing Potion!")
            else:
                print(f"💰 You found {gold} gold!")
        else:
            print("🌫️ Nothing interesting here...")

# ---------- MAIN MENU ----------
def main_menu(player):
    while True:
        clear()
        show_status(player)
        print("1. Move Location")
        print("2. Explore")
        print("3. Shop")
        print("4. Fight Boss")
        print("5. Save Game")
        print("6. Exit")

        choice = input("Choose: ")

        if choice == "1":
            move_location(player)
        elif choice == "2":
            explore(player)
        elif choice == "3":
            shop(player)
        elif choice == "4":
            fight(player, boss=True)
            print("🎉 YOU DEFEATED THE BOSS! YOU WIN!")
            exit()
        elif choice == "5":
            save_game(player)
        elif choice == "6":
            print("👋 Goodbye!")
            break
        else:
            print("Invalid option")

# ---------- START ----------
def start_game():
    print("🧙 TEXT ADVENTURE RPG")
    print("1. New Game")
    print("2. Load Game")

    choice = input("Choose: ")

    if choice == "1":
        player = create_player()
        main_menu(player)
    elif choice == "2":
        player = load_game()
        if player:
            print("✅ Save loaded")
            main_menu(player)
        else:
            print("❌ No save found")
    else:
        print("Invalid choice")

if __name__ == "__main__":
    start_game()