import time
import os
import random as rd
from wonderwords import RandomWord

def clear_screen():

	os.system('cls')

def validate_time():

	seconds = input("Pause time: ")
	is_number = seconds.isdigit()

	while not is_number:
		
		seconds = input("Pause (valid number) time: ")
		is_number = seconds.isdigit()

	seconds = int(seconds)

	return seconds

def validate_word_count():

	amount_of_words = input("Enter the amount of words to remember: ")
	is_number = amount_of_words.isdigit()

	while not is_number:

		amount_of_words = input("Enter (valid number) the amount of words to remember: ")
		is_number = amount_of_words.isdigit()

	amount_of_words = int(amount_of_words)
	clear_screen()

	return amount_of_words

def display_words_to_remember(words, seconds):
	
	for word in words:

		print(word)

	time.sleep(seconds)
	clear_screen()

def run_memory_game():
	
	dictionary = RandomWord()
	seconds = validate_time()
	amount_of_words = validate_word_count()
	multiple_words = dictionary.random_words(amount_of_words)
	display_words_to_remember(multiple_words, seconds)
	score = 0
	memory_words = []

	for index in range(len(multiple_words)):

		number = index + 1
		correct_word = multiple_words[index]
		guess = input(f"Word {number}: ").lower().strip()

		if correct_word == guess:

			score += 1
			clear_screen()
			memory_words.append(correct_word)

			for word in memory_words:

				print(word)

			if score == len(multiple_words):

				print("You win")

		else:

			clear_screen()
			print(f"You lose, the next word was actually {correct_word} not {guess}, your score is {score} / {len(multiple_words)}")
			break

run_memory_game()