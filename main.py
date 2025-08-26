import random
secret_num=random.randint(1,10)
guessed_correctly = False
print("Welcome to my Number Guessing Game!")
print("I have selected a number from 1 to 10. Can you guess it?")

guess = int(input("Enter your guess: "))
 
if guess < secret_num:
    print("Too low! Try again.")
elif guess > secret_num:
    print("Too high! Try again.")
else:
    print(f"Congrats! You guessed my number {secret_num}")
    guessed_correctly = True

    
      