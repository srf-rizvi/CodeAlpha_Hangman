def initialise():
    import random

    words = ["python", "galaxy", "mystery", "jungle", "wizard"]  # list of words
    word = random.choice(words)  # selects random word
    length = len(word)  # stores length of random word

    current_progress = ["_" for _ in word]  # replaces all characters in word with '_'
    chances = 6
    return word, length, current_progress, chances


def check_guess(word, length, current_progress, chances, guess):
    flag = False
    for i in range(length):  # iterate over word
        if word[i] == guess:
            flag = True  # found a match
            current_progress[i] = guess  # update current progress

    if not flag:  # no matches found
        print("Wrong Guess!")
        chances = chances - 1
        print("Remaining chances:", chances)

    return flag, chances, current_progress


def hint(word, current_progress, chances):
    import random

    chances -= 1
    hidden_letters = [word[i] for i in range(len(word)) if current_progress[i] == "_"]  # list of un-guessed letters
    if hidden_letters:
        hint_letter = random.choice(hidden_letters)     # select & print random un-guessed letter
        print("💡 Hint! The word contains the letter:", hint_letter)
        for i in range(len(word)):  # iterate over word
            if word[i] == hint_letter:
                current_progress[i] = hint_letter  # update current progress
    print("Remaining chances:", chances)
    return chances


# main code
word, length, current_progress, chances = initialise()

print("Welcome to Hangman".center(80))
print("You have ", chances, "chances")
print("Guess the word:")
print(" ".join(current_progress))

guessed_letters = set()     # a set of guessed letters
while chances >= 1 and "_" in current_progress:
    # prompting hint after 3 wrong guesses
    if chances == 3 and current_progress.count("_") > 2:
        check_hint = input("You wanna hint yet? Beware, one hint will cost you one life.. (y/n)").lower()
        if check_hint == "y":
            chances = hint(word, current_progress, chances)
            print(" ".join(current_progress))
        else:
            print("Ok then, let's see if you can win this without me")

    guess = input("Guess a letter: ").lower()
    if guess in guessed_letters:        # checking if guess is re-used
        print("nu-uh. Can't guess the same letter twice. Try again")
        continue        # back to top of loop

    guessed_letters.add(guess)      # adding guess into list
    flag, chances, current_progress = check_guess(word, length, current_progress, chances, guess)

    if flag:       # if there's a correct guess
        print(" ".join(current_progress))

if chances < 1:
    print("What a loser lmaooo")
    print("The word was: ", word)
else:
    print("Congratulations! The word was", word)
