import tkinter as tk
from board import board
from pieces import piece
from tkinter import messagebox

#---------Functions---------#

# populateboard mutates gameboard
#       gameboard : board
def populateboard(gameboard):
    for i in range(3, 8):
        # place the long rows of black pieces
        gameboard.PlacePiece(0, i, False, False)
        gameboard.PlacePiece(i, 0, False, False)
        gameboard.PlacePiece(gameboard.boardsize() - 1, i, False, False)
        gameboard.PlacePiece(i, gameboard.boardsize() - 1, False, False)
    #place the individual black pieces that stand in front of the others
    gameboard.PlacePiece(1, 5, False, False)
    gameboard.PlacePiece(gameboard.boardsize() - 2, 5, False, False)
    gameboard.PlacePiece(5, 1, False, False)
    gameboard.PlacePiece(5, gameboard.boardsize() - 2, False, False)
    #placing white pieces
    gameboard.PlacePiece(3, 5, True, False)
    for i in range(4, 7):
        gameboard.PlacePiece(4, i, True, False)
    for i in range(3, 8):
        if not i == 5:
            gameboard.PlacePiece(5, i, True, False)
        else:
            gameboard.PlacePiece(5, i, True, True)
    for i in range(4, 7):
        gameboard.PlacePiece(6, i, True, False)
    gameboard.PlacePiece(7, 5, True, False)

# captured checks if a piece is captured, given that x and y are the coordinates
#   of the piece on the board. Returns True if the king is captured, false else
#           piece : piece
#           gameboard : board
#           x : INT 0 <= x < gameboard.boardsize()
#           y : INT 0 <= y < gameboard.boardsize()
def captured(gameboard):
    kingCaptured = False
    captures = []
    for x in range(gameboard.boardsize()):
        for y in range(gameboard.boardsize()):
            if not gameboard.ReadPiece(x, y) == None:
                if gameboard.ReadPiece(x, y).isKing():
                    if x > 0 and x < gameboard.boardsize() - 1 and y > 0 and y < gameboard.boardsize() - 1:
                        if not gameboard.ReadPiece(x - 1, y) == None and not gameboard.ReadPiece(x - 1, y).isWhite() == gameboard.ReadPiece(x,y).isWhite() and not gameboard.ReadPiece(x + 1, y) == None and not gameboard.ReadPiece(x + 1, y).isWhite() == gameboard.ReadPiece(x,y).isWhite() and not gameboard.ReadPiece(x, y - 1) == None and not gameboard.ReadPiece(x, y - 1).isWhite() == gameboard.ReadPiece(x,y).isWhite() and not gameboard.ReadPiece(x, y + 1) == None and not gameboard.ReadPiece(x, y + 1).isWhite() == gameboard.ReadPiece(x,y).isWhite():
                            messagebox.showinfo("All is lost!", "The King has been captured")
                            kingCaptured = True
                            return kingCaptured
                else:
                    # checks if a piece is not on left or right edges of the board
                    if x > 0 and x < gameboard.boardsize() - 1:
                        # checks if there are pieces of opposing colour to the left and
                        # right of the piece
                        if not gameboard.ReadPiece(x - 1, y) == None and not gameboard.ReadPiece(x - 1, y).isWhite() == gameboard.ReadPiece(x,y).isWhite() and not gameboard.ReadPiece(x + 1, y) == None and not gameboard.ReadPiece(x + 1, y).isWhite() == gameboard.ReadPiece(x,y).isWhite():
                            captures.append([x, y])
                        # checks if a piece is to the right of the top left or bottom left corners    
                        if x == 1 and (y == 0 or y == gameboard.boardsize() - 1) and not gameboard.ReadPiece(x + 1, y) == None and not gameboard.ReadPiece(x + 1, y).isWhite() == gameboard.ReadPiece(x, y).isWhite():
                            captures.append([x, y])
                        # checks if a piece is to the left of the top right or bottom right corners
                        if x == gameboard.boardsize() - 2 and (y == 0 or y == gameboard.boardsize() - 1) and not gameboard.ReadPiece(x - 1, y) == None and not gameboard.ReadPiece(x - 1, y).isWhite() == gameboard.ReadPiece(x, y).isWhite():
                            captures.append([x, y])
                    # checks if a piece is not on the top or bottom edge of the board
                    if y > 0  and y < gameboard.boardsize() - 1:
                        # checks if there are pieces of opposing colour above and below
                        # the piece
                        if not gameboard.ReadPiece(x, y - 1) == None and not gameboard.ReadPiece(x, y - 1).isWhite() == gameboard.ReadPiece(x,y).isWhite() and not gameboard.ReadPiece(x, y + 1) == None and not gameboard.ReadPiece(x, y + 1).isWhite() == gameboard.ReadPiece(x,y).isWhite():
                            captures.append([x, y])
                        if y == 1 and (x == 0 or x == gameboard.boardsize() - 1) and not gameboard.ReadPiece(x, y + 1) == None and not gameboard.ReadPiece(x, y + 1).isWhite() == gameboard.ReadPiece(x, y).isWhite():
                            captures.append([x, y])
                        if y == gameboard.boardsize() - 2 and (x == 0 or x == gameboard.boardsize() - 1) and not gameboard.ReadPiece(x, y - 1) == None and not gameboard.ReadPiece(x, y - 1).isWhite() == gameboard.ReadPiece(x, y).isWhite():
                            captures.append([x, y])
    for capture in captures:
        gameboard.RemovePiece(capture[0], capture[1])
        print("The piece at x: ", capture[0], " y: ", capture[1], " has been captured")
    return kingCaptured

