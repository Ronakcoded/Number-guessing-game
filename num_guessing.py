import random

lowest_num = 1
highest_num = 100
answer = random.randint(lowest_num,highest_num)
guesses = 0
is_running = True


while is_running :
    guess = input("enter your number:")
    if guess.isdigit():
        guess=int(guess)
        guesses += 1

        if guess < answer:
            print("Too Low!,try higher")
            guesses += 1
        elif guess > answer:
            print("Too High , Try lower")
        elif guess == answer:
            print("COrrect!")
            print(f"guesses: {guesses}")
            is_running = False

    else:
        print("Erorr")