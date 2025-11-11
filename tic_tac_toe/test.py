import random

spaces = list(range(9))

def computer():
    for i in range(len(spaces)):
        comp_choice = random.choice(spaces)
        print(comp_choice)
        return comp_choice

computer()