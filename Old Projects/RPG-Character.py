full_dot = '●'
empty_dot = '○'

def create_character(name, strength, intelligence, charisma):

    if not isinstance(name, str):
        print("The character name should be a string")
    if name == "":
        print("The character should have a name")
    if len(name) > 10:
        print("The character name is too long")
    if " " in name:
        print("The character name should not contain spaces")


    if not isinstance(strength, int) or not isinstance(intelligence, int) or not isinstance(charisma, int):
        print("All stats should be integers")
    if strength < 1 or intelligence < 1 or charisma < 1:
        print("All stats should be no less than 1")
    if strength > 4 or intelligence > 4 or charisma > 4:
        print("All stats should be no more than 4")
    if strength + intelligence + charisma != 7:
        print("The character should start with 7 points")
    

    line1 = f"{name}"
    line2 = f"STR {full_dot * strength}{empty_dot * (10 - strength)}"
    line3 = f"INT {full_dot * intelligence}{empty_dot * (10 - intelligence)}"
    line4 = f"CHA {full_dot * charisma}{empty_dot * (10 - charisma)}"
    
    print (f"{line1}\n{line2}\n{line3}\n{line4}")

create_character('ren', 4, 2, 1)