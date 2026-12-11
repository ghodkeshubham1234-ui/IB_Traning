from abc import ABC,abstractmethod
class camera(ABC):
    @abstractmethod
    def take_photo(self):
        pass
class music_player(ABC):
    @abstractmethod
    def play_music(self):
        pass
class smartphone(camera):
    @abstractmethod
    def play_video(self):
        pass
class redmi(music_player,smartphone):
    def take_photo(self):
        print("Take photo")
    def play_music(self):
        print("Play Music")
    def play_video(self):
        print("Play video")
    def display(self):
        print("all operation performed")

s1=redmi()
s1.take_photo()
s1.play_music()
s1.play_video()
s1.display()