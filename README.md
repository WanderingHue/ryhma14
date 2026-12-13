# ryhma14

Ohjelma viitteiden hallintaan

[Backlogit](https://docs.google.com/spreadsheets/d/1U37ivyz8P0ueKd8qt5LT_HxdaDD0JnOFDHfKsftNthg/edit?usp=sharing)

[Miniprojektin Raportti](https://jyu-my.sharepoint.com/:w:/g/personal/thjhytti_jyu_fi/IQBiReGayZ1TSpOACSjSW5lsAUqdfvUKYvyD4Hn9z5YoI7c?e=mPgnal)

## Definition of done
 - Ohjelma ei kaadu asiakkaan edessä,
 - Ohjelmaa on ainakin käyttäjätestattu, sekä on kirjoitettu yksikkötestejä, yksikkötestit automatisoitu,
 - Ohjelman osat integroitu

[![CI](https://github.com/WanderingHue/ryhma14/actions/workflows/main.yml/badge.svg)](https://github.com/WanderingHue/ryhma14/actions/workflows/main.yml)
[![codecov](https://codecov.io/gh/WanderingHue/ryhma14/graph/badge.svg?token=TbYi2rU8la)](https://codecov.io/gh/WanderingHue/ryhma14)
## Asennus/käyttöohje

1. Asenna [uv](https://docs.astral.sh/uv/)
2. Kloonaa repositorio
3. Asenna riippuvuudet (uv sync)
4. Käynnistä sovellus (uv run python src/app.py)

Kun ohjelma käynnistyy tulee ruudulle tervetuloviesti ja ohjelma kysyy minkä toiminnon haluat suorittaa:

 - "add" lisää viitteen (toimii, listaa annettuihin kenttiin tiedot ja ohjelma tulostaa lisätyn liitteen)
 - "remove" poistaa viitteen (toimii, poistaa viitteen annetun avaimen perusteella)
 - "edit" muokkaa viitettä (toimii, avaimen perusteella valitaan viite ja sen jokaista attribuuttia voi muokata)
 - "list" listaa viitteet (toimii, listaa kaikki olemassaolevat liitteet)
 - "search" vie viitteet tiedostoon (toimii, viitteitä voi hakea eri attribuuttien perusteella) 
 - "exit" poistuu ohjelmasta

