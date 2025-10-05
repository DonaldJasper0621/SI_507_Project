# you may use pandas only for IO reason
# Using it to do sort will impact your grade
# import pandas as pd
import csv
import random
import timeit

def timeFunc(method):
    """
    Define the main body of the decorator that decorates a method.
    Returns
    -------
    Callable
        A wrapper that defines the behavior of the decorated method
    """
    def wrapper(*args, **kwargs):
        """
        Define the behavior of the decorated method
        Parameters:
            Same as the parameters used in the methods to be decorated
        Returns:
            Same as the objects returned by the methods to be decorated
        """
        start = timeit.default_timer()
        result = method(*args, **kwargs)
        # record the time consumption of executing the method
        elapsed = timeit.default_timer() - start
        # send metadata to standard output
        print(f"Method: {method.__name__}")
        print(f"Result: {result}")
        print(f"Elapsed time of 10000 times: {elapsed * 10000} seconds")
        return result
    return wrapper

class MusicLibrary:
    def __init__(self):
        """
        Initialize the MusicLibrary object with default values.
        self.data: the collection of the music library.
        self.rows: the row number.
        self.cols: the col number.
        self.nameIndex: the index of the name in each element of self.data.
        self.albumIndex: the index of the album count in each element of self.data.
        self.trackIndex: the index of the track count in each element of self.data.
        """
        self.data = []
        self.rows = 0
        self.cols = 0
        self.nameIndex = 0
        self.albumIndex = 1
        self.trackIndex = 2  # Corrected to 2 based on file structure

    def readFile(self, fileName):
        """
        Read music data from a CSV file and store it in the self.data attribute.
        The self.rows and self.cols should be updated accordingly.
        The self.data should be in the form:
            [[name, albums count, track count], ...]
        Assumes the file is in the same directory as this code.
        Handles both cases where the CSV file may or may not contain a header.
        Also skips any empty rows.
        Parameters
        ----------
        fileName : str
            The file name of the CSV file to be read.
        """
        with open(fileName, mode="r", encoding="latin-1") as csvfile:
            reader = csv.reader(csvfile)
            # Read the first row to decide if it's a header or actual data
            try:
                first_row = next(reader)
            except StopIteration:
                return  # empty file

            # Check if first row is header by looking for "Artist Name"
            if first_row and "Artist Name" in first_row[0]:
                # It's a header; skip processing first row as data
                pass
            else:
                # Otherwise, treat it as data (if not empty)
                if first_row and any(first_row):
                    try:
                        name = first_row[0]
                        albums = int(first_row[1])
                        tracks = int(first_row[2])
                        self.data.append([name, albums, tracks])
                    except (ValueError, IndexError):
                        pass

            # Process remaining rows
            for row in reader:
                # Skip empty rows
                if not row or all(cell.strip() == "" for cell in row):
                    continue
                try:
                    name = row[0]
                    albums = int(row[1])
                    tracks = int(row[2])
                    self.data.append([name, albums, tracks])
                except (ValueError, IndexError):
                    # Skip rows that cannot be parsed properly
                    continue

        self.rows = len(self.data)
        self.cols = 3  # name, albums, tracks

    def printData(self):
        """
        Print the data stored in the library instance in a formatted manner.
        """
        print("Artist Name".ljust(30), "Albums".ljust(10), "Tracks")
        print("-" * 50)
        for row in self.data:
            print(str(row[0]).ljust(30), str(row[1]).ljust(10), row[2])
    
    def shuffleData(self):
        """
        Shuffle the data stored in the library.
        Uses random.shuffle from the random package.
        """
        random.shuffle(self.data)

    @timeFunc
    def binarySearch(self, key, keyIndex):
        """
        Perform a binary search on the data.
        Parameters
        ----------
        key : int or str
            The key to search for.
        keyIndex : int
            The column index to search in.
        Returns
        -------
        int
            The index of the row where the key is found, or -1 if not found.
        """
        low = 0
        high = len(self.data) - 1
        
        while low <= high:
            mid = (low + high) // 2
            mid_val = self.data[mid][keyIndex]
            if mid_val == key:
                return mid
            elif mid_val < key:
                low = mid + 1
            else:
                high = mid - 1
        return -1

    @timeFunc
    def seqSearch(self, key, keyIndex):
        """
        Perform a sequential search on the data.
        Parameters
        ----------
        key : int or str
            The key to search for.
        keyIndex : int
            The column index to search in.
        Returns
        -------
        int
            The index of the row where the key is found, or -1 if not found.
        """
        for index, row in enumerate(self.data):
            if row[keyIndex] == key:
                return index
        return -1

    @timeFunc
    def bubbleSort(self, keyIndex):
        """
        Sort the data using the bubble sort algorithm based on a specific column index.
        After sorting, self.data will be in sorted order.
        Parameters
        ----------
        keyIndex : int
            The column index to sort by.
        """
        n = len(self.data)
        for i in range(n):
            for j in range(0, n-i-1):
                if self.data[j][keyIndex] > self.data[j+1][keyIndex]:
                    self.data[j], self.data[j+1] = self.data[j+1], self.data[j]
        return "Bubble sort complete"

    def merge(self, L, R, keyIndex):
        """
        Merge two sorted sublists into a single sorted list.
        This is the helper function for merge sort.
        Parameters
        ----------
        L, R : list
            The left and right sublists to merge.
        keyIndex : int
            The column index to sort by.
        Returns
        -------
        list
            The merged and sorted list.
        """
        merged = []
        i = j = 0
        while i < len(L) and j < len(R):
            if L[i][keyIndex] <= R[j][keyIndex]:
                merged.append(L[i])
                i += 1
            else:
                merged.append(R[j])
                j += 1
        # Append remaining elements
        merged.extend(L[i:])
        merged.extend(R[j:])
        return merged

    @timeFunc
    def mergeSort(self, keyIndex):
        """
        Sort the data using the merge sort algorithm.
        After sorting, self.data will be in sorted order.
        Parameters
        ----------
        keyIndex : int
            The column index to sort by.
        """
        self.data = self._mergeSort(self.data, keyIndex)
        return "Merge sort complete"

    def _mergeSort(self, arr, keyIndex):
        """
        Helper function for merge sort.
        """
        if len(arr) <= 1:
            return arr
        mid = len(arr) // 2
        left = self._mergeSort(arr[:mid], keyIndex)
        right = self._mergeSort(arr[mid:], keyIndex)
        return self.merge(left, right, keyIndex)

    @timeFunc
    def quickSort(self, keyIndex):
        """
        Sort the data using the quick sort algorithm.
        After sorting, self.data will be in sorted order.
        Parameters
        ----------
        keyIndex : int
            The column index to sort by.
        """
        self._quickSort(self.data, 0, len(self.data) - 1, keyIndex)
        return "Quick sort complete"

    def _quickSort(self, arr, low, high, keyIndex):
        """
        Helper method for quick sort.
        """
        if low < high:
            pi = self._partition(arr, low, high, keyIndex)
            self._quickSort(arr, low, pi - 1, keyIndex)
            self._quickSort(arr, pi + 1, high, keyIndex)

    def _partition(self, arr, low, high, keyIndex):
        """
        Partition helper for quick sort.
        """
        pivot = arr[high][keyIndex]
        i = low - 1
        for j in range(low, high):
            if arr[j][keyIndex] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
        arr[i+1], arr[high] = arr[high], arr[i+1]
        return i + 1

    def comment(self):
        '''
        Based on the results from the run time of different functions,
        this method prints a paragraph discussing time complexity.
        '''
        comment_text = (
            "In this project, the analysis of time complexities shows that binary search, with its O(log n) "
            "performance, is significantly faster on large sorted data sets compared to sequential search, which "
            "operates at O(n). Bubble sort, which has a worst-case time complexity of O(n^2), is far less efficient "
            "than merge sort and quick sort, both of which have average complexities of O(n log n). Even though quick "
            "sort may degrade to O(n^2) in the worst case, its average performance makes it a practical choice. Merge "
            "sort guarantees O(n log n) performance and is stable, making it a reliable option when worst-case performance "
            "is a concern. This comparison highlights the importance of selecting an algorithm that best matches the "
            "expected data size and use-case scenario."
        )
        print(comment_text)

# create instance and call the following instance methods
# using decorator to decorate each instance method
def main():
    random.seed(42)
    myLibrary = MusicLibrary()
    filePath = 'music.csv'
    myLibrary.readFile(filePath)
    
    # Sort data by artist name (index 0) before searching
    myLibrary.data.sort(key=lambda data: data[myLibrary.nameIndex])
    
    # Search by artist name
    myLibrary.seqSearch(key="30 Seconds To Mars", keyIndex=myLibrary.nameIndex)
    myLibrary.binarySearch(key="30 Seconds To Mars", keyIndex=myLibrary.nameIndex)
    
    # Sort by track count (index 2) using different sorting algorithms
    idx = myLibrary.trackIndex
    myLibrary.shuffleData()
    myLibrary.bubbleSort(keyIndex=idx)
    myLibrary.shuffleData()
    myLibrary.quickSort(keyIndex=idx)
    myLibrary.shuffleData()
    myLibrary.mergeSort(keyIndex=idx)
    
    myLibrary.printData()
    myLibrary.comment()

if __name__ == "__main__":
    main()
