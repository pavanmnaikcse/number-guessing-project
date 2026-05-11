import random
number=random.randint(0,101)

def game_algoritham(name):
    for i in range(name):
        print(f"you have {name} attempts")
        num = int(input("guess the number:"))
        if number==num:
            print("you got it ")
        elif num>number and name!=0:
            print("too high")
            name=name-1

        elif num<number and name!=0:
            print("too low")
            name=name-1
    if name==0:
        print("you loose")

print("welcome to the number guessing game")
mode=input("enter the mode 'easy' or 'hard':").lower()

if mode=="easy":
    easy=10
    game_algoritham(easy)

elif mode=="hard":
    hard=5
    game_algoritham(hard)

else:
    print("enter a proper choice ")
    