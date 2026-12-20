# Hollow Crown — Art Direction

This is the reference document for all Hollow Crown artwork: characters, battlefield, interface, effects and animation. When a new asset and this document disagree, the document wins, or the document is updated first.

## Direction at a glance

| Category | Direction |
| --- | --- |
| Characters | Stylized 3D fantasy miniatures |
| Environment | Isometric fantasy battlefield |
| Lighting | Warm directional light, magical glow |
| Materials | Painted metal, leather, stone, wood |
| UI | Dark fantasy, gold accents, parchment |
| Effects | Bright, readable elemental effects |
| Animations | Smooth, exaggerated, satisfying |

## Pillars

Every asset should serve these four ideas, in this order.

1. **Readable first.** Hollow Crown is a strategy game played on a small grid, often at 2× or 4× speed. A player must tell who is who, who is hurt and what just happened in under a second. Clarity beats detail every time.
2. **A tabletop come to life.** Units look like beautifully painted miniatures standing on a candlelit war table. The fantasy is "my painted army fights on its own."
3. **Dark world, bright magic.** The world is dim, old and heavy. Gold, fire, holy light and spells are the brightest things on screen, so the eye always goes to the action.
4. **Weight and reward.** Every hit, cast and death should feel physical and satisfying, without slowing the game down.

## Colour

### Core palette

These are the values the game already uses. New art should sit inside them.

| Role | Hex | Use |
| --- | --- | --- |
| Night background | `#0c0a0e` | Page and table void |
| Panel | `#16121a` / `#1d1822` | Frames, cards, panels |
| Line | `#3a2f24` | Borders, dividers |
| Gold | `#d9a94a` | Accents, borders, selected states |
| Bright gold | `#f3d48a` | Headings, highlights, currency |
| Parchment ink | `#ece3d0` | Body text on dark |
| Muted | `#a39886` | Secondary text |
| Ally | `#59c46a` | Player team health and outlines |
| Enemy | `#d8453a` | Enemy health, danger, defeat |
| Mana | `#4f9bff` | Mana bars and mana gains |

### Rarity

Rarity colour appears on unit frames, card borders and the glow behind portraits. Higher rarities glow more, and Epic and Legendary shimmer slowly.

| Rarity | Cost | Hex |
| --- | --- | --- |
| Common | 1 | `#a9b1bb` |
| Uncommon | 2 | `#43c871` |
| Rare | 3 | `#3f93ff` |
| Epic | 4 | `#b866ff` |
| Legendary | 5 | `#ffb12e` |
| Signature champion | — | `#f3d48a` |

### Factions

Each faction owns a palette that drives a unit's skin, cloth, trim and the colour of its eyes and magic.

| Faction | Background | Body | Trim | Glow | Character |
| --- | --- | --- | --- | --- | --- |
| Beast | `#3a2412` | `#6b4423` | `#c98a46` | `#ffb35c` | Fur, horn, bone, amber eyes |
| Undead | `#1f2a1d` | `#3b4436` | `#8fa37a` | `#9dff7a` | Bone, rusted iron, grave-green light |
| Infernal | `#3d0f0b` | `#5a1a12` | `#ff6a3d` | `#ffb03a` | Blackened metal, embers, cracked lava |
| Sylvan | `#163220` | `#2c4a2a` | `#7bd36a` | `#c6ff8a` | Bark, moss, leaves, living wood |
| Celestial | `#2b2a40` | `#4b4868` | `#f3e08a` | `#fff4c2` | White enamel, pale gold, halos |

### Traits

Trait colours appear on synergy badges, chips and trait icons. Keep them saturated against the dark UI.

| Trait | Hex | Trait | Hex |
| --- | --- | --- | --- |
| Guardian | `#c9a24a` | Beast | `#d9934a` |
| Arcanist | `#6aa8ff` | Undead | `#8fa37a` |
| Assassin | `#c25bd6` | Infernal | `#ff6a3d` |
| Ranger | `#69c46d` | Sylvan | `#7bd36a` |
| Mystic | `#5fd6c8` | Celestial | `#f3e08a` |
| Berserker | `#e0623f` | | |

## Characters — stylized 3D fantasy miniatures

