import operator
from query import Query
from viite import Viite
from export import Export


def main():
    """pääohjelma"""
    actions = ["add", "remove", "edit", "list", "search", "exit"]

    # Tarvittavat oliot
    export = Export()
    query = Query(actions)
    print("Welcome user, \n")

    # Sovellussilmukka
    while True:
        action = query.ask_action(actions)
        if action == "exit":
            break

        if action == "add":
            data = query.action_add()
            # viite = Viite(data[0], data[1], data[2], data[3], data[4], data[5], data[6], data[7], data[8], data[9])

            if data[0] == "inproceedings":
                viite = Viite(data[0], data[1], data[2],
                              data[3], data[4], booktitle=data[5])
            else:
                if data[0] == "book":
                    viite = Viite(data[0], data[1], data[2],
                                  data[3], data[4], publisher=data[5])
                else:
                    viite = Viite(data[0], data[1], data[2], data[3], data[4],
                                  journal=data[5], volume=data[6], pages=data[7])

            # examples.append(viite)
            export.write_bib(viite)
            export.add_newlines()

        if action == "remove":
            while True:
                ref_list = export.get_all()
                to_remove = query.action_remove(ref_list)

                if to_remove == "done":
                    break

                # tarkistetaan, löytyikö annettua avainta
                if not any(ref["key"] == to_remove for ref in ref_list):
                    print("[Invalid Reference]")
                    continue
                viite = export.find_bib_entry(to_remove)
                export.remove(viite)
                export.add_newlines()
                break

        if action == "edit":
            query.edit_notice()

            stop = False
            while True:
                if stop is True:
                    break

                ref_list = export.get_all()
                to_edit = query.action_edit(ref_list)

                if to_edit == "done":
                    break

                vanha_viite = export.find_bib_entry(to_edit)

                if vanha_viite is None:
                    print("[Invalid Reference]")
                    continue

                viite = export.bib_string_to_object(vanha_viite)

                edited = False

                while True:
                    attr = query.choose_attr(viite)

                    if attr[0] == "done":
                        stop = True
                        break

                    viite.update(attr[0], attr[1].strip())
                    edited = True

                if edited:
                    export.edit(viite, vanha_viite)

        if action == "list":
            query.action_list(export.get_all())

        if action == "search":
            # Muunnetaan kyselyn argumentti "condition" oikeaksi operaatioksi
            compare = {
                "<": operator.lt,
                ">": operator.gt,
                "<=": operator.le,
                ">=": operator.ge,
                "=": operator.eq,
            }
            # Haetaan viitteet ja pyydetään käyttäjän argumentit.
            viitteet = export.get_all()
            args = query.action_search()

            matching = []
            # Pätee vain luvullisiin tägeihin.
            if args["tag"] in ["year", "volume"]:
                condition = args["condition"]
                num1 = args["num1"]
                num2 = args.get("num2")  # On None, jos ei ole olemassa.

                for viite in viitteet:
                    viite_arvo = int(viite[args["tag"]])

                    # Jos ehto on between
                    if args["condition"] == "between":
                        if viite_arvo in range(num1, num2):
                            matching.append(viite)
                        continue

                    # Muuten käy muu ehto.
                    if compare[condition](viite_arvo, num1):
                        matching.append(viite)

            else:
                for viite in viitteet:
                    # Jos viitteellä ei ole kyseistä tägiä, skippaa.
                    if not viite.get(args["tag"]):
                        continue

                    # Muuten jaottele sisältö osiin.
                    viite_arvo = viite[args["tag"]].split(", ")

                    # Käy haetun tagin kaikkiarvot läpi
                    for arvo in viite_arvo:
                        if args["input"].lower() == arvo.lower():
                            matching.append(viite)
            # Listaa sopivat viitteet.
            if len(matching) == 0:
                print("[None Found]")
            else:
                query.action_list(matching)


if __name__ == "__main__":
    main()
