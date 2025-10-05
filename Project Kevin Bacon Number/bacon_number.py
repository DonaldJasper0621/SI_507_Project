import random
import collections

random.seed(17)


class BaconNumberCalculator:
    def __init__(self, fileName) -> None:
        self.adjList = {}
        self.generateAdjList(fileName)

    def generateAdjList(self, fileName) -> None:
        with open(fileName, "r", encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue

                parts = line.split("/")
                if len(parts) < 2:
                    continue

                movieTitle = parts[0]
                actorsInThisMovie = parts[1:]

                for actor in actorsInThisMovie:
                    actor = actor.strip()
                    if actor not in self.adjList:
                        self.adjList[actor] = {}

                for i in range(len(actorsInThisMovie)):
                    for j in range(i + 1, len(actorsInThisMovie)):
                        a1 = actorsInThisMovie[i].strip()
                        a2 = actorsInThisMovie[j].strip()

                        if a2 not in self.adjList[a1]:
                            self.adjList[a1][a2] = movieTitle
                        if a1 not in self.adjList[a2]:
                            self.adjList[a2][a1] = movieTitle

    def calcBaconNumber(self, startActor, endActor):
        if startActor not in self.adjList or endActor not in self.adjList:
            return [-1, []]

        if startActor == endActor:
            return [0, [startActor]]

        visited = set()
        queue = collections.deque()

        prev = {}

        visited.add(startActor)
        queue.append(startActor)
        prev[startActor] = (None, None)

        foundPath = False
        while queue:
            currentActor = queue.popleft()

            for neighborActor, movie in self.adjList[currentActor].items():
                if neighborActor not in visited:
                    visited.add(neighborActor)
                    prev[neighborActor] = (currentActor, movie)
                    queue.append(neighborActor)

                    if neighborActor == endActor:
                        foundPath = True
                        break
            if foundPath:
                break

        if not foundPath:
            return [-1, []]

        pathActorsAndMovies = []
        cur = endActor
        while cur is not None:
            par, movieUsed = prev[cur]
            if par is None:
                pathActorsAndMovies.append(cur)
                break
            else:
                pathActorsAndMovies.append(cur)
                pathActorsAndMovies.append(movieUsed)

                cur = par

        pathActorsAndMovies.reverse()

        distance = 0

        for i in range(len(pathActorsAndMovies)):
            if i % 2 == 0:
                pass
            else:
                distance += 1

        return [distance, pathActorsAndMovies]

    def calcAvgNumber(self, startActor, threshold):
        if startActor not in self.adjList:
            return float("inf")

        allActors = list(self.adjList.keys())
        if len(allActors) <= 1:
            return 0.0

        previousAvg = 0.0
        curDiff = float("inf")
        totalBNum = 0.0
        roundCount = 0

        while curDiff > threshold:
            roundCount += 1

            randActor = random.choice(allActors)

            if randActor == startActor:
                roundCount -= 1
                continue

            dist, _ = self.calcBaconNumber(startActor, randActor)

            if dist == -1 or dist == 0:
                roundCount -= 1
                continue

            oldAvg = previousAvg
            totalBNum += dist

            newAvg = totalBNum / roundCount

            curDiff = abs(newAvg - oldAvg)
            previousAvg = newAvg

        return previousAvg
