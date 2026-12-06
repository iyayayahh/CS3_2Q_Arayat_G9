# core file for movies/series

class Movie:
    watched = False
    def __init__(self, name: str, year_of_release: int, phase: int, saga: int, watchtime: int, relevance: str):
        self.title = name
        self.year_of_release = year_of_release
        self.phase = phase
        self.saga = saga
        self.watchtime = watchtime
        self.relevance = relevance
    def __str__(self):
        sagaNames = [
            "Non-MCU",
            "The Infinity Saga",
            "The Multiverse Saga"
        ]
        return f"""\"{self.title}\" ({self.year_of_release})
Phase {self.phase} - {sagaNames[self.saga]}
Relevancy: {self.relevance}
Watchtime: {self.watchtime} minutes; Watched: {self.watched}
        """

test = Movie("Iron Man", 2008, 1, 1, 126, "Introduction of the MCU. Introduces Iron Man, a legend of the universe.")
print(test)