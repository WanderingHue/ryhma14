from export import Export

class Query:
    """Luokka, joka vuorovaikuttaa käyttäjän kanssa ja kerää syötteet. Ei validoi."""

    def __init__(self, actions):
        self.actions = actions
        self.export = Export()

    def ask_action(self, actions):
        """Kysyy käyttäjältä toimintaa"""
        print(f"Available actions: \n[{', '.join(actions)}]\n")
        action = input("What would you like to do?\n> ").strip().lower()

        if action not in self.actions:
            print("[Unknown action]\n")
            return False
        return action

    def action_choose(self, action, ref_list):
        """Funktio viitteen valintaan"""
        self.action_list(ref_list)
        user_input = input(f"Type reference key to {action} or 'done' to go back to actions.\n> ")
        return user_input

    def action_add(self):
        """Funktio lisäämistoiminnolle"""
        data = []

        # Ei kapitalisoida. Voidaan tehdä viitetietojen käsittelystä
        # case-insensitive.
        supported_types = ["article", "inproceedings", "book"]
        print(f"Supported reference types [{', '.join(supported_types)}]")

        while True:
            reference_type = input("Reference Type: ").strip().lower()

            if reference_type not in supported_types:
                print("[Unknown Type]")
                continue

            data.append(reference_type)
            break

        while True:
            key = input("Key: ")
            key_test = key.lower()

            if not self.export.validate_key(key_test):
                print("\nInvalid key. Already exists or contains invalid characters. Please try again.")
                continue

            data.append(key)
            break

        data.append(input("Author: ").strip())
        data.append(input("Title: ").strip())
        data.append(self.validate_integer(input("Publication Year: ").strip()))

        if data[0] == "inproceedings":
            data.append(input("Booktitle: ").strip())
        if data[0] == "book":
            data.append(input("Publisher: ").strip())
        if data[0] == "article":
            data.append(input("Journal: ").strip())
            data.append(self.validate_integer(input("Volume: ").strip()))
            data.append(input("Pages: ").strip())

        return data

    def action_remove(self, ref_list):
        """Funktio poistamis toiminnolle"""
        to_remove = self.action_choose("remove", ref_list)
        print("[Reference Successfully Removed]\n")
        return to_remove

    def action_search(self):
        """Listaus rajausten kautta"""
        # Näytä lista etsintäoperaatioon sopivista tägeistä
        tags = ["type", "author", "year", "publisher", "journal", "volume"]
        print(f"Available tags: [{", ".join(tags)}]\n")

        # Palautettavat argumentit
        args = {}
        # Kysy kunnes käyttäjä antaa validin tagin.
        while True:
            user_input = input("Which tag to be used for searching?\n> ").strip().lower()
            if user_input not in tags:
                print("[Unknown tag]\n")
                continue
            args["tag"] = user_input
            break

        if user_input in ["year", "volume"]:
            conditions = ["<", ">", "<=", ">=", "=", "between"]

            print(f"You can use conditions [{", ".join(conditions)}] for this seach.\n")
            print("(Example: '>= 2017')\n")

            while True:
                user_input = input("Your input: ").split(' ')

                if len(user_input) < 2:
                    print("[At least 2 arguments required separated by a whitespace]")
                    continue

                condition = user_input[0]
                # Tarkista eka numero
                args["num1"] = self.validate_integer(user_input[1], "First Number")

                # Jos ehto on "between", tarkista myös toinen numero
                if condition == "between":
                    args["num2"] = self.validate_integer(user_input[2], "Second Number")

                # Muuten onko ehto validi?
                elif condition not in conditions:
                    print("[Unknown condition]\n")
                    continue
                # Muuten hyväksy ehto
                args["condition"] = condition
                break
        else:
            args["input"] = input("What to search for?\n> ")
        # Palauta dictionary, jossa ehto, num1 ja num2
        return args

    def action_list(self, ref_list):
        """Funktio listaus toiminnolle."""
        print("\n")
        # Tulostetaan kukin viite kerrallaan
        for viite in ref_list:
            for (key, value) in viite.items():
                if value is None:
                    continue
                if key == "key":
                    print(f"-----{value}------")
                else:
                    print(f"{key}: {value}")

            print("\n")

    def edit_notice(self):
        """Ilmoittaa, miten lopettaa editointi"""
        print("Type 'done' anytime to finish editing.\n")

    def action_edit(self, ref_list):
        """Funktio editoinnille."""
        return self.action_choose("edit", ref_list)

    def choose_attr(self, viite):
        """Attribuutin editointi"""
        # olemassa olevat attribuutit
        attributes = {
            "article": ["type", "key", "author", "title", "year", "journal", "volume", "pages"],
            "inproceedings": ["type", "key", "author", "title", "year", "booktitle"],
            "book": ["type", "key", "author", "title", "year", "publisher"]
        }

        # tulostetaan näkyviin valittu viite ja sen attribuutit
        print("\n---- Chosen reference: ----")
        for attr in attributes[viite.type]:
            print(f"{attr}: {getattr(viite, attr)}")

        # tarkistetaan että attribuutti löytyy tai annettiin "done"
        print("\nEdit attribute with 'Attribute:Value'\nType 'done' to stop editing\n")
        while True:
            user_input = input("Your input?\n> ").strip().split(":")

            if user_input[0] == "done":
                print("")
                return ["done"]

            if len(user_input) < 2:
                print("[Invalid Syntax]")
                continue

            if user_input[0].lower() not in attributes[viite.type]:
                print("[Unknown attribute]\n")
                continue

            # Palauta Attribuutti ja sen arvo.
            return [user_input[0].lower(), user_input[1]]

    def validate_integer(self, user_input: str, target=""):
        """
        Tarkistaa, että vastaus on kokonaisluku.
        Jos ei, niin kysyy uutta kokonaislukua
        Palauttaa hyväksytyn kokonaisluvun
        """
        tmp = user_input
        accepted = tmp.isnumeric()

        while not accepted:
            print(f"{target}[Not an Integer]")
            tmp = input("Type new value: ")
            if tmp.isnumeric():
                accepted = True
        return int(tmp)