# availablemoves returns an array of locations to which a given piece can move,
#   given that x and y are given coordinates of the piece on the board
#           piece : piece
#           gameboard : board
#           x : INT 0 <= x < gameboard.boardsize()
#           y : INT 0 <= y < gameboard.boardsize()
def availablemoves(piece, gameboard, x, y):
    moves = []
    # error catcher
    if not piece == None:
        # adds a list of all empty spaces to the right of piece, stopping at the first
        # occupied space
        for i in range(1, gameboard.boardsize() - x):
            if gameboard.ReadPiece(x + i, y) == None:
                moves.append([x + i, y])
            else:
                break
        # adds a list of all empty spaces to the left of piece, stopping at the first
        # occupied space
        for i in range(1, x + 1):
            if gameboard.ReadPiece(x - i, y) == None:
                moves.append([x - i, y])
            else:
                break
        # adds a list of all empty spaces below piece, stopping at the first
        # occupied space
        for i in range(1, gameboard.boardsize() - y):
            if gameboard.ReadPiece(x, y + i) == None:
                moves.append([x, y + i])
            else:
                break
        # adds a list of all empty spaces above piece, stopping at the first
        # occupied space
        for i in range(1, y + 1):
            if gameboard.ReadPiece(x, y - i) == None:
                moves.append([x, y - i])
            else:
                break
        if not piece.isKing():
            if [0, 0] in moves:
                moves.remove([0, 0])
            if [0, gameboard.boardsize() - 1] in moves:
                moves.remove([0, gameboard.boardsize() - 1])
            if [gameboard.boardsize() - 1, 0] in moves:
                moves.remove([gameboard.boardsize() - 1, 0])
            if [gameboard.boardsize() - 1, gameboard.boardsize() - 1] in moves:
                moves.remove([gameboard.boardsize() - 1, gameboard.boardsize() - 1])
    return moves

# kingEscape determines whether or not the king has escaped
#       gameboard : board
def kingEscape(gameboard):
    escaped = False
    if not gameboard.ReadPiece(0, 0) == None and gameboard.ReadPiece(0, 0).isKing():
        messagebox.showinfo("The King has escaped!", "He shall return with his army and lay waste to the pitiful resistance of his enemies!")
        escaped = True
    if not gameboard.ReadPiece(0, gameboard.boardsize() - 1) == None and gameboard.ReadPiece(0, gameboard.boardsize() - 1).isKing():
        messagebox.showinfo("The King has escaped!", "He shall return with his army and lay waste to the pitiful resistance of his enemies!")
        escaped = True
    if not gameboard.ReadPiece(gameboard.boardsize() - 1, 0) == None and gameboard.ReadPiece(gameboard.boardsize() - 1, 0).isKing():
        messagebox.showinfo("The King has escaped!", "He shall return with his army and lay waste to the pitiful resistance of his enemies!")
        escaped = True
    if not gameboard.ReadPiece(gameboard.boardsize() - 1, gameboard.boardsize() - 1) == None and gameboard.ReadPiece(gameboard.boardsize() - 1, gameboard.boardsize() - 1).isKing():
        messagebox.showinfo("The King has escaped!", "He shall return with his army and lay waste to the pitiful resistance of his enemies!")
        escaped = True
    return escaped

# Victory checks if the game is won by either side.
#       gameboard : board
def Victory(gameboard):
    gameWon = False
    # checks if white won the game, returns True if so
    if kingEscape(gameboard):
        gameWon = True
        return gameWon
    # goes through every piece on the board to remove the ones that have been
    # captured. If the king is capture, return True
    if captured(gameboard):
        gameWon = True
        return gameWon
    return gameWon

