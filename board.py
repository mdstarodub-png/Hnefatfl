from pieces import piece
class board:
    def __init__(self):
        self.__board = [[None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None],
                  [None, None, None, None, None, None, None, None, None, None, None]]
        #size of board for easy math
        self.__size = 11

    def boardsize(self):
        return self.__size
    def returnboard(self):
        return self.__board
    # PlacePiece mutates board
    #       x : INT, 0 <= x <= self._size - 1
    #       y : INT, 0 <= y <= self._size - 1
    #       iswhite : BOOL
    #       isking : BOOL
    def PlacePiece(self, x, y, iswhite, isking):
        self.__board[y][x] = piece(iswhite, isking)
    def RemovePiece(self, x, y):
        self.__board[y][x] = None
    def ReadPiece(self, x, y):
        return self.__board[y][x]
