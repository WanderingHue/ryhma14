*** Settings ***
Library    ../AppLibrary.py
Test Setup    Reset Bib File

*** Test Cases ***
Kayttaja Voi Lisata Viitteen
    Run App With Input
    ...    add    book    Kirja2    Sauli Sanko
    ...    Kissan arki    2014    Saltsa    exit
    Bib File Should Contain    @book{Kirja2,
    Bib File Should Contain    author = {Sauli Sanko}
    Bib File Should Contain    title = {Kissan arki}
    Bib File Should Contain    year = {2014}
    Bib File Should Contain    publisher = {Saltsa}