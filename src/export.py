from pathlib import Path
import re
import viite


class Export:
    """Bib-tiedostossa toimiminen"""

    def __init__(self):
        self.filepath = self.get_file_path()

    def object_to_string(self, reference):
        """
        muuttaa viiteolion merkkijonoksi
        """
        content = f"""@{reference.type}{{{reference.key},
    author = {{{reference.author}}},
    title = {{{reference.title}}},
    year = {{{reference.year}}},
"""

        # kirjoitetaan sisöltö viitetiedostoon vain jos arvo on olemassa
        if hasattr(reference, "booktitle"):
            content += f"    booktitle = {{{reference.booktitle}}},\n"

        if hasattr(reference, "journal"):
            content += f"    journal = {{{reference.journal}}},\n"

        if hasattr(reference, "volume"):
            content += f"    volume = {{{reference.volume}}},\n"

        if hasattr(reference, "pages"):
            content += f"    pages = {{{reference.pages}}},\n"

        if hasattr(reference, "publisher"):
            content += f"    publisher = {{{reference.publisher}}},\n"

        content = content.rstrip(",\n") + "\n}\n\n"
        return content

    def write_bib(self, reference):
        """
        kirjoittaa viitteen tiedot viitetiedostoon annetun viiteolion perusteella
        """
        content = self.object_to_string(reference)

        with open(self.filepath, "a", encoding="utf-8") as file:
            file.write(content)

    def get_file_path(self):
        """
        haetaan viitetiedoston sijainti, varmistetaan oikea sijainti,
        vaikka ajettaisiin mistä tahansa sijainnista
        """
        root = Path(__file__).resolve().parent.parent
        return root / "viitetiedosto.bib"

    def find_bib_entry(self, key):
        """
        hakee viitetiedostosta yhden viitepalikan viiteavaimen perusteella,
        palauttaa haetun viitepalikan merkkijonona
        """
        with open(self.filepath, "r", encoding="utf-8") as f:
            content = f.read()

        pattern = r'@\w+\s*\{\s*' + re.escape(key) + r'\s*,'

        # avaimen isoilla/pienillä kirjaimilla ei väliä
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
                    return content[start:i + 1] + "\n\n"

        return None

    def bib_string_to_object(self, bib_string):
        """
        muutetaan viitetiedostosta haettu merkkijono takaisin viiteolioksi, palautetaan olio
        """
        header = re.search(r'@(\w+)\s*\{\s*([^,]+),', bib_string)

        if not header:
            return None

        type = header.group(1)
        key = header.group(2).strip()

        fields = {}
        pattern = r'(\w+)\s*=\s*\{(.*?)\}'
        matches = re.findall(pattern, bib_string, re.DOTALL)

        for field, value in matches:
            value = value.strip()

            # mukaan tulleet "None" -merkkijonot muokataan None-arvoiksi
            # tätä ei varmaan tarvita valmiissa ohjelmassa mutta meillä on toistaiseksi
            # viitetiedostossa "None" -merkkijonoja
            if value.lower() == "none":
                value = None

            fields[field.lower()] = value

        return viite.Viite(
            type,
            key,
            fields.get("author"),
            fields.get("title"),
            fields.get("year"),
            fields.get("booktitle"),
            fields.get("journal"),
            fields.get("volume"),
            fields.get("pages"),
            fields.get("publisher")
        )

    def edit(self, reference, old_content):
        """
        muokkaa viitetiedoston sisällön, kirjoittaa tiedoston uudelleen päivitetyllä datalla
        """
        new_content = self.object_to_string(reference)

        with open(self.filepath, "r", encoding="utf-8") as f:
            content = f.read()

        content = content.replace(old_content, new_content)

        with open(self.filepath, "w", encoding="utf-8") as f:
            f.write(content)

    def validate_key(self, key):
        """
        tarkistaa ettei annettua avainta löydy viitetiedostosta jo valmiiksi
        palauttaa true jos avain ok
        """
        with open(self.filepath, "r", encoding="utf-8") as f:
            content = f.read().lower()
        rkey = f"{{{key},\n"
        return key.isalnum() and rkey not in content

    def get_all(self):
        """Palauttaa kaikki viitteet dictionareina listassa."""
        viite_list = []
        viite_dict = {}

        with open(self.filepath, "r", encoding="utf-8") as f:
            content = f.read()

        start = 0
        end = 0
        while True:
            # Haetaan tyyppi.
            start = content.find('@', start) + 1

            # Jos ei löydy, lopeta. Huomioi -1 + 1 = 0
            if start == 0:
                break

            # Muuten ota tyyppi.
            end = content.find('{', start)
            type_tmp = content[start:end]

            # Avain ensin
            start = end + 1
            end = content.find(',', start)
            viite_dict["key"] = content[start:end]

            # Sitten tyyppi
            viite_dict["type"] = type_tmp

            while True:
                # Seuraavasta rivistä attribuutin nimi
                start = content.find('\n', end) + 1
                end = content.find('=', start)
                attribute = content[start:end].strip()

                # Etsi arvo
                start = content.find('{', end) + 1
                end = content.find('}', start)
                value = content[start:end].strip()

                # Lisää attribuutti-arvo pari.
                viite_dict[attribute] = value

                # Jos hakasulkeesta seuraava merkki ei ole pilkku,
                # Kaikki arvot on käyty.
                if content[end + 1] != ',':
                    viite_list.append(viite_dict.copy())
                    viite_dict.clear()
                    break

        return viite_list

    def remove(self, viite):
        """
        viite on tässä merkkijono, ei viiteolio.
        korvaa bib-tiedostosta viitettä vastaavan merkkijonon tyhjällä.
        poistaa tiedostosta kaikki viitettä vastaavat merkkijonot,
        eli normi tilanteessa vain yhden
        """
        with open(self.filepath, "r", encoding="utf-8") as file:
            content = file.read()

        content = content.replace(viite, "")

        with open(self.filepath, "w", encoding="utf-8") as file:
            file.write(content)

    def add_newlines(self):
        """
        varmistaa, että bib-tiedoston lopussa on aina 2 tyhjää riviä,
        paitsi jos tiedostossa ei ole yhtäkään viitettä
        """
        with open(self.filepath, "r", encoding="utf-8") as file:
            content = file.read()

        content = content.rstrip("\n")

        # tsekataan onko tiedostossa viiteitä ja lisätään tyhjät rivit jos on
        if content:
            content = content + "\n\n"

        with open(self.filepath, "w", encoding="utf-8") as file:
            file.write(content)
