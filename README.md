# Hollow Crown

A single-player roguelike auto-battler: draft units from a rotating shop (Teamfight Tactics style) and fight through a three-act branching map of battles, elites, events, merchants, rest sites, treasure and bosses (Slay the Spire style).

## Play locally

There is no build step. Serve the folder with any static server and open `index.html`:

```sh
python3 -m http.server 8000
# then open http://localhost:8000
```

React is bundled locally in `vendor/react-19.js`; fonts load from Google Fonts.

## What's in the game

- 6 commanders, each with a signature champion (2★ in Act II, 3★ in Act III), a passive and a starting relic
- 40 shop units across 5 rarities, plus 6 champions, 6 bosses and summons; every unit has a unique ability
- 11 traits with 2/4/6 breakpoints
- 46 relics you can find, plus 5 boss relics, covering synergy, economy, abilities, summons and high-risk play
- 12 events, merchants, rest sites, treasure rooms and elites with affixes
- Deterministic combat: the same battle seed always replays the identical fight

## Code layout

| Folder | Contents |
| --- | --- |
| `js/data/` | Pure data: units, abilities, traits, relics, characters |
| `js/logic/` | Game systems, no UI: shop, economy, team, synergy, combat, abilities, encounters, map, events, nodes, relics, run progression |
| `js/ui/` | React components (written with `React.createElement`, no JSX) |
| `js/core/rng.js` | Seeded random number generator |
| `tests/` | Node test and simulation scripts |

## Tests and simulations

Requires Node 18 or later. Run from the repo root:

```sh
node tests/unit.mjs        # shop, team, map and run-flow checks
node tests/relics.mjs      # every relic effect
node tests/chars.mjs       # every commander
node tests/stress.mjs      # 600 random battles for invariants
node tests/runsim.mjs 50 aldric   # 50 bot-played full runs as a commander
node tests/balance.mjs comps 20   # team-build round robin
node tests/relicpower.mjs 50      # win-rate impact of each relic
```
