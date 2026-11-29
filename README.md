# Vilasi Arcade

The website at https://vilasiarcade.com. Nine 3D browser games, playable alone or with friends.

- `index.html` is the home page, `engine.js` the game engine, `net.js` playing with friends, `games/` one file per game.
- `API.md` explains how a game file is written. `test/` holds the automated tests.
- `registry.js` holds each game's menu data (name, tagline, how-to) and the `?v=` version of its file. A game file is only fetched when someone starts that game, and three.js is fetched at the same time. When you add a game or change a game file, add or bump its line in `registry.js`. `sw.js` is the service worker for repeat visits; bump `CACHE` in it to clear every saved copy.
