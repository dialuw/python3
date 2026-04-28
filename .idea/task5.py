class Movie:
    def __init__(self, title, rating):
        self.title = title
        self.rating = rating

    def is_recommended(self):
        if self.rating >= 8:
            return True
        else:
            return False

    def display_info(self):
        print(f"Title: {self.title}")
        print(f"Rating: {self.rating}")
        if self.is_recommended():
            print("Recommended")
        else:
            print("Not recommended")

my_movie = Movie("Inception", 8.5)
my_movie.display_info()
print(my_movie.is_recommended())