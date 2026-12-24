# Python Assignment 3 - While Loop, For Loop and Functions

# 1. While Loop - Number Guessing Game

import random

# Generate a random number between 1 and 10
secret_number = random.randint(1, 10)

# Set maximum number of attempts
attempts = 3

# Start the guessing game
while attempts > 0:

    guess = int(input("Guess the number (between 1 and 10): "))

    # Check if the guess is out of range
    if guess < 1 or guess > 10:
        print("Your guess is out of range. Please guess a number between 1 and 10.")
        continue

    # Reduce the number of attempts
    attempts -= 1

    # Check the guessed number
    if guess == secret_number:
        print("Congratulations! You guessed the correct number.")
        break

    elif guess > secret_number:
        print("Too high.")

    else:
        print("Too low.")

    if attempts > 0:
        print("Try again. Attempts remaining:", attempts)

else:
    print("Better luck next time!")
    print("The correct number was:", secret_number)

    # 2. For Loop - Multiplication Table Generator

# Accept input from the user
number = int(input("Enter the number for which you want the multiplication table: "))

# Generate multiplication table from 1 to 10
for i in range(1, 11):

    # Calculate the product
    result = number * i

    # Display the multiplication table
    print(number, "x", i, "=", result)

    # 3. Function - BMI Calculator

# Define a function to calculate BMI
def calculate_bmi(weight, height):
    bmi = weight / (height ** 2)
    return bmi

# Accept weight and height from the user
weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

# Calculate and display BMI
if weight > 0 and height > 0:
    bmi = calculate_bmi(weight, height)
    print(f"Your BMI is: {bmi:.2f}")

else:
    print("Please enter valid weight and height.")