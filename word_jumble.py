import random

words_list = ['table','computer','bottle','chandelier','tissue','camera','rabbit','mirror','printer','heater','plant','mango']

def jumble_word(word):
    char_list = list(word)
    random.shuffle(char_list)
    return ''.join(char_list)

def give_hint(word):
    return f'The first letter of the word is {word[0]}'

# Main game function
def play_game():
    score = 0
    rounds = 5
    chosen_words = []

    print('Welcome to the word jumble game.\n ')
    for round in range(1,rounds + 1):
        word = random.choice(words_list)

        while word in chosen_words:
            word = random.choice(words_list)
        chosen_words.append(word)

        jumbled_word = jumble_word(word)
        print(f'Round number: {round}')

        print(f'Here is your jumbled word: {jumbled_word}')

        # Option for hint
        hint = input('Do you want a hint? (yes/no) ').lower()
        if hint == 'yes':
            print(give_hint(word))
        guess = input('Guess the word. ').lower()

        # Input validation
        while not guess.isalpha():
            print('Invalid input. Please enter only letters. ')
            guess = input('Guess the word. ').lower()

        if guess == word:
            print('Congratulations. You guessed the word correctly.')
            score += 1
        else:
            print(f'Sorry you guessed the word incorrectly. The word was {word}')
    
    print(f'The game is complete. Your final score is {score}/5 ')

play_game()
