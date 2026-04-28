class Song:
    def __init__(self, title, duration):
        self.title = title
        self.duration = duration

    def __str__(self):
        return f"{self.title} ({self.duration} min)"

class Playlist:
    def __init__(self):
        self.songs = []

    def add_song(self, song):
        self.songs.append(song)
        print(f"Added song: {song.title}")

    def total_duration(self):
        total = 0
        for song in self.songs:
            total += song.duration
        return total

    def longest_song(self):
        if not self.songs:
            return None
        longest = max(self.songs, key=lambda song: song.duration)
        return longest

    def show_playlist(self):
        if not self.songs:
            print("Playlist is empty")
            return

        print("\n=== My Playlist ===")
        for i, song in enumerate(self.songs, 1):
            print(f"{i}. {song}")

        print(f"\nTotal duration: {self.total_duration()} minutes")

        longest = self.longest_song()
        if longest:
            print(f"Longest song: {longest}")

song1 = Song("Bohemian Rhapsody", 5.5)
song2 = Song("Imagine", 3.0)
song3 = Song("Stairway to Heaven", 8.0)

my_playlist = Playlist()

my_playlist.add_song(song1)
my_playlist.add_song(song2)
my_playlist.add_song(song3)

my_playlist.show_playlist()