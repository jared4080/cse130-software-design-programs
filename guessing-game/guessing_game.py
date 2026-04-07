# 1. Name:
#      Jared
# 2. Assignment Name:
#      Lab 01: Guessing Game
# 3. Assignment Description:
#      -describe what this program is meant to do-
#       This program asks the user how many possible numbers they want to guess out of.
#       It will then select a random number from 1 to that max number that was picked.
#       The program will then ask the user to guess the number, let them know if
#       they are too high, or too low. Once the user guesses the number. It will
#       print out all your attempt history.
# 4. What was the hardest part? Be as specific as possible.
#      -a paragraph or two about how the assignment went for you-
#       The hardest part would have to be refactoring code. When I came in to fix the assignment
#       I found that there were a few areas that could use refactoring. The biggest change is probably
#       the function that gets a number from the user instead of having duplicate code both asking
#       the user for a number. The other thing I did was make the attempts increase everytime you guessed
#       because the code did that in all cases, I might as well just make it happen everytime the guessing
#       part loops over again.
# 5. How long did it take for you to complete the assignment?
#      -total time in hours including reading the assignment and submitting the program-
#       This assignment took me about 45 minutes to complete, but took a lot longer
#       due to re-submitting. I would say it took about 2 hours in total.


import random


def get_num(prompt: string) -> int:
    while True:
        try:
            return int(input(prompt))
            break
        except ValueError as error:
            print("invalid input")


def main() -> None:
    print("welcome to my home!")
    print("try to guess a number with as few attempts as possible")

    while True:
        max_value: int = get_num(("\nhow many possible numbers would you like to guess from?: "))
        random_num: int = random.randint(1, max_value)

        guesses: list = []
        attempt_count: int = 0

        while True:
            num_guess: int = get_num(f"guess a number out of {max_value}: ")
            
            guesses.append(num_guess)
            attempt_count += 1

            if num_guess != random_num:
                if num_guess > random_num:
                    print("too high!")
                    continue
                elif num_guess < random_num:
                    print("too low!")
                    continue
            else:
                print(f"\nyou got it! the number was {random_num}")
                break
        
        print(f"\nit took you {attempt_count} times until you found the number")
        print(f"here are all of your guesses you baka! {guesses}")

        does_restart = input("go again? y/n: ")
        if does_restart == "y":
            print()
            continue
        else:
            break

    print("bye!")


if __name__ == "__main__":
    main()