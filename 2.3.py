class anime:
    def make_sound(self):
        print("something i heard")

class naruto(anime):
    def make_sound(self):
        print("baaka")

class kakashi(anime):
    def make_sound(self):
        print("i am counting you");

class jiraya(anime):
    def make_sound(self):
        print("pervy sage")

anime1 =[naruto(),kakashi(),jiraya()];

for anime in anime1:
    anime.make_sound();