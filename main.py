import random
while True:
    number = random.randint(1,10)
    attempts = 5
    print("\nWelcome to Number Guessing Game!")
    print("Guess a number between 1 and 10")
    print("you have 5 attempts.")
    for i in range(1, 6):
        guess = int(input("Enter your guess: "))
        if guess == number:
            print("Congratulations! correct guess!")
            print("your score:", 6 - i)
            break
        elif guess < number:
            print("Too low!")
        else:
            print("Too high!")
    else:
        print("Game over!")
        print("Correct number was: ")
        play = input("play again? (yes/no): ")
        if play.lower() != "yes":
           print("thanks for playing!")
           break             
