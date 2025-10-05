from enum import Enum


class Notation(Enum):
    EMPTY = 0
    PLAYER1 = 1
    PLAYER2 = 2


class Player:
    def __init__(self, playerName, playerNotation, curScore):
        self.__playerName = playerName
        self.__playerNotation = playerNotation
        self.__curScore = curScore

    def display(self):
        info = f"Player Name: {self.__playerName}, Score: {self.__curScore}, Notation: {self.__playerNotation}"
        print(info)
        return info

    def addScoreByOne(self):
        self.__curScore += 1

    def getScore(self):
        return self.__curScore

    def getName(self):
        return self.__playerName

    def getNotation(self):
        return self.__playerNotation


class Board:
    def __init__(self, rowNum, colNum):
        self.__rowNum = rowNum
        self.__colNum = colNum
        self.__grid = [[Notation.EMPTY for _ in range(colNum)] for _ in range(rowNum)]

    def initGrid(self):
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                self.__grid[r][c] = Notation.EMPTY

    def getColNum(self):
        return self.__colNum

    def placeMark(self, colNum, mark):
        if colNum < 0 or colNum >= self.__colNum:
            print("Invalid column number.")
            return False
        if self.__grid[0][colNum] != Notation.EMPTY:
            print("column is full")
            return False
        if mark == Notation.EMPTY:
            print("invalid marker")
            return False
        for row in range(self.__rowNum - 1, -1, -1):
            if self.__grid[row][colNum] == Notation.EMPTY:
                self.__grid[row][colNum] = mark
                return True
        return False

    def checkFull(self):
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                if self.__grid[r][c] == Notation.EMPTY:
                    return False
        return True

    def display(self):
        print("Current Board is:")
        boardStr = ""
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                if self.__grid[r][c] == Notation.EMPTY:
                    boardStr += "O"
                elif self.__grid[r][c] == Notation.PLAYER1:
                    boardStr += "R"
                else:
                    boardStr += "Y"
            boardStr += "\n"
        print(boardStr)

    def __checkWinHorizontal(self, target):
        for r in range(self.__rowNum):
            consecutive = 1
            for c in range(1, self.__colNum):
                current = self.__grid[r][c]
                prev = self.__grid[r][c - 1]
                if current != Notation.EMPTY and current == prev:
                    consecutive += 1
                else:
                    consecutive = 1
                if consecutive >= target and current != Notation.EMPTY:
                    return current
        return None

    def __checkWinVertical(self, target):
        for c in range(self.__colNum):
            consecutive = 1
            for r in range(1, self.__rowNum):
                current = self.__grid[r][c]
                prev = self.__grid[r - 1][c]
                if current != Notation.EMPTY and current == prev:
                    consecutive += 1
                else:
                    consecutive = 1
                if consecutive >= target and current != Notation.EMPTY:
                    return current
        return None

    def __checkWinOneDiag(self, target, startRow, startCol):
        count = 1
        mark = self.__grid[startRow][startCol]
        if mark == Notation.EMPTY:
            return None
        r, c = startRow, startCol
        while True:
            nr = r + 1
            nc = c + 1
            if (
                nr < self.__rowNum
                and nc < self.__colNum
                and self.__grid[nr][nc] == mark
            ):
                count += 1
                r, c = nr, nc
                if count >= target:
                    return mark
            else:
                break
        return None

    def __checkWinAntiOneDiag(self, target, startRow, startCol):
        count = 1
        mark = self.__grid[startRow][startCol]
        if mark == Notation.EMPTY:
            return None
        r, c = startRow, startCol
        while True:
            nr = r - 1
            nc = c + 1
            if nr >= 0 and nc < self.__colNum and self.__grid[nr][nc] == mark:
                count += 1
                r, c = nr, nc
                if count >= target:
                    return mark
            else:
                break
        return None

    def __checkWinDiagonal(self, target):
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                found = self.__checkWinOneDiag(target, r, c)
                if found:
                    return found
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                found = self.__checkWinAntiOneDiag(target, r, c)
                if found:
                    return found
        return None

    def checkWin(self, target):
        winner = self.__checkWinHorizontal(target)
        if winner:
            return winner
        winner = self.__checkWinVertical(target)
        if winner:
            return winner
        winner = self.__checkWinDiagonal(target)
        if winner:
            return winner
        return None


class Game:
    def __init__(self, rowNum, colNum, connectN, targetScore, playerName1, playerName2):
        self.__board = Board(rowNum, colNum)
        self.__connectN = connectN
        self.__targetScore = targetScore
        p1 = Player(playerName1, Notation.PLAYER1, 0)
        p2 = Player(playerName2, Notation.PLAYER2, 0)
        self.__playerList = [p1, p2]
        self.__curPlayer = self.__playerList[0]

    def __playBoard(self, curPlayer):
        isPlaced = False
        while not isPlaced:
            user_input = input(
                f"{curPlayer.getName()}, please enter a column number (0 to {self.__board.getColNum() - 1}): "
            )
            if not user_input.isdigit():
                print("Invalid input. Please enter a valid integer with no letters.")
                continue
            if len(user_input) > 1 and user_input[0] == "0":
                print("Invalid input. Leading zeros not allowed.")
                continue
            col = int(user_input)
            if col < 0 or col >= self.__board.getColNum():
                print("Column index out of range.")
                continue
            if self.__board.placeMark(col, curPlayer.getNotation()):
                isPlaced = True

    def __changeTurn(self):
        if self.__curPlayer == self.__playerList[0]:
            self.__curPlayer = self.__playerList[1]
        else:
            self.__curPlayer = self.__playerList[0]

    def playRound(self):
        self.__board.initGrid()
        self.__curPlayer = self.__playerList[0]
        print("Starting a new round...")
        curWinnerNotation = None
        while not curWinnerNotation:
            self.__curPlayer.display()
            self.__board.display()
            self.__playBoard(self.__curPlayer)
            winner = self.__board.checkWin(self.__connectN)
            if winner:
                curWinnerNotation = winner
                if winner == self.__playerList[0].getNotation():
                    print(f"{self.__playerList[0].getName()} wins this round!")
                    self.__playerList[0].addScoreByOne()
                else:
                    print(f"{self.__playerList[1].getName()} wins this round!")
                    self.__playerList[1].addScoreByOne()
                self.__board.display()
                break
            if self.__board.checkFull():
                print("The board is full. No winner for this round.")
                self.__board.display()
                break
            self.__changeTurn()

    def play(self):
        while (
            self.__playerList[0].getScore() < self.__targetScore
            and self.__playerList[1].getScore() < self.__targetScore
        ):
            self.playRound()
        print("Game Over!")
        self.__playerList[0].display()
        self.__playerList[1].display()


def main():
    game = Game(4, 4, 3, 2, "P1", "P2")
    game.play()


if __name__ == "__main__":
    main()
