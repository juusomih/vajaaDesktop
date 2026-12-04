#from main import enter_town
def open_shop(inventory):
    print("Welcome to the shop")
    print("1: Sword: 10 gold")
    print("2: Apple: 5 gold")
    print("3: Torch: 5 gold")


    choice = input("What do you want to buy?")

    inventory = ["sword", "apple", "torch"]

    if(choice == "1"):
        print("You bought a sword")
        inventory.append("sword")
    elif(choice == "2"):
        print("You bought an apple")
        inventory.append("apple")
    elif(choice == "3"):
        print("You bought a torch")
        inventory.append("torch")
    else:
        print("You didn't by anything")

        # Tee lisäominaisuus, että miekan osto tallentuu muuttujaan
        ## Tee ominaisuus, että voi ostaa soihdun

