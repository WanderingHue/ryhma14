class Viite:
    '''viiteluokka'''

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

        # ei lisätä jos none, silloin ei turhaa viitetiedostoon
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
        '''attribuutin päivitys'''
        # tarkistetaan että attribuutti löytyy
        if not hasattr(self, attribute):
            raise AttributeError(f"No value found for '{attribute}'")

        setattr(self, attribute, new_value)
        return self

    # voisi parantaa herjaamalla jos tyyppi ei ole "article", "book" tai "inproceedings"
    '''
    def print(self):
        if self.type == "article":
            print(f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.journal}, {self.volume}, {self.pages}")
        else: 
            if self.type == "book":
                print(f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.publisher}")            
            else: # jos tyyppi on "inproceedings".
                print(f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.booktitle}")
    '''

    def print(self):
        '''
        jos pitää printata terminaaliin viite, käytetään print(viite.print()). 
        tämä print() palauttaa vain merkkijonon eikä tulosta
        muutin näin testin takia, voidaan palauttaa vanhaan jos jostain syystä halutaan
        eikä tätä kai edes tarvita mihinkään enää
        '''
        if self.type == "article":
            return f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.journal}, {self.volume}, {self.pages}"
        if self.type == "book":
            return f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.publisher}"
        # jos tyyppi on "inproceedings".
        return f"{self.type}, {self.key}, {self.author}, {self.title}, {self.year}, {self.booktitle}"
