# Audio credits

## Crystal sound effects — PixelArtVFX, Magic pack

Source: https://pixelartvfx.com/free-assets/sounds/magic/

License: CC0 1.0 (public domain dedication). The creator states the sounds may be used and modified without attribution.

- Fire — Fireball cast: https://pixelartvfx.com/sfx-library/fireball-cast.ogg
- Ice — Ice cast: https://pixelartvfx.com/sfx-library/ice-cast.ogg
- Lightning — Lightning zap: https://pixelartvfx.com/sfx-library/lightning-zap.ogg
- Poison — Poison bubble: https://pixelartvfx.com/sfx-library/poison-bubble.ogg
- Light — Heal chime: https://pixelartvfx.com/sfx-library/heal-chime.ogg

## Background music

The game uses two local music files supplied in the repository:

- `music1.mp3`
- `music2.mp3`

The tracks alternate automatically. Their original authors and license terms were not documented in the repository; confirm that the files are cleared for the intended distribution.

## Runtime behavior

- One reusable audio element is created per crystal sound type; repeated matches reuse the same element.
- Background music starts after the player's Start click (browser autoplay policy), alternates between the two local tracks, pauses with the game, and resumes with it.
- The sound button mutes/unmutes both music and effects.
- Music is loaded from the repository root; crystal sound effects are loaded from their original hosts.
