import unittest
from viite import Viite


class TestViite(unittest.TestCase):
    def setUp(self):
        self.viite = Viite(type=None, key=None, author=None,
                           title=None, year=None)

    def test_update(self):
        self.viite.type = "book"
        self.viite.key = "avain21"
        self.viite.author = "kissa"
        self.viite.title = "otsikko"
        self.viite.year = 2445
        self.viite.publisher = "kustantaja"

        # päivitetään olemassaolevaa attribuuttia
        self.viite = self.viite.update("title", "otsikko2")
        self.assertEqual(self.viite.title, "otsikko2")

        # päivitetään attribuuttia, jota ei ole
        with self.assertRaises(AttributeError):
            self.viite = self.viite.update("booktitle", "otsikko")

    def test_inproceedings(self):
        self.viite.type = "inproceedings"
        self.viite.key = "avain"
        self.viite.author = "kissa ja kissa2"
        self.viite.title = "title"
        self.viite.year = 2233
        self.viite.booktitle = "otsikko"

        self.assertEqual(self.viite.type, "inproceedings")
        self.assertEqual(self.viite.key, "avain")
        self.assertEqual(self.viite.author, "kissa ja kissa2")
        self.assertEqual(self.viite.title, "title")
        self.assertEqual(self.viite.year, 2233)
        self.assertEqual(self.viite.booktitle, "otsikko")

        self.assertFalse(hasattr(self.viite, "journal"))
        self.assertFalse(hasattr(self.viite, "volume"))
        self.assertFalse(hasattr(self.viite, "pages"))
        self.assertFalse(hasattr(self.viite, "publisher"))

        # print
        self.assertEqual(self.viite.print(
        ), "inproceedings, avain, kissa ja kissa2, title, 2233, otsikko")

    def test_book(self):
        self.viite.type = "book"
        self.viite.key = "avain21"
        self.viite.author = "kissa"
        self.viite.title = "otsikko"
        self.viite.year = 2445
        self.viite.publisher = "kustantaja"

        self.assertEqual(self.viite.type, "book")
        self.assertEqual(self.viite.key, "avain21")
        self.assertEqual(self.viite.author, "kissa")
        self.assertEqual(self.viite.title, "otsikko")
        self.assertEqual(self.viite.year, 2445)
        self.assertEqual(self.viite.publisher, "kustantaja")

        self.assertFalse(hasattr(self.viite, "booktitle"))
        self.assertFalse(hasattr(self.viite, "journal"))
        self.assertFalse(hasattr(self.viite, "volume"))
        self.assertFalse(hasattr(self.viite, "pages"))

        # print
        self.assertEqual(self.viite.print(),
                         "book, avain21, kissa, otsikko, 2445, kustantaja")

    def test_article(self):
        self.viite.type = "article"
        self.viite.key = "avain"
        self.viite.author = "kisu"
        self.viite.title = "otsikko"
        self.viite.year = 24545
        self.viite.journal = "lehti"
        self.viite.volume = 32
        self.viite.pages = "2-6"

        self.assertEqual(self.viite.type, "article")
        self.assertEqual(self.viite.key, "avain")
        self.assertEqual(self.viite.author, "kisu")
        self.assertEqual(self.viite.title, "otsikko")
        self.assertEqual(self.viite.year, 24545)
        self.assertEqual(self.viite.journal, "lehti")
        self.assertEqual(self.viite.volume, 32)
        self.assertEqual(self.viite.pages, "2-6")

        self.assertFalse(hasattr(self.viite, "booktitle"))
        self.assertFalse(hasattr(self.viite, "publisher"))

        # print
        self.assertEqual(self.viite.print(),
                         "article, avain, kisu, otsikko, 24545, lehti, 32, 2-6")
