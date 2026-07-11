again = "yes"
while again.lower() == "yes":
    board = [" "]*9
    player = "X"
    while True:

        print(board[0], " |", board[1], "|", board[2])
        print("---+---+---")
        print(board[3], " |", board[4], "|", board[5])
        print("---+---+---")
        print(board[6], " |", board[7], "|", board[8])

        position = int(input(f"Hi player {player}, pick a number from 0-8: "))

        if board[position] != " ":
            print("Sorry, you can't take this spot!")
            print("Please try again! \n")
        else:
            print("We have registered your spot.")

        board[position] = player

        if (
        (board[0] == board[1] == board[2] != " ")or
        (board[3] == board[4] == board[5] != " ")or
        (board[6] == board[7] == board[8] != " ")or
        (board[0] == board[3] == board[6] != " ")or
        (board[1] == board[4] == board[7] != " ")or
        (board[2] == board[5] == board[8] != " ")or
        (board[0] == board[4] == board[8] != " ")or
        (board[2] == board[4] == board[6] != " ")
        ):
            print(f"Player {player} wins!") 
            break
        elif " " not in board:
            print("It's a draw!")
            break
        
        if player == "X":
            player = "O"
        else:
            player = "X"
    again = input("Would you like to play again (yes or no)?: ")
print("Okay, see you next time!")
#ps : I know this code is not perfect, but I am still learning. If you have any suggestions, please let me know!git