from pathlib import Path
import viite
import re


class Export:

    @staticmethod
    def writeBib(reference):
       
        content = f"""@{reference.type}{{{reference.key},
    author = {{{reference.author}}},
    title = {{{reference.title}}},
    year = {{{reference.year}}},
    booktitle = {{{reference.booktitle}}},
    journal = {{{reference.journal}}},
    volume = {{{reference.volume}}},
    pages = {{{reference.pages}}},
    publisher = {{{reference.publisher}}}
}}

"""

        # tässä varmistetaan, että viitetiedosto menee juurihakemistoon,
        # siis tarkkana, jos projektin rakenne muuttuu
        root = Path(__file__).resolve().parent.parent

        filepath = root / "viitetiedosto.bib"

        with open(filepath, "a", encoding="utf-8") as file:
            file.write(content)


    @staticmethod
    def findBibEntry(key):
        
        root = Path(__file__).resolve().parent.parent
        
        filepath = root / "viitetiedosto.bib"

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        pattern = r'@\w+\s*\{\s*' + re.escape(key) + r'\s*,'

        #avaimen isoilla/pienillä kirjaimilla ei väliä
        match = re.search(pattern, content, re.IGNORECASE)

        if not match:
            return None

        start = match.start()
        depth = 0

        for i in range(start, len(content)):

            if content[i] == '{':
                depth += 1

            elif content[i] == '}':
                depth -= 1

                if depth == 0:
                    return content[start:i + 1]

        return None

#testi toimiiko osaako hakea merkkijonon viitetiedostosta avaimen perusteella
print(Export.findBibEntry("34r"))