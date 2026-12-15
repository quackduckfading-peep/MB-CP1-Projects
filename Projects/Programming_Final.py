# Ren Brown, 1, Programming Final

def basic_stats():
    hp = 50
    combat_skills = 20
    magic = 30
    papapa = input(f"Would you like to view stats? ")
    if papapa == "yes":
        print(f"You have {hp} hp, {combat_skills} combat skills, and {magic} magic skills.")
    else:
        print(f"Okay.")

def magic_room():
    print(f"Magic Training")
    inv = input(f"There are two books. Have you picked them up?").strip().lower()
    if inv == "yes":
        print(f"Okay")
    elif inv == "no":
        triangle_spellbook = magic +5
        circle_spellbook = magic +5
        print(f"The triangle shaped spellbook has been added to your inventory.")
        inventory.add(*triangle_spellbook)
        print(f"The circle shaped spellbook has been added to your inventory.")
        inventory.add(*circle_spellbook)
    qip = input(f"Would you like to train?").strip().lower()
    if qip == "yes":
        magic = +2
        print(f"You trained and gained +{magic} magic skills.")
    else:
        print(f"Okay.")

def combat_train_room():
    print(f"Combat Training")
    tnt = input("Would you like to train?").strip().lower()
    if tnt == "yes":
        combat_skills = +5
        print(f"You trained and gained +{combat_skills} combat skills.")
    else:
        print(f"Okay.")

def intro():
    print(f"You are in the future. This place is called the Mirror Room.")
    hp = 50
    print(f"Your HP is currently {hp}.")
    sword = input(f"Would you like to pick up that sword?").strip().lower()
    if sword == "yes":
        combat_skills = 20
        print(f"You gained {combat_skills} combat skills.")
    else:
        print(f"Okay.")
    necklace = input(f"Would you like to pick up that necklace?")
    if necklace == "yes":
        mana = 30
        print(f"You gained {mana} magic skills")
    else:
        print("Okay.")
        breakpoint
    print(f"You have {hp} hp, {combat_skills} combat skills, and {mana} magic skills.")
    print(f"These mirrors will help you jump to each differnt room.")
    print(f"This second mirror is for your magic training. After practicing, you may gain some points to your magic. You can call this room 'Magic Training'")
    print(f"This third mirror is for you to practice your combat skills. After practicing, you may gain some points to your combat skills. You can call this room 'Combat Training'")
    print(f"This fourth mirror is a spring of water where you can regain HP after a battle. You can call this room 'Recovery Spring'")
    print(f"This seventh mirror will remain locked until you have defeated History. History is a miniboss battle in room four. You can call this room 'Shop'")
    print(f"This fourth mirror is where History resides. You may fight it once you are ready.")
    print(f"This thir mirror is called Skeleton Room. You may practice how well you can fight here without gaining anything in turn. It is simply to test your own limits.")
    
def recovery_room():
    print(f"Recovery Spring")
    heal = input(f"Would you like to heal? ").strip().lower()
    if heal == "yes":
        hp = +20
        print(f"You healed {hp} HP.")
    else:
        print(f"Okay.")

def mirror():
    choose = input(f"Which of the mirrors would you like to enter?").strip().lower()
    if choose == "this room" or "Mirror Room":
        print(f"We are already here.")
    elif choose == "magic training":
        print(f"In you go.")
        magic_room()
        return
    elif choose == "combat training":
        print(f"In you go.")
        combat_train_room()
        return
    elif choose == "recovery spring":
        print(f"In you go.")
        recovery_room()
        return


inventory = []
intro()
rooms = input(f"What would you like to do? ").strip().lowr()