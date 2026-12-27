# The real Japan behind anime

A 3D map of the real streets, stations and stairs that anime was drawn from. Tap a place and fly there.

## ▶ [OPEN THE MAP](https://xbtnoah.github.io/anime-map/)

Free, in your browser, on a computer or a phone. Nothing to install.

[![The map](media/cover.jpg)](https://xbtnoah.github.io/anime-map/)

**13,361 places from 449 shows.** A place is a spot from a scene, so a famous street can appear more than once.

## What you can do

| Do this | And this happens |
|---|---|
| Sweep the mouse over Japan | The land rises under it, and the windows light up |
| Rest on a place | The map comes closer by itself |
| Scroll in | One unbroken fall through the clouds to the street under your cursor |
| Tap a tower, a pin or a show | You fly to the real place. From city to city a little plane draws the route over the flag |
| Search `kyoto station`, `shibuya` or a show | Every matching place |
| **Play all** | A tour of up to nine places from one show |
| **Save spot**, then **Saved** | Your list, and a route in Google Maps from two places up |
| **Stand there** | Street View at that point |
| Copy the page address | A link straight to that place |

## Make a map about your own thing

Films, football, music videos, ramen, your city.

1. Copy `places.example.csv` to `places.csv` and fill it in: group, colour, name, latitude, longitude, note.
2. Run `node tools/csv.mjs places.csv`. It writes `places.json`.
3. In `src/config.js` change the title, the opening view, the credit line and the links, and set `flagOfJapan` to `false`. Replace `flag/poster.webp` with a screenshot of your own map: it is shown while the map loads.
4. In `src/hero.js`, `src/shots.js` and `src/views.js` empty the lists: they name the famous anime places their photos and camera angles.
5. Run it:

```bash
npm install
npm run build
npm start
```

Every group gets a little postcard by itself, chosen by the words in its places: station, school, sea, shrine, park, bridge or street. Your own drawings go in `src/art.js`.

To put it online for free, upload the folder to a GitHub repo and turn on Pages.

Want to build it from zero with an AI instead? The prompt is in [PROMPT.md](PROMPT.md).

## How it works

- `src/flag.js` builds the country from about 6,500 small columns and moves them on the graphics card. `tools/bake-flag.js` measured the land under each one.
- `src/paint.worker.js` paints the flag and the sea from real height data.
- `src/city.js` raises the city around you from real building outlines. Windows, trees, trains, cars and the crowd on Shibuya Crossing are invented; heights are real only where OpenStreetMap knows them.
- `src/art.js` holds the postcards, all drawn in code.
- `tools/names.py` turns thousands of Japanese notes into short English names. It is a machine, so some are clumsy.

## Credits

- Places: [Anitabi](https://anitabi.cn/) and its contributors, [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/). I kept places in Japan, removed notes that were not places and added English names.
- Streets and buildings: © OpenStreetMap contributors, OpenMapTiles, tiles by [OpenFreeMap](https://openfreemap.org/).
- Heights: Mapzen terrain tiles on AWS.
- Photos: Wikimedia Commons, loaded live, with the author and licence on each one.
- English names were made with JMdict and JMnedict from [EDRDG](https://www.edrdg.org/), CC BY-SA 4.0. Show titles: AniList.
- Map engine: [MapLibre GL JS](https://maplibre.org/). 3D city: [Three.js](https://threejs.org/).

A fan project, not connected to any studio. There are no frames, characters or logos from the shows here.

The code is MIT. `places.json` is CC BY-NC-SA 4.0: credit Anitabi, no commercial use, share it the same way.
