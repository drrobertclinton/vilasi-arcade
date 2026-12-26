# Vilasi Arcade

The website at https://vilasiarcade.com. Nine 3D browser games, playable alone or with friends.

- `index.html` is the home page, `engine.js` the game engine, `net.js` playing with friends, `games/` one file per game.
- `API.md` explains how a game file is written. `test/` holds the automated tests.
- `registry.js` holds each game's menu data (name, tagline, how-to) and the `?v=` version of its file. A game file is only fetched when someone starts that game, and three.js is fetched at the same time. When you add a game or change a game file, add or bump its line in `registry.js`. `sw.js` is the service worker for repeat visits; bump `CACHE` in it to clear every saved copy.

## Create a Game

- `create/` is the obstacle course maker (`course.js` rules, drawing and player; `maker.js` builder; `api.js` server calls), `made/` shows approved courses, `review/` is the private approval page.
- `server/database.rules.json` is the full rule set for the shared database, parties and ideas included. Publish the whole file.
- To switch submissions on: publish the rules, turn on Google sign-in, fill in the web key in `create/api.js`, add each reviewer's ID under `admins` as `true`, then set `READY` in `create/api.js` and `MAKER_ON` in `index.html` to true.
- Tests: `node test/create/solve.js` and `python3 test/create/play.py <database emulator port>`.

## Vilasi Studio

- `studio/` is the 3D game maker (blocks and ready-made parts, no code). `studio/pack.js` is the shared reader for studio games used by `review/` and `made/`.
- Share in the studio sends a game in for approval through the same `create/api.js` (`subs3`, `made3` and `status` in the database). It stays off until `READY` is true, like Create a Game.
- Tests: `python3 test/studio/play.py`, `python3 test/studio/after_other_game.py .` and `python3 test/studio/submit.py <database emulator port>`.
