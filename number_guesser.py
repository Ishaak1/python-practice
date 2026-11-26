
import random as r
import os

def clear_screen():

	os.system("cls")

def display_menu():

	print("******************************************")
	print("              Number Oracle               ")
	print("******************************************")
	print()
	print("Welcome to Number Oracle!")
	print()
	print("I'm thinking of a number between 1 and 100")
	print("Can you guess what it is?")

def get_user_guess():

	guess = input("Guess a number: ")

	while not guess.isdigit():

		guess = input("Guess a number: ")

	new_guess = int(guess)

	return new_guess

def number_guesser():

	display_menu()
	random_number = r.randint(1, 100)
	print(random_number)
	attempts = 0
	print()
	guess = 0

	while guess != random_number:

		attempts += 1
		guess = get_user_guess()
		clear_screen()

		if guess > random_number:

			print(f"{guess} is too high, try again.")

		elif guess < random_number:

			print(f"{guess} is too low, try again.")

		else:

			print(f"You're correct, you attempted {attempts} times.")

number_guesser()