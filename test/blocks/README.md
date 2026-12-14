# Vilasi Blocks checks

Run from the repository root after `cd test && npm install` (installs three.js) and `pip install playwright pillow && playwright install chromium`.

- `python3 test/blocks/solo.py` – world loads, mining only while held, placing, spawn eggs, save and reload, touch controls
- `python3 test/blocks/sprint.py` – walk and sprint speeds
- `python3 test/blocks/party.py` – host, guest and late joiner; shared animals and night monsters; drops; player hits; public server
- `python3 test/blocks/portals.py` – survival trips to the Underrealm and the Void and back arrive safely, at full health
- `python3 test/blocks/creatures.py` – animal line-up and night spawns
- `python3 test/blocks/thumbnail.py` – remakes the home page tile picture

Party checks use a simulated connection (`?fakenet=1`), not the live database. Screenshots go to `test/blocks/out/`.
Set CHROME=/path/to/chrome to use a browser other than installed Chrome.
