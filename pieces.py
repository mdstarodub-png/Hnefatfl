class piece:
    def __init__(self, isWhite, isKing):
        self.__iswhite = isWhite
        self.__isking = isKing

    def isKing(self):
        return self.__isking
    def isWhite(self):
        return self.__iswhite