# ColourButtons makes it so all the buttons that correspond to black pieces
# are black, all the buttons that correspond to white pieces are grey
# and all the buttons that correspond to empty spaces are white
# and that the king is marked with a K
#       gameboard : board
#       buttonsArray : [Button]
def ColourButtons(gameboard, buttonsArray):
    for i in range(gameboard.boardsize()):
        for j in range(gameboard.boardsize()):
            if gameboard.ReadPiece(i, j) == None:
                buttonsArray[i][j].configure(bg = "white")
            elif gameboard.ReadPiece(i, j).isWhite():
                buttonsArray[i][j].configure(bg = "grey")
                if gameboard.ReadPiece(i, j).isKing():
                    buttonsArray[i][j].configure(text = "K")
            else:
                buttonsArray[i][j].configure(bg = "black")
                

# MovePiece moves the given piece from the location (from_x, from_y) to
# the location (to_x, to_y)
#       gameboard : board
#       piece : piece
#       from_x, from_y, to_x, to_y : INT
def MovePiece(gameboard, piece, from_x, from_y, to_x, to_y, buttonsArray, moves):
    gameboard.RemovePiece(from_x, from_y)
    gameboard.PlacePiece(to_x, to_y, piece.isWhite(), piece.isKing())
    buttonsArray[from_x][from_y].configure(command = lambda: Play(gameboard, buttonsArray, gameboard.ReadPiece(from_x, from_y), from_x, from_y))
    buttonsArray[to_x][to_y].configure(command = lambda: Play(gameboard, buttonsArray, gameboard.ReadPiece(to_x, to_y), to_x, to_y))
    # print(moves)
    for move in moves:
        #new_x and new_y are used because otherwise shit gets fucked
        buttonsArray[move[0]][move[1]].configure(command = lambda new_x = move[0], new_y = move[1]: Play(gameboard, buttonsArray, gameboard.ReadPiece(new_x, new_y), new_x, new_y))
    if piece.isKing():
        buttonsArray[from_x][from_y].configure(text = "")
    #checks if you have moved the piece into being captured
    captured(gameboard)
    #checks if you have captured the piece to the right of the piece
    if to_x < gameboard.boardsize() - 1:
        captured(gameboard)
    #checks if you have captured the piece to the left
    if to_x > 0:
        captured(gameboard)
    #checks if you have captured the piece above
    if to_y > 0:
        captured(gameboard)
    #checks if you have captured the piece below
    if to_y < gameboard.boardsize() - 1:
        captured(gameboard)
    ColourButtons(gameboard, buttonsArray)
    global WhiteTurn
    print("White Turn was", WhiteTurn)
    if WhiteTurn:
        WhiteTurn = False
    else:
        WhiteTurn = True
    print("White Turn is now", WhiteTurn)

    
# Play is a wrapper of availablemoves, MovePiece, Victory
def Play(gameboard, buttonsArray, piece, x, y):
    ColourButtons(gameboard, buttonsArray)
    #for when user clicks off a piece after having clicked another
    for i in range(gameboard.boardsize()):
        for j in range(gameboard.boardsize()):
            buttonsArray[i][j].configure(command= lambda coord_x = i, coord_y = j: Play(gameboard, buttonsArray, gameboard.ReadPiece(coord_x, coord_y), coord_x, coord_y))
    if piece == None:
        print("Please Select a valid piece")
        pass
    elif WhiteTurn and piece.isWhite():
        print("Piece x = ", x, " y = ", y, "has been selected")
        moves = availablemoves(piece, gameboard, x, y)
        for move in moves:
            buttonsArray[move[0]][move[1]].configure(bg = "green", command = lambda to_x = move[0], to_y = move[1]: MovePiece(gameboard, piece, x, y, to_x, to_y, buttonsArray, moves))
    elif not WhiteTurn and not piece.isWhite():
        print("Piece x = ", x, " y = ", y, "has been selected")
        moves = availablemoves(piece, gameboard, x, y)
        for move in moves:
            buttonsArray[move[0]][move[1]].configure(bg = "green", command = lambda to_x = move[0], to_y = move[1]: MovePiece(gameboard, piece, x, y, to_x, to_y, buttonsArray, moves))
    else:
        print("Please select a piece with the correct colour")
        pass
    Victory(gameboard)


Window = tk.Tk()
Game = board()
populateboard(Game)
WhiteTurn = True
buttons = []
for i in range(Game.boardsize()):
    buttonSubArray = []
    for j in range(Game.boardsize()):
        buttonSubArray.append(tk.Button(Window, width = 7, height = 3, text = "", command = lambda x = i, y = j: Play(Game, buttons, Game.ReadPiece(x, y), x, y)))
    buttons.append(buttonSubArray)

for i in range(Game.boardsize()):
    for j in range(Game.boardsize()):
       buttons[j][i].grid(row = i, column = j)
ColourButtons(Game, buttons)

Window.mainloop()



                  
        
