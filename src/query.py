from export import Export


class Query:
    """Luokka, joka vuorovaikuttaa käyttäjän kanssa ja kerää syötteet. Ei validoi."""

    def __init__(self, actions):
        self.actions = actions
        self.export = Export()

    def welcome(self):
        """Tervehtii käyttäjää"""
        print("Welcome user, \n")

    def ask_action(self, actions):
        """Kysyy käyttäjältä toimintaa"""
        print(f"Available actions: \n[{', '.join(actions)}]\n")
        query = "What would you like to do?\n> "
        action = input(query)

        if action not in self.actions:
            print("[Unknown action]\n")
            return False
        return action

    def action_choose(self, action, ref_list):
        """Funktio viitteen valintaan"""
        self.action_list(ref_list)
        user_input = input(f"Which would you like to {action}?\nType reference key to {action} or 'done' to go back to actions.\n> ")
        return user_input

    def action_add(self):
        """Funktio lisäämistoiminnolle"""
        data = []
        print("\nInput required information of the reference...")

        # Ei kapitalisoida. Voidaan tehdä viitetietojen käsittelystä
        # case-insensitive.
        while True:
            reference_type = input("Reference Type: ")
            supported_types = ["article", "inproceedings", "book"]
            if reference_type in supported_types:
                data.append(reference_type)
                break

            print(
                f"\nGiven reference type not supported. \nSupported types are: {supported_types}.")

        while True:
            key = input("Key: ")

            if self.export.validate_key(key):
                data.append(key)
                break
            else:
                print(
                    "\nInvalid key. Already exists or contains invalid characters. Please try again.")

        data.append(input("Author: "))
        data.append(input("Title: "))
        data.append(input("Publication Year: "))

        if data[0] == "inproceedings":
            data.append(input("Booktitle: "))
        else:
            if data[0] == "book":
                data.append(input("Publisher: "))
            else:
                data.append(input("Journal: "))
                data.append(input("Volume: "))
                data.append(input("Pages: "))

        return data

    def action_remove(self, ref_list):
        """Funktio poistamis toiminnolle"""
        return self.action_choose("remove", ref_list)

    def action_search(self):
        """Listaus rajausten kautta"""
        # Näytä lista etsintäoperaatioon sopivista tägeistä
        tags = ["type", "author", "year", "publisher", "journal", "volume"]
        print(f"Available tags: [{", ".join(tags)}]\n")

        # Palautettavat argumentit
        args = {}
        # Kysy kunnes käyttäjä antaa validin tagin.
        while True:
            user_input = input("Which tag to be used for searching?\n> ")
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
                args["num1"] = self.validate_integer(
                    user_input[1], "First Number")

                # Jos ehto on "between", tarkista myös toinen numero
                if condition == "between":
                    args["num2"] = self.validate_integer(
                        user_input[2], "Second Number")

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
            user_input = input("Your input?\n> ").lower()

            if user_input == "done":
                print("")
                return ["done"]

            if ":" not in user_input or not user_input.split(":", 1)[1]:
                print("[Invalid format. Use Attribute:Value]\n")
                continue

            attr, value = user_input.split(":", 1)

            if attr not in attributes[viite.type]:
                print("[Unknown attribute]\n")
                continue

            return [attr, value]

    def validate_integer(self, user_input: str, target="Input"):
        """
        Tarkistaa, että vastaus on kokonaisluku.
        Jos ei, niin kysyy uutta kokonaislukua
        Palauttaa hyväksytyn kokonaisluvun
        """
        tmp = user_input
        accepted = tmp.isnumeric()

        while not accepted:
            print(f"[{target}]: Not an integer\n"
                  f"Type a new value for {target}: \n> ")
            if user_input.isnumeric():
                accepted = True
        return int(tmp)
