def enter_cave(inventory):
    print("You enter the cave")
    print("You have to choose left, right or middle path")

    choice = input("Choose path: ")

    if choice == "left":
        print("You encounter a giant spider and you get eaten")
    elif choice == "right":
        print("You find a chest with full of rubies")
        print("You leave the cave")
    elif choice == "middle":
        print("You get lost and die of thirst")
    else:
        print("Try again")