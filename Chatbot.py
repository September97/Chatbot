"""
Simple Movie Recommendation Chatbot
Demonstrates: Conditionals, Loops, Data Types, Data Structures, Control Statements
"""

# Data structures: Dictionary containing movie information
movie_database = {
    "action": ["The Dark Knight", "Mad Max: Fury Road", "John Wick", "Die Hard"],
    "comedy": ["Superbad", "The Grand Budapest Hotel", "Bridesmaids", "Knives Out"],
    "drama": ["The Shawshank Redemption", "Forrest Gump", "The Godfather", "Parasite"],
    "sci-fi": ["Inception", "Interstellar", "The Matrix", "Blade Runner 2049"],
    "horror": ["The Conjuring", "Get Out", "A Quiet Place", "Hereditary"]
}

# List to store favorite movies
user_favorites = []

# Dictionary to track conversation state
user_data = {
    "name": "",
    "interactions": 0
}

def greet_user():
    """Function to greet the user"""
    print("\n" + "="*50)
    print("🎬 Welcome to MovieBot - Your Personal Movie Guide! 🎬")
    print("="*50)
    
    # Get user's name (String data type)
    name = input("\nWhat's your name? ")
    user_data["name"] = name
    print(f"\nHello, {name}! Nice to meet you!")

def show_menu():
    """Display the main menu options"""
    print("\n" + "-"*50)
    print("What would you like to do?")
    print("1. Get movie recommendations")
    print("2. Add a movie to your favorites")
    print("3. View your favorite movies")
    print("4. Get random movie suggestion")
    print("5. Search for a genre")
    print("6. Exit")
    print("-"*50)

def get_recommendations():
    """Get movie recommendations based on genre"""
    print("\nAvailable genres:")
    
    # Loop through dictionary keys
    for i, genre in enumerate(movie_database.keys(), 1):
        print(f"{i}. {genre.capitalize()}")
    
    genre_choice = input("\nEnter a genre: ").lower()
    
    # Conditional statement to check if genre exists
    if genre_choice in movie_database:
        print(f"\n🎥 Top {genre_choice.capitalize()} movies:")
        
        # Loop through movies in the selected genre
        for i, movie in enumerate(movie_database[genre_choice], 1):
            print(f"   {i}. {movie}")
    else:
        print("❌ Sorry, that genre is not available.")

def add_to_favorites():
    """Add a movie to user's favorites list"""
    movie = input("\nEnter the movie name to add to favorites: ")
    
    # Conditional to check if movie is already in favorites
    if movie in user_favorites:
        print(f"'{movie}' is already in your favorites!")
    else:
        user_favorites.append(movie) 
        print(f"✅ '{movie}' has been added to your favorites!")

def view_favorites():
    """Display user's favorite movies"""
    # Conditional to check if list is empty
    if len(user_favorites) == 0:
        print("\n📭 You haven't added any favorites yet!")
    else:
        print(f"\n⭐ {user_data['name']}'s Favorite Movies:")
        
        # Loop with enumerate to show numbered list
        for i, movie in enumerate(user_favorites, 1):
            print(f"   {i}. {movie}")
        
        print(f"\nTotal favorites: {len(user_favorites)}")

def random_suggestion():
    """Suggest a random movie from random genre"""
    import random
    
    # Get random genre and random movie
    random_genre = random.choice(list(movie_database.keys()))
    random_movie = random.choice(movie_database[random_genre])
    
    print(f"\n🎲 Random Suggestion:")
    print(f"   Genre: {random_genre.capitalize()}")
    print(f"   Movie: {random_movie}")

def search_genre():
    """Search for movies containing specific keywords"""
    keyword = input("\nEnter a search keyword: ").lower()
    found_movies = []
    
    # Nested loops to search through all movies
    for genre, movies in movie_database.items():
        for movie in movies:
            # Conditional to check if keyword is in movie name
            if keyword in movie.lower():
                found_movies.append((genre, movie))
    
    # Conditional to check search results
    if found_movies:
        print(f"\n🔍 Found {len(found_movies)} movie(s) matching '{keyword}':")
        for genre, movie in found_movies:
            print(f"   - {movie} ({genre.capitalize()})")
    else:
        print(f"❌ No movies found matching '{keyword}'.")

def main():
    """Main function to run the chatbot"""
    greet_user()
    
    # Main loop 
    while True:
        show_menu()
        
        # Get user choice 
        choice = input("\nEnter your choice (1-6): ")
        
        # Increment interaction counter
        user_data["interactions"] += 1
        
        # Multiple conditional statements 
        if choice == "1":
            get_recommendations()
        elif choice == "2":
            add_to_favorites()
        elif choice == "3":
            view_favorites()
        elif choice == "4":
            random_suggestion()
        elif choice == "5":
            search_genre()
        elif choice == "6":
            # Exit condition 
            print(f"\n👋 Thanks for using MovieBot, {user_data['name']}!")
            print(f"You made {user_data['interactions']} interactions today.")
            print("Happy watching! 🍿\n")
            break
        else:
            print("\n❌ Invalid choice! Please enter a number between 1 and 6.")
        
        # Control statement to pause before showing menu again
        input("\nPress Enter to continue...")

# Entry point of the program
if __name__ == "__main__":
    main()