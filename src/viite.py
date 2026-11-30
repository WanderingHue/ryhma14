class Viite:

    # tyyppien omat parametrit oletusarvoilla none
    # inproceedings: booktitle
    # article: journal, volume, pages
    # book: publisher
    def __init__(self, type, key, author, title, year, booktitle=None, journal=None, volume=None, pages=None, publisher=None):
        self.type = type
        self.key = key
        self.author = author
        self.title = title
        self.year = year

        #näitä ei nyt lisätä jos ei anneta arvoa konstruktorille
        if booktitle is not None:
            self.booktitle = booktitle

        if journal is not None:
            self.journal = journal

        if volume is not None:
            self.volume = volume

        if pages is not None:
            self.pages = pages

        if publisher is not None:
            self.publisher = publisher

    def update(self, attribute, new_value):
        #tarkistetaan että attribuutti löytyy
        if not hasattr(self, attribute):
            raise AttributeError(f"No value found for '{attribute}'")

        setattr(self, attribute, new_value)
        return self

    # ei vielä osaa printata inproceedings tyyppiä, muutenkin vähän tyhmä toteutus vielä
    def print(self):
        if self.type == "Artikkeli":
            print(f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.journal}, {self.volume}, {self.pages}")
        else: 
            if self.type == "Kirja":
                print(f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.publisher}")            
            else: # jos tyyppi on "inproceedings".
                print(f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.booktitle}")