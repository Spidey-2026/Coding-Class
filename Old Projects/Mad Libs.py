import random

print("Welcome to Mad Libs!")
name = input("Enter your name: ")
animal = input("Enter your favourite animal: ")
person = input("Enter the name of anyone: ")
verb = input("Enter a verb: ")
adjective = input("Enter an adjective: ")
noun = input("Enter a noun: ")
colour = input("Enter your favourite colour: ")
place = input("Enter somewhere you like to go: ")

while True:
    stories = [
        f"{name} once told me they saw a gigantaun {animal}, and it {verb}(s) so much! They told me that they ran away and bumped into {person}! Then they both got chased by the {animal}! How terrifing!",

        f"I saw a talking {animal} while I was walking to school with {person}, and we got so scared! It's eyes changed colour, and at the moment they were {colour}! {verb}!",

        f"{person} was sitting next to {noun} while they were {verb}. I asked them why, and {person} said it was homework! It was very {adjective} if you ask me!"

        f"One day, {name} went to {place} and saw a {adjective} {animal} trying to {verb}. It was the funniest thing ever!",
            
        f"At {place}, {name} found a {adjective} {animal} that loved to {verb} all day long.",
            
        f"{name} couldn't believe their eyes when a {adjective} {animal} started to {verb} right in the middle of {place}!",
            
        f"In {place}, a {adjective} {animal} asked {name} if it could {verb}. What a strange day!"
    ]
    story = random.choice(stories)
    print(story)

    opinion = input("Do you like your new story?: ")
    if opinion.lower() == "yes":
        print("Yay! Thank you for choosing Mad Libs.")
        break
    elif opinion.lower() == "no":
        print ("Sorry about that. Here is another one: ")
    else:
        print("Please answer with only Yes or NO: ")
        print("Please try again! \n")
        opinion = input("Do you like your new story?(YES or NO): ")
        if opinion.lower() == "yes":
            print("Yay! Thank you for choosing Mad Libs.")
            break
        elif opinion.lower() == "no":
            print ("Sorry about that. Here is another one: ")