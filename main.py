from Caleon import Movie
from Peñola import Watchlist

def main():
  watchlist = Watchlist()
  
  while True: 
    print ("\n=== Avengers: Doomsday Movie Watchlist ===")
    print ("1. Add Movie")
    print("2. Get Movie by Title")
    print("3. Get All Movies")
    print("4. Remove Movie by Title")
    print("5. Count Movies")
    print("6. Exit")

    choice = input("Choose an option (1-6): ").strip()

    if choice == "1":
            name = input("Movie Title: ").strip()
            try:
                year_of_release = int(input("Year of Release: ").strip())
                phase = int(input("Phase (number): ").strip())
                saga = int(input("Saga (0 = Non-MCU, 1 = Infinity Saga, 2 = Multiverse Saga): ").strip())
            except ValueError:
                print("Year, phase, and saga must be whole numbers. Please try again.")
                continue

            relevance = input("Key Event/s: ").strip()
            movie = Movie(name, year_of_release, phase, saga, relevance)
            watchlist.add(movie)

    elif choice == "2":
      title = input ("Enter movie to search: ").strip()
      found = watchlist.getBy(title)
      if found: 
        print (found)
      else: 
        print (f"No movie found with title: {title}")

    elif choice == "3":
      movies = watchlist.getAll()
      if not movies: 
        print ("Watchlist is empty. Please input movies and try again.")
      else: 
        for movie in movies: 
          print (movie)

    elif choice == "4":
      title = input("Enter movie title to remove: ").strip()
      if watchlist.removeBy(title):
        print (f"Removed {title} successfully.")
      else: 
        print (f"Could not find {title}.") 

    elif choice == "5": 
      print ("Total movies:", watchlist.count())

    elif choice == "6":
      print ("Exiting. Thank you for using Avengers: Doomsday Movie Watchlist. See you in the cinema!")
      print ("𝘿𝙤𝙤𝙢 𝙞𝙨 𝙣𝙤 𝙢𝙖𝙣'𝙨 𝙨𝙚𝙘𝙤𝙣𝙙 𝙘𝙝𝙤𝙞𝙘𝙚")

      break

    else: 
      print ("Invalid choice. Please pick a number from 1-6 only.")

if __name__ == "__main__":
  main()
      

