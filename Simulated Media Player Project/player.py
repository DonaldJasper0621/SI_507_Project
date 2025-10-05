import json
from linked_list import LinkedList, Node
from media import Media, Track, Movie


class Player:
    """
    A media player class that manages a playlist of media.
    Uses a doubly linked list (LinkedList) and maintains a current pointer.
    """

    def __init__(self):
        # Create an empty LinkedList
        self.playlist = LinkedList()
        # currentMediaNode is a pointer to a Node in self.playlist (or None)
        self.currentMediaNode = None

    def addMedia(self, media) -> None:
        """
        Append 'media' to the playlist (end).
        If this is the first media added, set currentMediaNode to it.
        """
        self.playlist.append(media)
        if self.playlist.getSize() == 1:
            self.currentMediaNode = self.playlist.dummyHead.next

    def removeMedia(self, index) -> bool:
        """
        Remove the media at 'index' (0-based) from the playlist.
        Return True if success, False if out of range.
        If we removed the currentMediaNode, shift currentMediaNode to the next node if it exists,
        otherwise set currentMediaNode to None.
        """
        size = self.playlist.getSize()
        if index < 0 or index >= size:
            return False

        # find the node at 'index'
        node_to_remove = self._getNodeByIndex(index)
        was_current = node_to_remove == self.currentMediaNode

        # use linked list to remove
        success = self.playlist.deleteAtIndex(index)
        if not success:
            return False

        if was_current:
            # after deletion, check if there's a node at the same index
            if index < self.playlist.getSize():
                self.currentMediaNode = self._getNodeByIndex(index)
            else:
                # that was the last node
                self.currentMediaNode = None

        return True

    def next(self) -> bool:
        """
        Move currentMediaNode to the next node if possible.
        Return True if we successfully moved, False if we cannot (or if current is None).
        """
        if not self.currentMediaNode:
            return False
        nxt = self.currentMediaNode.next
        if nxt == self.playlist.dummyTail:
            return False
        self.currentMediaNode = nxt
        return True

    def prev(self) -> bool:
        """
        Move currentMediaNode to the previous node if possible.
        Return True if we successfully moved, False if we cannot (or if current is None).
        """
        if not self.currentMediaNode:
            return False
        prv = self.currentMediaNode.prev
        if prv == self.playlist.dummyHead:
            return False
        self.currentMediaNode = prv
        return True

    def resetCurrentMediaNode(self) -> bool:
        """
        Reset currentMediaNode to the first real node (dummyHead.next).
        Return True if there's at least one media, otherwise False.
        """
        if self.playlist.getSize() == 0:
            return False
        self.currentMediaNode = self.playlist.dummyHead.next
        return True

    def play(self) -> None:
        """
        Call the .play() method on the current media's data.
        If currentMediaNode or its data is None, print "The current media is empty."
        """
        if not self.currentMediaNode or not self.currentMediaNode.data:
            print("The current media is empty.")
        else:
            self.currentMediaNode.data.play()

    def playForward(self) -> None:
        """
        Play (print) each item from the front to the back of the playlist in order.
        If empty, print "Playlist is empty."
        """
        if self.playlist.getSize() == 0:
            print("Playlist is empty.")
            return
        node = self.playlist.dummyHead.next
        while node != self.playlist.dummyTail:
            node.data.play()
            node = node.next

    def playBackward(self) -> None:
        """
        Play (print) each item from the back to the front.
        If empty, print "Playlist is empty."
        """
        if self.playlist.getSize() == 0:
            print("Playlist is empty.")
            return
        node = self.playlist.dummyTail.prev
        while node != self.playlist.dummyHead:
            node.data.play()
            node = node.prev

    def loadFromJson(self, fileName) -> None:
        """
        Read JSON from fileName. For each item:
          - If "movie" in kind => create Movie(...)
          - elif "track" or "song" in kind => create Track(...)
          - otherwise => create Media(...)
        Then append to playlist via addMedia().
        If there's a valid node, currentMediaNode should be set to the first node after loading
        (but addMedia already handles that if the playlist was empty).
        """
        with open(fileName, "r") as f:
            data_list = json.load(f)

        for item in data_list:
            kind = item.get("kind", "").lower()

            # Extract fields
            title = (
                item.get("title")
                or item.get("trackName")
                or item.get("collectionName")
                or "No Title"
            )
            artist = (
                item.get("artist")
                or item.get("artistName")
                or item.get("collectionArtistName")
                or "No Artist"
            )
            releaseDate = item.get("releaseDate") or "No Release Date"
            url = (
                item.get("url")
                or item.get("trackViewUrl")
                or item.get("collectionViewUrl")
                or "No URL"
            )

            if "movie" in kind:
                rating = (
                    item.get("rating") or item.get("contentAdvisoryRating") or "Unrated"
                )
                movieLength = (
                    item.get("movieLength") or item.get("trackTimeMillis") or 0
                )
                new_obj = Movie(
                    title=title,
                    artist=artist,
                    releaseDate=releaseDate,
                    url=url,
                    rating=rating,
                    movieLength=movieLength,
                )
            elif "track" in kind or "song" in kind:
                album = item.get("album") or item.get("collectionName") or "Album Name"
                genre = item.get("genre") or item.get("primaryGenreName") or "Genre"
                duration = item.get("duration") or item.get("trackTimeMillis") or 0
                new_obj = Track(
                    title=title,
                    artist=artist,
                    releaseDate=releaseDate,
                    url=url,
                    album=album,
                    genre=genre,
                    duration=duration,
                )
            else:
                # Plain Media
                new_obj = Media(
                    title=title, artist=artist, releaseDate=releaseDate, url=url
                )

            self.addMedia(new_obj)

    # Helper to retrieve a Node by index (0-based)
    def _getNodeByIndex(self, index: int) -> Node:
        cur = self.playlist.dummyHead.next
        for _ in range(index):
            cur = cur.next
        return cur
