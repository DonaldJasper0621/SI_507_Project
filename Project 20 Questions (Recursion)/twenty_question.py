class TwentyQuestions:
    def __init__(self):
        self.smallTree = (
            "Is it bigger than a breadbox?",
            ("an elephant", None, None),
            ("a mouse", None, None),
        )
        self.mediumTree = (
            "Is it bigger than a breadbox?",
            ("Is it gray?", ("an elephant", None, None), ("a tiger", None, None)),
            ("a mouse", None, None),
        )
        self.currentTree = self.smallTree  # Default tree

    def inputChecker(self, userIn: str) -> bool:
        userIn = userIn.lower().strip()
        return userIn in ["y", "yes", "yup", "sure"]

    def checkIfLeaf(self, curNode) -> bool:
        _, left, right = curNode
        return (left is None) and (right is None)

    def simplePlay(self, curNode) -> bool:
        if self.checkIfLeaf(curNode):
            # It's a leaf, so ask if it's the correct guess
            guess = curNode[0]
            userIn = input(f"Is it {guess}? ")
            if self.inputChecker(userIn):
                print("I got it!")
                return True
            else:
                print("Drats!")
                return False
        else:
            # It's an internal node
            question, yesBranch, noBranch = curNode
            userIn = input(question + " ")
            if self.inputChecker(userIn):
                # Recursively follow the "Yes" branch
                return self.simplePlay(yesBranch)
            else:
                # Recursively follow the "No" branch
                return self.simplePlay(noBranch)

    def createNode(
        self, userQuestion: str, userAnswer: str, isCorrectForQues: bool, curNode: tuple
    ) -> tuple:
        if isCorrectForQues:
            return (
                userQuestion,
                (userAnswer, None, None),  # yes branch
                curNode,  # no branch
            )
        else:
            return (
                userQuestion,
                curNode,  # yes branch
                (userAnswer, None, None),  # no branch
            )

    def playLeaf(self, curNode) -> tuple:
        guess = curNode[0]
        userIn = input(f"Is it {guess}? ")
        if self.inputChecker(userIn):
            print("I got it!")
            return curNode  # Guess was correct
        else:
            print("Drats! What was it?")
            userAnswer = input(">>> ")
            print(
                f"What's a question that distinguishes between a '{userAnswer}' and '{guess}'?"
            )
            userQuestion = input(">>> ")
            print(f"And what's the answer for a '{userAnswer}'? (yes/no)")
            userAnswerForQ = input(">>> ")
            isCorrectForQues = self.inputChecker(userAnswerForQ)

            # Build a new internal node with that question
            newNode = self.createNode(
                userQuestion, userAnswer, isCorrectForQues, curNode
            )
            return newNode

    def play(self, curNode) -> tuple:
        if self.checkIfLeaf(curNode):
            # It's a leaf, handle the guess:
            return self.playLeaf(curNode)
        else:
            # It's an internal node
            question, yesBranch, noBranch = curNode
            userIn = input(question + " ")
            if self.inputChecker(userIn):
                # Recursively update the yes branch
                newYesBranch = self.play(yesBranch)
                return (question, newYesBranch, noBranch)
            else:
                # Recursively update the no branch
                newNoBranch = self.play(noBranch)
                return (question, yesBranch, newNoBranch)

    def playRound(self) -> None:
        self.currentTree = self.play(self.currentTree)

    def saveTree(self, node, treeFile) -> None:
        if self.checkIfLeaf(node):
            # It's a leaf
            print("Leaf", file=treeFile)
            print(node[0], file=treeFile)
        else:
            # It's an internal node
            print("Internal node", file=treeFile)
            print(node[0], file=treeFile)
            self.saveTree(node[1], treeFile)
            self.saveTree(node[2], treeFile)

    def saveGame(self, treeFileName) -> None:
        with open(treeFileName, "w") as f:
            self.saveTree(self.currentTree, f)

    def loadTree(self, treeFile) -> tuple:
        line = treeFile.readline()
        if not line:
            # If there's no more data, return None
            return None

        line = line.strip()
        if line == "Leaf":
            # Next line is the guess
            guess = treeFile.readline().strip()
            return (guess, None, None)
        elif line == "Internal node":
            # Next line is the question
            question = treeFile.readline().strip()
            leftSub = self.loadTree(treeFile)
            rightSub = self.loadTree(treeFile)
            return (question, leftSub, rightSub)
        else:
            # In a well-formed file, this shouldn't happen
            return None

    def loadGame(self, treeFileName) -> None:
        with open(treeFileName, "r") as f:
            self.currentTree = self.loadTree(f)

    def printTree(self):
        self._printTree(tree=self.currentTree)

    def _printTree(self, tree, prefix="", bend="", answer=""):
        text, left, right = tree
        if left is None and right is None:
            print(f"{prefix}{bend}{answer}It is {text}")
        else:
            print(f"{prefix}{bend}{answer}{text}")
            if bend == "+-":
                prefix = prefix + "| "
            elif bend == "`-":
                prefix = prefix + "  "
            self._printTree(left, prefix, "+-", "Yes: ")
            self._printTree(right, prefix, "`-", "No:  ")


def main():
    game = TwentyQuestions()

    print("Welcome to 20 Questions!")
    loadAns = input("Would you like to load a tree from a file? (yes/no) ")
    if game.inputChecker(loadAns):
        fileName = input("What's the name of the file? ")
        game.loadGame(fileName)

    while True:
        game.playRound()  # Play one full round
        again = input("Would you like to play again? (yes/no) ")
        if not game.inputChecker(again):
            break

    saveAns = input("Would you like to save this tree for later? (yes/no) ")
    if game.inputChecker(saveAns):
        fileName = input("Please enter a file name: ")
        game.saveGame(fileName)
        print("Thank you! The file has been saved.")
    print("Bye!")


if __name__ == "__main__":
    main()