Units are painted tabletop miniatures brought to life: hand-sculpted forms, crisp painted edges and a visible base.

**Proportions and shape**
- Heroic miniature scale: about 5 heads tall, with large hands, feet, weapons and heads so they read from above.
- One strong silhouette per unit, recognisable as a solid black shape at 64 px.
- Class sets the silhouette, faction sets the materials and colour:

| Class | Silhouette cue |
| --- | --- |
| Guardian | Broad pauldrons, large shield, helm with crest |
| Arcanist | Tall pointed hat or hood, staff topped with a glowing focus |
| Assassin | Deep hood, shadowed face with glowing eyes, twin blades |
| Ranger | Hood or cap, long bow held across the body |
| Mystic | Halo or floating ring, open hands, flowing robe |
| Berserker | Horned helm, oversized axe, bare arms |

- Species adds the final read: wolf ears and snout, antlers and branches, horns, wings, beak masks, skulls, ghost tails. Two units that share a class and faction must differ in species, weapon or colour.

**Base**
- Every unit stands on a round, bevelled miniature base about 85% of a tile wide.
- The base rim shows team colour (ally `#59c46a`, enemy `#d8453a`). The base top is painted stone or earth that matches the faction.
- Bosses use a larger base (1.3×) with a gold rim and a faint red underglow.
- Summons use a cracked or translucent base so players can tell them apart from purchased units.

**Star levels**
- 1★: base model.
- 2★: added trim and a brighter rarity glow.
- 3★: gold-leaf details, an extra accessory (cape, crown, rune) and a soft gold aura.

**Faces and expression**
- Readable at a glance: eyes are bright, emissive points in the faction glow colour.
- Expressions are bold and simple. No realistic detail.

**Portraits** (shop cards, tooltips, codex) are framed busts of the same model at a three-quarter angle on a radial gradient of the faction background colour, lit by the standard key light below.

## Environment — isometric fantasy battlefield

The battle takes place on a war table seen from a fixed isometric camera.

**Camera**
- Fixed isometric view, about 35° pitch and 45° yaw (2:1 tile ratio). Never rotate during battle.
- The full 7 × 8 grid and every unit's health bar must be visible without scrolling.

**Grid**
- Square tiles of worn flagstone, timber planks or packed earth, chosen per act.
- Alternate tiles differ slightly in value so the grid reads without drawn lines.
- The player half (bottom four rows) is warmer: candle gold, `#2a2219` to `#30271c`. The enemy half (top four rows) is cooler and redder: `#261a1d` to `#2c1e21`.
- A glowing gold line marks the midline between the two halves.
- Tiles must stay low-contrast so units and effects always pop above them.

**Acts**

| Act | Setting | Surface | Accent |
| --- | --- | --- | --- |
| I — The Strangling Wood | Overgrown forest clearing | Mossy flagstone and roots | Fireflies, green haze |
| II — The Burning March | Scorched borderland fort | Cracked stone and ash | Drifting embers, orange sky glow |
| III — The Barrow Throne | Underground royal crypt | Polished black stone and bone inlay | Grave-green candles, cold mist |

**Edges and props**
- Beyond the grid the scene dissolves into darkness, like a table lit by a single lamp.
- Props stay at the board's edge only: banners, braziers, ruined pillars, candles, scattered dice. Nothing may block a tile or overlap a unit.

## Lighting — warm directional light, magical glow

