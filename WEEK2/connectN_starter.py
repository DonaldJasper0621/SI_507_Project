"""
############################## Homework ConnectN ##############################

% Student Name: <Your Name Here>

% Student Unique Name: <Your Unique Name Here>

% Lab Section 00X: <Your Lab Section>

% I worked with the following classmates: 

"""

from enum import Enum
from typing import Optional

'''
If there is any conflict between the doc string and the HW document,
please follow the instruction in the HW document.
Good Luck and have fun !
'''

class Notation(Enum):
    """
    Enumeration for representing different types of notations in the game.

    Attributes:
        EMPTY (int): Represents an empty cell on the board, default value 0.
        PLAYER1 (int): Represents a cell occupied by Player 1, default value 1.
        PLAYER2 (int): Represents a cell occupied by Player 2, default value 2.
    """
    EMPTY = 0
    PLAYER1 = 1
    PLAYER2 = 2


class Player:
    """
    Represents a player in the game.

    Attributes:
        __playerName (str): The name of the player.
        __playerNotation (Notation): The notation (symbol) used by the player on the board.
        __curScore (int): The current score of the player.

    Args:
        playerName (str): The name of the player.
        playerNotation (Notation): The notation (symbol) used by the player.
        curScore (int): The initial score of the player.
    """

    def __init__(self, playerName: str, playerNotation: Notation, curScore: int) -> None:
        self.__playerName = playerName
        self.__playerNotation = playerNotation
        self.__curScore = curScore

    def display(self) -> str:
        """
        Displays the player's details including name, notation, and current score.
        Also returns the same string for convenience.

        Returns:
            str: A string with player details.
        """
        info = (f"Player Name: {self.__playerName}, "
                f"Score: {self.__curScore}, "
                f"Notation: {self.__playerNotation}")
        print(info)
        return info

    def addScoreByOne(self) -> None:
        """
        Increments the player's score by one.
        """
        self.__curScore += 1

    def getScore(self) -> int:
        """
        Returns the current score of the player.

        Returns:
            int: The player's current score.
        """
        return self.__curScore

    def getName(self) -> str:
        """
        Returns the name of the player.

        Returns:
            str: The player's name.
        """
        return self.__playerName

    def getNotation(self) -> Notation:
        """
        Returns the notation used by the player.

        Returns:
            Notation: The notation of the player.
        """
        return self.__playerNotation


