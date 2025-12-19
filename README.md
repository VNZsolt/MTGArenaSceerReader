# MTG Arena Screen Reader

Ez egy egyszerű Python eszköz, amely a Perplexity API-t használja a képernyőn látható Magic: The Gathering kártyák felismerésére.

## Telepítés

1. Klónozd a tárolót vagy töltsd le a fájlokat.
2. Telepítsd a szükséges csomagokat:
   ```bash
   pip install -r requirements.txt
   ```

## Konfiguráció

1. Hozz létre egy `.env` fájlt a projekt gyökerében.
2. Add hozzá a Perplexity API kulcsodat:
   ```env
   PERPLEXITY_API_KEY=a_te_api_kulcsod
   ```

## Használat

1. Indítsd el a programot:
   ```bash
   python kepes.py
   ```
2. Menj az MTG Arena ablakhoz (vagy nyiss meg egy képet kártyákról).
3. Nyomd meg a **`Ctrl + Shift + Space`** billentyűkombinációt.
4. A program készít egy képernyőképet, elküldi elemzésre, és kiírja a talált kártyák nevét és koordinátáit a terminálba.

A leállításhoz használd a `Ctrl + C` billentyűkombinációt a terminálban.
