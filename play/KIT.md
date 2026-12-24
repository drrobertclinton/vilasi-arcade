# Vilasi Arcade mini-game kit

Each mini game is ONE file, `play/<id>.js`, played at `/play/?g=<id>`. The page (`play/index.html`) and the kit (`play/kit.js`) supply the canvas, scaling, top bar, sound, title screen, score, best score, game-over screen and instant restart. A game only supplies its rules and drawing. `play/brick-buster.js` is the reference: read it first and follow its shape.

## The one call

```js
(function(){
  // game state lives in closure variables
  Kit.start({
    id:'my-game',                 // must equal the file name
    title:'My Game', tag:'One short line.',
    field:[360,560],              // virtual play field in units. Portrait [360,560] or landscape [640,400]. The kit scales it to the screen.
    bg:'#111742',                 // field background color
    scoreName:'Score',            // optional label
    how:[...],                    // 2-3 short how-to lines for mouse/keyboard
    howTouch:[...],               // same lines worded for touch
    init:function(k){...},        // reset ALL state; called before the title screen and at every new run
    update:function(k,dt){...},   // dt is always 1/60 s
    draw:function(k,g){...},      // g is a 2D context already scaled to field units and clipped to the field; background already filled
    onTap:function(k,x,y){...},   // optional: pointer pressed at field (x,y) (mouse click or finger)
    onKey:function(k,code){...},  // optional: key pressed once (KeyboardEvent.code, no repeats)
    onSwipe:function(k,dir){...}, // optional: 'left' | 'right' | 'up' | 'down'
    bot:function(k){...}          // REQUIRED: plays the game by itself (see below)
  });
})();
```

## The `k` object

- `k.w`, `k.h` field size. `k.t` seconds since the run started. `k.touch` true on touch devices.
- `k.score` (number, shown in the top bar; set it or call `k.add(n)`). `k.best`.
- `k.pointer` `{x,y,down}` in field units. `k.keys` map of held key codes. `k.left` `k.right` `k.up` `k.down` are true while an arrow key or WASD is held.
- `k.over(message)` ends the run (shows score, best, Play again). `k.win(message)` same with a win title. After calling either, return from update at once.
- `k.sfx(name)`: 'blip' 'good' 'bad' 'pop' 'win' 'jump' 'hit'.
- Helpers: `k.rand(a,b)`, `k.randInt(a,b)`, `k.pick(arr)`, `k.clamp(v,a,b)`, `k.rr(g,x,y,w,h,r)` (rounded-rect path, then `g.fill()`), `k.circle(g,x,y,r,color)`, `k.text(g,str,x,y,size,color,align,plain)` (Bungee display font; pass `plain=true` for the body font), `k.TAU`.

## Rules every game must follow

1. Works with mouse, keyboard AND touch. One finger must be enough to play. Never require hover.
2. Fun within 5 seconds, readable by a 10-year-old, and it gets harder over time. A run must be able to end (call `k.over`) unless it is a puzzle, which must call `k.win`.
3. Keep the top 44 units of the field free of important things only if you draw your own labels there; the page's top bar sits ABOVE the field, not on it.
4. All art is ORIGINAL and drawn with canvas shapes. No images, no external requests, no fonts other than through `k.text`. Do not copy characters, names, logos or the look of any existing game or brand. Kid-friendly: no blood, weapons aimed at people, or scary themes.
5. Bright colors on the dark field; this palette fits the site: `#ff5a5a #ff9a2e #ffd84a #5ee37f #35d7ff #6f8bff #b06bff #ff7fd0 #ffffff`, text `#b9c4ff`.
6. No globals besides the one `Kit.start` call. No `alert`, no `localStorage` (the kit saves the best score), no timers (`setTimeout`/`setInterval`): do all timing in `update` with `dt`.
7. Use `Math.random()` freely; do not seed.
8. Keep the file under 14 KB. Plain ES5-style JavaScript like the reference (var, function), no build step, no modules.
9. `bot(k)` is called once before every `update` during automated checks. It must play well enough to score points: set `k.pointer.x/.y/.down`, set `k.keys = {ArrowLeft:true}` style maps, or call your own handlers directly. It is also used to make the home page picture, so make it play sensibly.
10. Do not edit any file other than your own game files. Do not run git commands.

## Checking your game

From the repository root:

```
python3 test/play/check.py my-game
```

It must end with `RESULT OK`. Then LOOK at `test/play/out/my-game.png` and `test/play/out/my-game-phone.png` (use the Read tool on the PNG) and fix anything that looks wrong: overlapping text, things off the field, unreadable colors, an empty-looking screen.