**Key light**
- One warm directional light from the upper left (about 10 o'clock), at roughly 3200 K, colour `#ffd9a0`.
- It casts soft, short shadows down and to the right, which anchor units to their bases.

**Fill and rim**
- Cool, dim fill from the opposite side (`#3a4a6a`, about 20% strength) keeps shadows from going black.
- A thin rim light separates units from the dark table. Allies get a faint warm rim, enemies a faint red rim.

**Magical glow**
- Emissive sources (eyes, weapons, spells, runes, halos) are the brightest elements on screen and should bloom lightly.
- Glow takes the faction or element colour. It never washes out a unit's silhouette.
- Ambient light stays low (about 15%). The contrast between the dim world and the bright magic is the look of the game.

**Mood by act:** Act I is warm gold with green fill; Act II leans orange with heavier contrast; Act III is cold, with the key light dimmed and green candle light filling in.

## Materials — painted metal, leather, stone, wood

Every surface looks hand-painted, like a miniature: stylized physically based shading with painted detail on top. No photographic textures.

| Material | Treatment |
| --- | --- |
| Painted metal | Mid-tone base, dark recess wash, crisp light edge highlights. Gold is warm and buttery; iron is blue-grey; Infernal metal is blackened with glowing seams. |
| Leather | Warm brown, soft highlights, visible stitching and strap edges, slightly glossy where worn. |
| Stone | Grey with a faction tint, chipped edges, painted cracks, moss or ash in the recesses. |
| Wood | Visible grain painted in two or three tones, darkened ends, iron bands. Sylvan wood is alive: lighter, mossy, with leaves. |
| Cloth | Flat colour with simple folds, faction trim at the edges. |
| Bone | Off-white `#e6dcc4` with brown recesses. |

**Rules**
- Use edge highlighting on every hard edge. It is what makes small models read.
- Recesses are darker and slightly cooler than the base colour.
- Keep detail large. Anything smaller than about 2 px at 64 px disappears; paint it out.
- Each unit uses at most three main colours plus faction glow.

## UI — dark fantasy, gold accents, parchment

**Look**
- Dark, slightly warm panels framed in thin gold lines, like an illuminated war ledger in a candlelit tent.
- Panels have a subtle inner gold hairline and a soft drop shadow.
- Parchment is used for reading surfaces: event text, tooltips, the codex and reward screens. It is aged warm cream with burned edges, used sparingly so it stays special.
- Gold is for importance only: titles, borders of selected items, primary buttons and currency.

**Typography**

| Use | Font | Notes |
| --- | --- | --- |
| Titles, unit names, numbers | Cinzel | Engraved capitals feel; never for long text |
| Body, labels, tooltips | Alegreya Sans | Warm humanist sans, easy to read small |

Body text is 15–17 px and never below 13 px. Labels are sentence case. Avoid all-caps paragraphs.

**Components**
- Primary buttons: molten-gold gradient (`#e7bd62` to `#b07f26`) with dark text.
- Secondary buttons: dark leather tone with a gold border on hover.
- Danger: deep red `#8a2c24` border.
- Cards: rarity-coloured border and glow; the portrait sits on top and the name in Cinzel below.
- Icons: simple, thick-stroke glyphs (shield, star, dagger, bow, eye, axe, paw, skull, flame, leaf, sun) drawn in their trait colour. They must read at 16 px.

**Interface rules**
- Never place UI over the battle grid except health bars, damage numbers and banners.
- Every interactive element has a clear hover state and a visible keyboard focus outline in bright gold.
- Reduced-motion settings turn off decorative animation.

## Effects — bright, readable elemental effects

Effects are the brightest, most saturated things on screen. A player should know the damage type and the affected tiles at a glance.

**Element language** — colour and shape always match the damage type:

| Element | Colour | Shape language | Used by |
| --- | --- | --- | --- |
| Physical | White to gold `#fff2c4` | Arcs, slashes, sparks | Attacks, Cleave, Rend, charges |
| Magic | Violet `#b06bff` | Orbs, runes, swirls | Hex, Devour, Arcane Barrage |
| True damage | Pure white | Thin, sharp lines | Blood Rite, Eclipse, ward redirects |
| Fire | Orange to red `#ff7a2f` | Flames, embers, explosions | Fireball, Meteor, burns, Infernal |
| Nature | Lime green `#8fe35a` | Vines, leaves, petals | Snare, Rootwall, Bog Mend |
| Poison | Acid green `#8fe35a` | Clouds and bubbles | Miasma, poison |
| Holy | Pale gold `#ffe9a0` | Rays, halos, feathers | Heals, shields, Judgment |
| Death | Grave green `#9dff7a` | Smoke, skulls, rising wisps | Raise Dead, Grave Toll, Wail |
| Lightning | Ice blue `#9fd4ff` | Jagged chains, forks | Chain Lightning |
| Shadow | Purple `#c25bd6` | Smoke puffs, after-images | Shadowstep, Vanish, Pounce |

**Readability rules**
- Area effects must clearly mark their tiles. Telegraphed attacks (Meteor, Starfall, Grave Toll, Cinderfall) show a pulsing warning on the exact tiles before they land.
- Projectiles always travel from caster to target at the real flight time used by the simulation.
- Status effects use a small icon beside the unit plus a light tint on the model (orange flicker for burning, green tint for poison, greyed out for stunned).
- Effects never hide health bars, and no effect lasts longer than needed.
- Damage numbers: physical white, magic violet, crits large and gold, healing green, shields pale blue.
- Big moments (crits, meteors, boss phase changes) may add a short screen shake (no more than 300 ms) and a brief bloom flash.

## Animations — smooth, exaggerated, satisfying

Animation uses classic principles at a miniature scale: strong anticipation, a fast hit and a slow settle. Motion is exaggerated so it reads at a glance and at 4× speed.

**Timing** — these match the simulation and must not change, or the visuals will drift from the real combat:

| Action | Duration | Notes |
| --- | --- | --- |
| Walk one tile | 450 ms | Small hop with a squash on landing |
| Melee attack | 240 ms | Anticipation, lunge about 20% toward target, hold, return |
| Ranged attack | 240 ms | Small recoil away from target |
| Projectile flight | 90 ms per tile | Rounded to 100 ms steps |
| Dash, leap, charge | 140–220 ms | Stretch along the path, after-image trail |
| Blink | Instant | Shadow puff at start and end |
| Ability cast | 0.1–0.7 s wind-up per ability | Glow builds, cast bar fills, release flash |
| Telegraph | 0.6–1.0 s | Tiles pulse faster as impact nears |
| Death | 600–700 ms | Tilt, desaturate, shatter into faction-coloured shards |

**Feel**
- Squash and stretch on every jump and landing.
- A 2–3 frame hit pause on crits and heavy hits.
- Recoil on hit: a white flash and a small knockback wobble.
- Idle: gentle breathing bob and occasional weapon fidget, about 2–4 seconds per loop, staggered so units never move in sync.
- Spawns and summons rise from the ground with a ring of light; boss phase changes get a roar, a red flash and a shake.
- Everything scales with battle speed (1×, 2×, 4×) without losing the anticipation pose.

## Asset specifications

| Asset | Size and format | Notes |
| --- | --- | --- |
| Unit portrait | 512 × 512 PNG, transparent | Three-quarter bust, faction gradient background exported separately |
| Unit model / sprite | 256 × 256 per frame, PNG or WebP | Feet centred on the base, 8 % padding |
| Trait and relic icons | 64 × 64 SVG | 2–3 px strokes, single colour |
| Tiles | 128 × 64 isometric PNG | Seamless edges, low contrast |
| Effects | Sprite sheets or SVG/CSS | Additive blending, transparent background |
| UI frames | 9-slice PNG or SVG | Gold hairline at 1 px, scales cleanly |

**Naming:** `category_name_variant.ext`, in lowercase with underscores. Examples: `unit_bramble_2star.png`, `icon_trait_guardian.svg`, `fx_fireball_impact.png`, `tile_act1_stone_a.png`.

**Formats:** PNG, WebP or SVG for images; MP4 or WebM for video. No AVIF or HEIC.

## Do and don't

**Do**
- Test every unit as a black silhouette at 64 px.
- Keep the battlefield calmer than the units and the units calmer than the effects.
- Use faction and rarity colours exactly as listed.
- Paint highlights on edges; keep shapes chunky.

**Don't**
- Use realistic proportions, photographic textures or grime that muddies colour.
- Let effects cover health bars or hide which tiles are hit.
- Put bright or busy detail on the board tiles.
- Introduce new fonts, or gold for decoration that carries no meaning.
- Reuse a silhouette without a species, weapon or colour change.

## Review checklist

Before an asset is accepted:

- [ ] Reads clearly at in-game size (64 px units, 16 px icons)
- [ ] Silhouette is distinct from every unit that shares its class
- [ ] Uses the correct faction, rarity and trait colours
- [ ] Lit from the upper left with warm key light and a cool fill
- [ ] Materials look hand-painted, with edge highlights
- [ ] Effects use the correct element colour and shape language
- [ ] Animation timing matches the simulation table above
- [ ] Follows the size, format and naming rules
