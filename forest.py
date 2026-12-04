def enter_forest(inventory: list):
    print("You enter the forest")
    print("A very big and angry troll appears front of you!")

    choice = input("Do you want to fight? (yes/no):")

    if('Trolls eye' not in inventory):    
        if(choice == "yes"):
            if('sword' in inventory):
                print('You fight the troll with the sword and win!')
                inventory.append('Trolls eye')
                print('You get a trolls eye.')
            else:
                print("You fight the troll and your ass is kicked!")
        else:
            print("You escape back to village.")
    else:
        print('You stroll the forest uninterupted because the troll is already dead')
            

   
