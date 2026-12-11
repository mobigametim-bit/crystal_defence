#!/usr/bin/env python3
"""Inject animated crystal sprites into the assembled Crystal Defence HTML."""
from pathlib import Path
import sys

html_path = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
source = html_path.read_text(encoding="utf-8")


def replace_once(old: str, new: str, label: str) -> None:
    global source
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"Patch aborted: expected exactly one {label}, found {count}")
    source = source.replace(old, new, 1)


replace_once(
    '<meta name="theme-color" content="#101722" />',
    '<meta name="theme-color" content="#101722" />\n'
    '<link rel="preload" as="image" href="assets/crystal_fire.png" type="image/png">\n'
    '<link rel="preload" as="image" href="assets/crystal_ice.png" type="image/png">\n'
    '<link rel="preload" as="image" href="assets/crystal_lightning.png" type="image/png">\n'
    '<link rel="preload" as="image" href="assets/crystal_poison.png" type="image/png">\n'
    '<link rel="preload" as="image" href="assets/crystal_light.png" type="image/png">\n'
    '<link rel="preload" as="image" href="assets/special_bomb.png" type="image/png">\n'
    '<link rel="preload" as="image" href="assets/special_rainbow.png" type="image/png">',
    "crystal sprite preload insertion",
)

frame_rules = []
for frame in range(16):
    pct = frame * 100 / 16
    col, row = frame % 4, frame // 4
    x, y = col * 100 / 3, row * 100 / 3
    frame_rules.append(
        f"{pct:g}%{{background-position:{x:.3f}% {y:.3f}%;animation-timing-function:steps(1,end)}}"
    )
frame_rules.append("100%{background-position:0% 0%}")

sprite_css = """
/* Animated 4x4 / 16-frame alpha PNG crystal sheets. */
.tile.has-sprite:before{display:none}
.tile.has-sprite .symbol{display:none}
.crystal-sprite{position:absolute;inset:1%;z-index:1;display:block;background-repeat:no-repeat;background-size:400% 400%;background-position:0 0;pointer-events:none;image-rendering:auto;animation:crystalSprite 3s infinite;animation-delay:var(--sprite-delay,0s)}
.sprite-fire{background-image:url("assets/crystal_fire.png")}
.sprite-ice{background-image:url("assets/crystal_ice.png")}
.sprite-lightning{background-image:url("assets/crystal_lightning.png")}\n.sprite-poison{background-image:url("assets/crystal_poison.png")}\n.sprite-light{background-image:url("assets/crystal_light.png")}\n.sprite-special-bomb{background-image:url("assets/special_bomb.png")}\n.sprite-special-rainbow{background-image:url("assets/special_rainbow.png")}
.tile.special .crystal-sprite{filter:drop-shadow(0 0 7px var(--special-glow,#fff))}
.game-paused .crystal-sprite{animation-play-state:paused}
@keyframes crystalSprite{FRAMES}
""".replace("FRAMES", "".join(frame_rules)).strip()

replace_once(
    '.tile:focus-visible{outline:2px solid #fff0a8;outline-offset:1px}',
    '.tile:focus-visible{outline:2px solid #fff0a8;outline-offset:1px}\n' + sprite_css,
    "sprite CSS insertion",
)

replace_once(
    "      btn.className='tile'+(selected&&selected.r===r&&selected.c===c?' selected':'')+(special?` special special-${special}`:'');btn.type='button';btn.dataset.r=r;btn.dataset.c=c;btn.dataset.type=type;",
    "      const hasSprite=['fire','ice','lightning','poison','light'].includes(type);\n"
    "      const spriteName=special==='bomb'?'sprite-special-bomb':special==='rainbow'?'sprite-special-rainbow':`sprite-${type}`;\n"
    "      btn.className='tile'+(hasSprite?' has-sprite':'')+(selected&&selected.r===r&&selected.c===c?' selected':'')+(special?` special special-${special}`:'');btn.type='button';btn.dataset.r=r;btn.dataset.c=c;btn.dataset.type=type;",
    "tile class insertion",
)

replace_once(
    '      btn.innerHTML=`<span class="symbol">${info.symbol}</span>${marker?`<span class="special-mark">${marker}</span>`:\'\'}`;',
    '      const visual=hasSprite?`<span class="crystal-sprite ${spriteName}" aria-hidden="true"></span>`:`<span class="symbol">${info.symbol}</span>`;\n'
    '      const markerOverlay=(special===\'bomb\'||special===\'rainbow\')?\'\':(marker?`<span class="special-mark">${marker}</span>`:\'\');\n'
    '      btn.innerHTML=`${visual}${markerOverlay}`;\n'
    '      if(hasSprite)btn.style.setProperty(\'--sprite-delay\',`-${((r*COLS+c)%16)*0.1}s`);',
    "tile visual insertion",
)

replace_once(
    'clearIdleHint();clearComboBadge();pointerStart=null;cancelAnimationFrame(frameId);running=true;paused=false;gameOver=false;busy=false;selected=null;',
    'clearIdleHint();clearComboBadge();pointerStart=null;cancelAnimationFrame(frameId);running=true;paused=false;document.body.classList.remove(\'game-paused\');gameOver=false;busy=false;selected=null;',
    "start-game animation reset",
)

replace_once(
    "function togglePause(){if(!running||gameOver)return;paused=!paused;$('pauseBtn').textContent=paused?'▶':'Ⅱ';",
    "function togglePause(){if(!running||gameOver)return;paused=!paused;document.body.classList.toggle('game-paused',paused);$('overlay').classList.remove('start-menu');$('pauseBtn').textContent=paused?'▶':'Ⅱ';",
    "pause animation toggle",
)


replace_once(
    "  $('mainAction').addEventListener('click',()=>{if(dialogAction==='resume'&&paused&&!gameOver){paused=false;$('overlay').classList.add('hidden');$('pauseBtn').textContent='Ⅱ';startBackgroundMusic();lastTime=performance.now();scheduleIdleHint();}else startGame();});",
    "  $('mainAction').addEventListener('click',()=>{if(dialogAction==='resume'&&paused&&!gameOver){paused=false;document.body.classList.remove('game-paused');$('overlay').classList.add('hidden');$('pauseBtn').textContent='Ⅱ';startBackgroundMusic();lastTime=performance.now();scheduleIdleHint();}else startGame();});",
    "resume animation state reset",
)

replace_once(
    "  $('restartBtn').addEventListener('click',()=>{if(running&&!gameOver){paused=true;dialogAction='start';$('overlay').classList.remove('hidden');",
    "  $('restartBtn').addEventListener('click',()=>{if(running&&!gameOver){paused=true;document.body.classList.add('game-paused');$('overlay').classList.remove('start-menu');dialogAction='start';$('overlay').classList.remove('hidden');",
    "restart confirmation animation pause",
)

if any(f"assets/crystal_{kind}.png" not in source for kind in ("fire","ice","lightning","poison","light")):
    raise SystemExit("Patch aborted: a regular crystal sprite reference is missing")
if any(f"assets/{kind}.png" not in source for kind in ("special_bomb","special_rainbow")):
    raise SystemExit("Patch aborted: a special crystal sprite reference is missing")

html_path.write_text(source, encoding="utf-8")
print(f"Patched {html_path} ({len(source)} characters)")
