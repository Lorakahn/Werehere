movie_list = []
for i in range(3):
    movie = input("Enter the name of your favorite movie: ")
    movie_list.append(movie)
print("Your favorite movies are:")
for movie in movie_list:
    print(movie)
print("The first movie you entered is:", movie_list[0])
print("The number of movies you entered is:", len(movie_list))