class Board:
    """
    Represents the game board.

    Attributes:
        __rowNum (int): Number of rows in the board.
        __colNum (int): Number of columns in the board.
        __grid (list): 2D list representing the game board.

    Args:
        rowNum (int): Number of rows in the board.
        colNum (int): Number of columns in the board.
    """

    def __init__(self, rowNum: int, colNum: int) -> None:
        self.__rowNum = rowNum
        self.__colNum = colNum
        # Initialize the grid
        self.__grid = [[Notation.EMPTY for _ in range(colNum)] for _ in range(rowNum)]

    def initGrid(self) -> None:
        """
        Initializes (or resets) the game board with empty cells.
        """
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                self.__grid[r][c] = Notation.EMPTY

    def getColNum(self) -> int:
        """
        Returns the number of columns in the board.

        Returns:
            int: The number of columns.
        """
        return self.__colNum

    def placeMark(self, colNum: int, mark: Notation) -> bool:
        """
        Attempts to place a mark on the board at the specified column.

        Args:
            colNum (int): The column number (0-indexed) where the mark is to be placed.
            mark (Notation): The mark to be placed on the board.

        Returns:
            bool: True if the mark was successfully placed, False otherwise.
        """
        # 1) Check if the provided colNum is valid
        if colNum < 0 or colNum >= self.__colNum:
            print("Invalid column number.")
            return False

        # 2) Check if the top cell is already occupied
        if self.__grid[0][colNum] != Notation.EMPTY:
            print("column is full")
            return False

        # 3) Validate the mark (should not be Notation.EMPTY)
        if mark == Notation.EMPTY:
            print("invalid marker")
            return False

        # 4) Place the mark from bottom to top
        for row in range(self.__rowNum - 1, -1, -1):
            if self.__grid[row][colNum] == Notation.EMPTY:
                self.__grid[row][colNum] = mark
                return True

        return False  # Should not reach here if logic is correct.

    def checkFull(self) -> bool:
        """
        Checks if the board is completely filled.

        Returns:
            bool: True if the board is full, False otherwise.
        """
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                if self.__grid[r][c] == Notation.EMPTY:
                    return False
        return True

    def display(self) -> None:
        """
        Displays the current state of the board.
        'O' for EMPTY, 'R' for PLAYER1, 'Y' for PLAYER2.
        """
        boardStr = ""
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                if self.__grid[r][c] == Notation.EMPTY:
                    boardStr += "O"
                elif self.__grid[r][c] == Notation.PLAYER1:
                    boardStr += "R"
                elif self.__grid[r][c] == Notation.PLAYER2:
                    boardStr += "Y"
            boardStr += "\n"
        print("Current Board is")
        print(boardStr, end="")

    def __checkWinHorizontal(self, target: int) -> Optional[Notation]:
        """
        Private method to check and return winner based on horizontal alignment.

        Args:
            target (int): Number of consecutive marks needed for a win.

        Returns:
            Optional[Notation]: The notation of the winner if found, otherwise None.
        """
        for r in range(self.__rowNum):
            consecutiveCount = 1
            for c in range(1, self.__colNum):
                prev = self.__grid[r][c - 1]
                curr = self.__grid[r][c]
                if curr != Notation.EMPTY and curr == prev:
                    consecutiveCount += 1
                    if consecutiveCount >= target:
                        return curr
                else:
                    consecutiveCount = 1
        return None

    def __checkWinVertical(self, target: int) -> Optional[Notation]:
        """
        Private method to check and return winner based on vertical alignment.

        Args:
            target (int): Number of consecutive marks needed for a win.

        Returns:
            Optional[Notation]: The notation of the winner if found, otherwise None.
        """
        for c in range(self.__colNum):
            consecutiveCount = 1
            for r in range(1, self.__rowNum):
                prev = self.__grid[r - 1][c]
                curr = self.__grid[r][c]
                if curr != Notation.EMPTY and curr == prev:
                    consecutiveCount += 1
                    if consecutiveCount >= target:
                        return curr
                else:
                    consecutiveCount = 1
        return None

    def __checkWinOneDiag(self, target: int, rowNum: int, colNum: int) -> Optional[Notation]:
        """
        Private helper to check a single descending diagonal starting at (rowNum, colNum).

        Args:
            target (int): Number of consecutive marks needed for a win.
            rowNum (int): Starting row.
            colNum (int): Starting column.

        Returns:
            Optional[Notation]: The notation of the winner if found, otherwise None.
        """
        startMark = self.__grid[rowNum][colNum]
        if startMark == Notation.EMPTY:
            return None

        count = 1
        r, c = rowNum, colNum
        while (r + 1 < self.__rowNum) and (c + 1 < self.__colNum):
            if self.__grid[r + 1][c + 1] == startMark:
                count += 1
                r += 1
                c += 1
                if count >= target:
                    return startMark
            else:
                break
        return None

    def __checkWinAntiOneDiag(self, target: int, rowNum: int, colNum: int) -> Optional[Notation]:
        """
        Private helper to check a single ascending diagonal starting at (rowNum, colNum).

        Args:
            target (int): Number of consecutive marks needed for a win.
            rowNum (int): Starting row.
            colNum (int): Starting column.

        Returns:
            Optional[Notation]: The notation of the winner if found, otherwise None.
        """
        startMark = self.__grid[rowNum][colNum]
        if startMark == Notation.EMPTY:
            return None

        count = 1
        r, c = rowNum, colNum
        while (r - 1 >= 0) and (c + 1 < self.__colNum):
            if self.__grid[r - 1][c + 1] == startMark:
                count += 1
                r -= 1
                c += 1
                if count >= target:
                    return startMark
            else:
                break
        return None

    def __checkWinDiagonal(self, target: int) -> Optional[Notation]:
        """
        Private method to check and return winner based on diagonal (both descending and ascending).

        Args:
            target (int): Number of consecutive marks needed for a win.

        Returns:
            Optional[Notation]: The notation of the winner if found, otherwise None.
        """
        # Check descending diagonals
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                diagCheck = self.__checkWinOneDiag(target, r, c)
                if diagCheck is not None:
                    return diagCheck

        # Check ascending diagonals
        for r in range(self.__rowNum):
            for c in range(self.__colNum):
                antiDiagCheck = self.__checkWinAntiOneDiag(target, r, c)
                if antiDiagCheck is not None:
                    return antiDiagCheck

        return None

    def checkWin(self, target: int) -> Optional[Notation]:
        """
        Checks if there is a winning condition on the board (horizontal, vertical, diagonal).

        Args:
            target (int): The number of consecutive marks needed for a win.

        Returns:
            Notation or None: The notation of the winning player, or None if there is no winner.
        """
        # 1) Check horizontal
        horizontalWin = self.__checkWinHorizontal(target)
        if horizontalWin is not None:
            return horizontalWin

        # 2) Check vertical
        verticalWin = self.__checkWinVertical(target)
        if verticalWin is not None:
            return verticalWin

        # 3) Check diagonal
        diagonalWin = self.__checkWinDiagonal(target)
        if diagonalWin is not None:
            return diagonalWin

        return None


