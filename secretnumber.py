import random

secret_number = random.randint(1,100)

secret_number = 74

attempts = 0

while attempts < 5:
    guess = int(input("Guess a number between 1 to 100: "))
    attempts +=1 
        
    if guess > secret_number:
        print("Too High, Try Again!")

    elif guess < secret_number:
        print("Too Low, Try Again!")
        
    else:
        print(f"Congratulations! The number you guessed is correct. The guessed number was {secret_number}")
            
if secret_number != guess:
    print(f"GAME OVER! You lost! The secret number was {secret_number}")
