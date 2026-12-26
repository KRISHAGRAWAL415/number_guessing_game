import random
computer = random.randint(1,100)
tries = 0
while True:
    tries = tries +1
    human = int(input("guess the number from 1 to 100 :-"))
    if computer == human:
        print(f"congrulation you win in {tries} tries !") 
        break
    elif human > computer:
        print(" sorry guess lower !")
    elif human < computer:
        print(" sorry guess higher !")
