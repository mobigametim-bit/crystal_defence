# Audio credits

All audio is loaded from the original creators' public asset pages. The project is personal/non-commercial, but the selected assets are CC0 so the project can retain them if its distribution changes.

## Crystal sound effects — PixelArtVFX, Magic pack

Source: https://pixelartvfx.com/free-assets/sounds/magic/

License: CC0 1.0 (public domain dedication). The creator states the sounds may be used and modified without attribution.

- Fire — Fireball cast: https://pixelartvfx.com/sfx-library/fireball-cast.ogg
- Ice — Ice cast: https://pixelartvfx.com/sfx-library/ice-cast.ogg
- Lightning — Lightning zap: https://pixelartvfx.com/sfx-library/lightning-zap.ogg
- Poison — Poison bubble: https://pixelartvfx.com/sfx-library/poison-bubble.ogg
- Light — Heal chime: https://pixelartvfx.com/sfx-library/heal-chime.ogg

## Background music — “Insistent” by yd

Source: https://opengameart.org/content/insistent-background-loop

License: CC0. The source page describes the track as a dark, quiet background loop.

Audio URL used by the game: https://opengameart.org/sites/default/files/Insistent.ogg

## Runtime behavior

- One reusable audio element is created per sound type; repeated matches reuse the same element.
- Background music starts after the player's Start click (browser autoplay policy), loops, pauses with the game, and resumes with it.
- The sound button mutes/unmutes both music and effects.
- Audio is streamed from the original hosts; the game does not currently bundle copies in the repository.