class Game:
    """
    Represents the game logic and flow.

    Args:
        rowNum (int): Number of rows in the game board.
        colNum (int): Number of columns in the game board.
        connectN (int): Number of consecutive marks needed for a win.
        targetScore (int): The score a player needs to reach to win the game.
        playerName1 (str): Name of the first player.
        playerName2 (str): Name of the second player.
    """

    def __init__(self, rowNum: int, colNum: int, connectN: int,
                 targetScore: int, playerName1: str, playerName2: str) -> None:
        self.__board = Board(rowNum, colNum)
        self.__connectN = connectN
        self.__targetScore = targetScore
        player1 = Player(playerName1, Notation.PLAYER1, 0)
        player2 = Player(playerName2, Notation.PLAYER2, 0)
        self.__playerList = [player1, player2]
        self.__curPlayer = self.__playerList[0]  # Player1 goes first

    def __playBoard(self, curPlayer: Player) -> None:
        """
        Handles the process of a player making a move on the board.

        Args:
            curPlayer (Player): The current player who is making the move.
        """
        isPlaced = False
        while not isPlaced:
            colInput = input(f"{curPlayer.getName()}, enter a column number (0-indexed): ").strip()

            # Check if the input is a valid integer with no leading zeros (except "0").
            if not colInput.isdigit():
                print("Invalid input, not a valid integer.")
                continue
            if len(colInput) > 1 and colInput[0] == '0':
                print("Invalid input, leading zeros are not allowed.")
                continue

            colNum = int(colInput)
            # Check range
            if colNum < 0 or colNum >= self.__board.getColNum():
                print(f"Column out of range. Valid range is 0 to {self.__board.getColNum()-1}.")
                continue

            # Attempt to place mark
            mark = curPlayer.getNotation()
            if self.__board.placeMark(colNum, mark):
                isPlaced = True
            else:
                # placeMark will print the error reason
                pass

    def __changeTurn(self) -> None:
        """
        Switches the turn to the other player.
        """
        if self.__curPlayer == self.__playerList[0]:
            self.__curPlayer = self.__playerList[1]
        else:
            self.__curPlayer = self.__playerList[0]

    def playRound(self) -> None:
        """
        Plays a single round of the game.
        """
        print("\nStarting a new round ...")
        self.__board.initGrid()
        self.__curPlayer = self.__playerList[0]  # Player1 always starts

        curWinnerNotation = None
        while not curWinnerNotation:
            # Display player info and board
            self.__curPlayer.display()
            self.__board.display()

            # Player makes a move
            self.__playBoard(self.__curPlayer)

            # Check if there's a winner
            winner = self.__board.checkWin(self.__connectN)
            if winner is not None:
                curWinnerNotation = winner
                # Find which player is the winner
                if winner == self.__playerList[0].getNotation():
                    print(f"Winner this round: {self.__playerList[0].getName()}")
                    self.__playerList[0].addScoreByOne()
                else:
                    print(f"Winner this round: {self.__playerList[1].getName()}")
                    self.__playerList[1].addScoreByOne()

                # Display final board for this round
                self.__board.display()
                break

            # If board is full and no winner, it's a draw for this round
            if self.__board.checkFull():
                print("The board is full. No winner for this round.")
                self.__board.display()
                break

            # Switch turn if no winner
            self.__changeTurn()

    def play(self) -> None:
        """
        Starts and manages the game play until a player reaches the target score.
        """
        while (self.__playerList[0].getScore() < self.__targetScore and
               self.__playerList[1].getScore() < self.__targetScore):
            self.playRound()

        print("Game Over")
        self.__playerList[0].display()
        self.__playerList[1].display()


def main():
    """Main function to start the game."""
    game = Game(4, 4, 3, 2, 'P1', 'P2')  # Example configuration
    game.play()

if __name__ == "__main__":
    main()
