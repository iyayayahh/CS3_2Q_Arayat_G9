class Watchlist:
    def __init__(self):
        self.movies = []

    def add(self, movie):
        self.movies.append(movie)
        print(f"'{movie.title}' has been added to the watchlist!")

    def getBy(self, title):
        for movie in self.movies:
            if movie.title.lower() == title.lower():
                return movie
        return None

    def getAll(self):
        return self.movies

    def removeBy(self, title):
        for movie in self.movies:
            if movie.title.lower() == title.lower():
                self.movies.remove(movie)
                return True
        return False

    def count(self):
        return len(self.movies)
t
