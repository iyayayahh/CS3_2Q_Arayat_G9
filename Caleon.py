# core file for movies/series

class Movie:
    watched = False
    def __init__(self, name: str, year_of_release: int, phase: int, saga: int, relevance: str):
        self.title = name
        self.year_of_release = year_of_release
        self.phase = phase
        self.saga = saga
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
Watched: {self.watched}
"""
