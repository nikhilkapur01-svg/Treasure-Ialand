print(r'''
*******************************************************************************
          |                   |                  |                     |
 _________|________________.=""_;=.______________|_____________________|_______
|                   |  ,-"_,=""     `"=.|                  |
|___________________|__"=._o`"-._        `"=.______________|___________________
          |                `"=._o`"=._      _`"=._                     |
 _________|_____________________:=._o "=._."_.-="'"=.__________________|_______
|                   |    __.--" , ; `"=._o." ,-"""-._ ".   |
|___________________|_._"  ,. .` ` `` ,  `"-._"-._   ". '__|___________________
          |           |o`"=._` , "` `; .". ,  "-._"-._; ;              |
 _________|___________| ;`-.o`"=._; ." ` '`."\ ` . "-._ /_______________|_______
|                   | |o ;    `"-.o`"=._``  '` " ,__.--o;   |
|___________________|_| ;     (#) `-.o `"=.`_.--"_o.-; ;___|___________________
____/______/______/___|o;._    "      `".o|o_.--"    ;o;____/______/______/____
/______/______/______/_"=._o--._        ; | ;        ; ;/______/______/______/_
____/______/______/______/__"=._o--._   ;o|o;     _._;o;____/______/______/____
/______/______/______/______/____"=._o._; | ;_.--"o.--"_/______/______/______/_
____/______/______/______/______/_____"=.o|o_.--""___/______/______/______/____
/______/______/______/______/______/______/______/______/______/______/_____ /
*******************************************************************************
''')
print("Welcome to Treasure Island.")
Name = input("What is your name?")
print("Your mission is to find the treasure," + Name)
print("You are standing at the edge of the road!")
Direction = input("Where do you go? Left of Right?")
if Direction == "Left" or  Direction == "left":
    print("You have reached at the bank of a river?")
    water =input("Will you wait or swim?")
    if water =="wait" or water == "Wait":
        print("You have reached at a Door!")
        Door = input("Where do you go? Yellow, Red, or Blue?")
        if Door == "yellow" or Door == "yellow":
            print("You have won the treasure!")
        elif Door == "Red" or Door == "red":
            print("You loose")
        elif Door == "Blue" or Door == "blue":
            print("You loose")
        else:
            print("Chala jaa bhosadike")
    elif water =="swim" or water == "Swim":
        print("Your game is over...asshole")
    else:
        print("Bola na theek se daal loduchand")
elif Direction == "Right" or Direction == "right":
    print("Your game is over...asshole")
else:
    print("Theek se type kar lodu")
