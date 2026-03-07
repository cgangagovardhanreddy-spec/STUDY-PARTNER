import random
import os

# --- 1. Word List ---
# You can expand this list as much as you like!
WORD_LIST = [
    "PYTHON", "PROGRAMMING", "COMPUTER", "DEVELOPER", "CHALLENGE",
    "KEYBOARD", "MONITOR", "ALGORITHM", "VARIABLE", "FUNCTION",
    "INTEGER", "STRING", "BOOLEAN", "DEBUGGING", "SYNTAX",
    "JAVASCRIPT", "HTML", "CSS", "DATABASE", "FRAMEWORK"
]

# --- 2. Hangman ASCII Art Stages ---
# These represent the hangman figure at different stages of incorrect guesses.
# There are 7 stages, corresponding to 0 to 6 incorrect guesses.
HANGMAN_STAGES = [
    """
       -----
       |   |
           |
           |
           |
           |
      -------
    """,
    """
       -----
       |   |
       O   |
           |
           |
           |
      -------
    """,
    """
       -----
       |   |
       O   |
       |   |
           |
           |
      -------
    """,
    """
       -----
       |   |
       O   |
      /|   |
           |
           |
      -------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
           |
           |
      -------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      /    |
           |
      -------
    """,
    """
       -----
       |   |
       O   |
      /|\\  |
      / \\  |
           |
      -------
    """
]

# --- 3. Game Functions ---

def clear_screen():
    """Clears the console screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def choose_word(words):
    """Chooses a random word from the given list."""
    return random.choice(words)

def display_game_state(word, guessed_letters, incorrect_guesses):
    """
    Displays the current state of the game:
    - Hangman figure
    - Word with guessed letters revealed
    - Number of lives left
    - Letters already guessed
    """
    clear_screen()
    print(HANGMAN_STAGES[incorrect_guesses])

    displayed_word = ""
    for letter in word:
        if letter in guessed_letters:
            displayed_word += letter + " "
        else:
            displayed_word += "_ "
    
    print("\nWord: ", displayed_word)
    print("Lives left:", 6 - incorrect_guesses) # Assuming 6 initial lives
    print("Guessed letters:", ", ".join(sorted(list(guessed_letters))))
    print("-" * 30)

def get_player_guess(guessed_letters):
    """
    Prompts the player for a letter guess and validates the input.
    Ensures it's a single, un-guessed letter.
    """
    while True:
        guess = input("Guess a letter: ").upper() # Convert to uppercase for consistency

        if not guess.isalpha() or len(guess) != 1:
            print("Invalid input. Please enter a single letter.")
        elif guess in guessed_letters:
            print(f"You already guessed '{guess}'. Try again.")
        else:
            return guess

def play_hangman():
    """Main function to run the Hangman game."""
    word_to_guess = choose_word(WORD_LIST)
    guessed_letters = set()  # Using a set for efficient lookup and unique storage
    incorrect_guesses = 0
    max_incorrect_guesses = 6 # Corresponds to the 7 hangman stages (0-6)
    
    game_over = False

    while not game_over:
        display_game_state(word_to_guess, guessed_letters, incorrect_guesses)

        # Check for win condition BEFORE getting next guess
        # All letters in the word must be in guessed_letters
        word_revealed = True
        for letter in word_to_guess:
            if letter not in guessed_letters:
                word_revealed = False
                break
        
        if word_revealed:
            print("\n" + HANGMAN_STAGES[incorrect_guesses]) # Show final state
            print(f"Congratulations! You guessed the word: {word_to_guess}")
            game_over = True
            break # Exit the loop

        if incorrect_guesses >= max_incorrect_guesses:
            print("\n" + HANGMAN_STAGES[max_incorrect_guesses]) # Show full hangman
            print(f"You ran out of lives! The word was: {word_to_guess}")
            game_over = True
            break # Exit the loop

        guess = get_player_guess(guessed_letters)
        guessed_letters.add(guess) # Add guess to the set

        if guess in word_to_guess:
            print(f"Good guess! '{guess}' is in the word.")
        else:
            print(f"Sorry, '{guess}' is not in the word.")
            incorrect_guesses += 1
        
        # Give a moment for the player to read the feedback before clearing screen
        input("Press Enter to continue...") 
    
    # After game ends, ask to play again
    print("-" * 30)
    play_again = input("Do you want to play again? (yes/no): ").lower()
    if play_again == 'yes':
        play_hangman() # Start a new game
    else:
        print("Thanks for playing Hangman!")

# --- 4. Start the Game ---
if __name__ == "__main__":
    play_hangman()