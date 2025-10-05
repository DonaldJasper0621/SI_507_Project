class Media:
    """
    Base Media class.
    - info() => "<title> by <artist> (<releaseDate>)"
    - length() => 0
    - play() => prints exactly info(), with a newline
    """

    def __init__(
        self,
        title="No Title",
        artist="No Artist",
        releaseDate="No Release Date",
        url="No URL",
    ):
        self.title = title
        self.artist = artist
        self.releaseDate = releaseDate
        self.url = url

    def info(self) -> str:
        return f"{self.title} by {self.artist} ({self.releaseDate})"

    def length(self) -> int:
        return 0

    def play(self) -> None:
        # Must match EXACT test output for plain Media: just the info
        print(self.info())


class Track(Media):
    """
    For the track test:
      - info() => "<title> by <artist> - <album> (<releaseDate>) [<genre>]"
      - length() => store 'duration' in seconds
      - play() => info() + " length: X sec"
    """

    def __init__(
        self,
        title="No Title",
        artist="No Artist",
        releaseDate="No Release Date",
        url="No URL",
        album="Album Name",
        genre="Genre",
        duration=0,
    ):
        super().__init__(title, artist, releaseDate, url)
        self.album = album
        self.genre = genre
        # The test wants 300,000 ms -> 300 seconds
        self.duration = duration // 1000

    def info(self) -> str:
        # "Track Title by Artist Name - Album Name (2024-01-01) [Genre]"
        return f"{self.title} by {self.artist} - {self.album} ({self.releaseDate}) [{self.genre}]"

    def length(self) -> int:
        # Return seconds
        return self.duration

    def play(self) -> None:
        # The test expects, e.g.:
        # "Track Title by Artist Name - Album Name (2024-01-01) [Genre] length: 300 sec\n"
        print(f"{self.info()} length: {self.length()} sec")


class Movie(Media):
    """
    For the movie test:
      - info() => "<title> by <artist> (<releaseDate>) [<rating>]"
      - length() => store 'movieLength' in minutes
      - play() => info() + " length: X mins"
    """

    def __init__(
        self,
        title="No Title",
        artist="No Artist",
        releaseDate="No Release Date",
        url="No URL",
        rating="Unrated",
        movieLength=0,
    ):
        super().__init__(title, artist, releaseDate, url)
        self.rating = rating
        # e.g. 300,000 ms => 300 sec => 5 min
        self.movieLength = movieLength // 60000

    def info(self) -> str:
        # "Track Title by Artist Name (2024-01-01) [A+]"
        return f"{self.title} by {self.artist} ({self.releaseDate}) [{self.rating}]"

    def length(self) -> int:
        return self.movieLength

    def play(self) -> None:
        # The test expects, e.g.:
        # "Track Title by Artist Name (2024-01-01) [A+] length: 5 mins\n"
        print(f"{self.info()} length: {self.length()} mins")
