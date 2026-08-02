import time
import random

sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "Pack my box with five dozen liquor jugs.",
    "Sixty zippers were quickly picked from the woven jute bag.",
    "Mr. Jock, TV quiz Ph.D., bags few lynx.",
    "How vexingly quick daft zebras jump.",
    "Lazy gray foxes sniff jewels.",
    "Jovial black xenophobes quiz my folks.",
    "Whenever the black fox jumped the squirrel gazed suspiciously.",
    "All the queens live in lovely cozy houses."
]

sentence = random.choice(sentences)
print(sentence)

while True:
    print ("Type the sentence below exactly as it is shown.")
    print (sentence)
    input("Press enter to start.")

    start_time = time.time()
    user = input("Start typing: ")
    end_time = time.time()
    total_time = end_time - start_time

    words = len(user.split())
    WPM = (words / total_time) * 60
    rounded_time = round(total_time, 2)
    rounded_WPM = round(WPM, 0)
    print ("\n Results")
    print (f"You typed {words} words in {rounded_time} seconds, so you can type {rounded_WPM} words per minute.")
    opinion = input("Would you like to play again? ")
    if opinion.lower() == "no":
        print("Okay, see you next time!")
        break
    elif opinion.lower() == "yes":
        print ("Okay, here is another one to try: ")
    else:
        print("Please answer with only Yes or NO: ")
        print("Please try again! \n")
        opinion = input("Would you like to play again? ")
        if opinion.lower() == "no":
            print("Okay, see you next time!")
            break
        elif opinion.lower() == "yes":
            print ("Okay, here is another one to try: ")