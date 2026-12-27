# The prompt

Paste this into the model you like. Change the first block to your own subject.

```text
Build an interactive 3D map in the browser.

SUBJECT: real places behind [anime / films / songs / a football club].
COUNTRY: [Japan]. OPENING PICTURE: [the country painted as its own flag].
DATA: places.csv with group, color, name, lat, lon, note. Do not invent places or coordinates. If a row is broken, skip it and tell me the line.

THE FIRST SCREEN
- The whole country in 3D, tilted, seen from high above, floating in a deep blue sea with soft clouds at the horizon.
- The land is painted from real height data (AWS terrarium tiles). Mountains catch warm light and throw soft shadows. For Japan: white land, one red sun over the middle.
- Places must be part of the picture, not dots on top of it. Group them in a hexagon grid and let columns rise out of the land in the colour of the land under them. Taller means more places. Two colours only.
- The country is alive. Fill all the land with small hexagon columns, drawn in one call on the graphics card. A slow wave runs through them like wind through a flag. Under the cursor they rise into a hill of little buildings with lit windows, and rings spread out where it passed.
- The first screen shows at once: ship a small picture of it, keep the sea and the land heights in the site, and load everything else after.
- Four to nine white labels with a small round picture and the name, each with a thin beam down to its place. Labels never overlap and never cover the flag.

MOVING AROUND
- When the mouse rests on a place, the map glides closer by itself. When it leaves, the map glides back.
- Closer still, the columns sink away and give place to round picture pins. Decide once, at load, from which zoom each pin shows, so hidden pins cost nothing.
- The wheel is one unbroken move from the country down to the street. A few notches and the camera falls by itself to the place under the cursor, clouds rushing past the edges. Never cover the screen to load something: fetch the city tiles while still in the air, build the houses a few milliseconds per frame, and let them grow out of the ground. Scrolling back does the same in reverse.
- A click flies there the same way.
- Compile every shader before the first flight, behind a still picture, so nothing stutters in mid-air.

THE NEIGHBOURHOOD
- Raise the city from real OpenStreetMap building outlines. Small houses get tiled roofs, tall blocks get lit windows, add trees, power lines, trains on the rails and cars on the roads. Late afternoon light, long flat shadows, painterly colours.
- A beam of light stands on the exact place. The camera turns slowly around it.

THE CARD
- Name, group, note, and a real photo of the place from Wikimedia Commons with author and licence written on it. Say "Photo nearby" when it is only close to the point. No photo is better than a wrong one.
- Buttons: Stand there (Street View), Save spot, Play all (a tour), previous and next.

ALSO
- Search that finds both groups and places. A list of saved places with a Google Maps route. A link to every place.
- Works on a phone: the card becomes a bottom sheet, the list becomes a row of round pictures.

THE LAW
- No frames, characters, logos or cover art. Draw a small postcard of the real place for each group, in code.
- Show the credit for every data source on the map.

SPEED
- 60 frames per second on a normal gaming laptop. Paint tiles in web workers. If the computer is slow, lower the resolution a little instead of dropping frames.

CHECK YOUR WORK
- Open it, look at screenshots of the first screen, the middle zoom, one landing and a 390 px wide phone. Fix what looks wrong before you show me.
```

## What to say next

- "The dots spoil the picture. Make them part of it." This is what turned pins into towers.
- "Show me three variants in one picture with numbers."
- "Which labels would a stranger not understand? Rewrite those."
