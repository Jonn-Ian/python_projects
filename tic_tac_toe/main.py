import random

spaces = list(range(9))

def pointer():
    win_checker = [
        # horizontal
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        # vertical
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        # diagonal
        [0, 4, 8], [2, 4, 6]
    ]

    for condition in win_checker:
        x, y, z = condition
        if spaces[x] == spaces[y] == spaces[z] and isinstance(spaces[x], str):
            return f"The winner is {spaces[x]}"

    if all(isinstance(s, str) for s in spaces):
        return "It's a draw!"

    return None

def markers(h_marks):
    match h_marks:
        case 0:
            return "O", "X"
        case 1:
            return "X", "O"
        case _:
            return "Invalid choice"

def tictactoe():
    print("\n\n||=====||=====||======||")
    for row in range(3):
        print(f"||  {spaces[row * 3]}  ||  {spaces[row * 3 + 1]}  ||  {spaces[row * 3 + 2]}   ||")
        print("||=====||=====||======||")

def computer():
    available = [s for s in spaces if isinstance(s, int)]
    if available:
        comp_choice = random.choice(available)
        return comp_choice
    return None

user_markers = int(input("\nChoose your marker: 0 for 'O', and 1 for 'X': "))
p, c = markers(user_markers)

print(f"\n\nPlayer: {p} \nComputer: {c}")
tictactoe()

while True:
    try:
        put_markers = int(input("Choose an available box number (0–8): "))
        if put_markers in spaces and isinstance(spaces[put_markers], int):
            spaces[put_markers] = p
            tictactoe()

            result = pointer()
            if result:
                print(result)
                break

            comp_choice = computer()
            if comp_choice is not None:
                spaces[comp_choice] = c
                print(f"\nComputer chose: {comp_choice}")
                tictactoe()

                result = pointer()
                if result:
                    print(result)
                    break
            else:
                print("No more spaces left. Game over.")
                break
        else:
            print("The spot is already taken, try again.")
    except ValueError:
        print("Please enter a number that's not taken.")