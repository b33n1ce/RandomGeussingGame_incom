import random
def game():
    #defining a vaiable to the random number
    random_number = random.randint(1, 100)
    #number of attempts at start
    attempts = 0
    while True:
        geuss = int(input("Guess a number between 1 and 100: "))
        attempts += 1
        low_number = geuss - 10
        high_number = geuss + 10
        
        if geuss == random_number:
            print(f"congratulations you won in {attempts}")
            break
        elif low_number <= random_number <= high_number:
            print("You are very close!!")
        else:
            print(f"No {geuss} is not the right number")
while True:
    game()
