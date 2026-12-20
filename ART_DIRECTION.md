# Hollow Crown — Art Direction

This is the reference document for all Hollow Crown artwork: characters, battlefield, interface, effects and animation. When a new asset and this document disagree, the document wins, or the document is updated first.

The style was set on 20 December 2026 by the six commander models (Aldric, Vexa, Grimble, Morrow, Kaela and Brother Osric): bright, saturated cartoon characters with toon shading and ink outlines, standing on a dark war table. Their renders in `art/blender/` are the visual reference for everything below.

## Direction at a glance

| Category | Direction |
| --- | --- |
| Characters | Bright, cartoon-style 3D fantasy miniatures |
| Environment | Isometric fantasy battlefield |
| Lighting | Warm directional light, magical glow |
| Materials | Flat toon colour in three light bands, dark ink outlines |
| UI | Dark fantasy, gold accents, parchment |
| Effects | Bright, readable elemental effects |
| Animations | Smooth, exaggerated, satisfying |

## Pillars

Every asset should serve these four ideas, in this order.

1. **Readable first.** Hollow Crown is a strategy game played on a small grid, often at 2× or 4× speed. A player must tell who is who, who is hurt and what just happened in under a second. Clarity beats detail every time.
2. **Toy soldiers come to life.** Units look like bright, chunky cartoon miniatures standing straight on the tiles of a candlelit war table. The fantasy is "my little army fights on its own."
3. **Dark table, bright characters.** The board and the world are dim and quiet. Characters are saturated and colourful, and gold, fire, holy light and spells are brighter still, so the eye always goes to the units and the action.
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

Each faction owns a palette that drives a unit's skin, cloth, trim and the colour of its eyes and magic. The background and glow columns are used by the interface and effects. On the models themselves the faction colours are pushed brighter, as in the cartoon palette table below.

| Faction | Background | Body | Trim | Glow | Character |
| --- | --- | --- | --- | --- | --- |
| Beast | `#3a2412` | `#6b4423` | `#c98a46` | `#ffb35c` | Fur, horn, bone, amber eyes |
| Undead | `#1f2a1d` | `#3b4436` | `#8fa37a` | `#9dff7a` | Bone, rusted iron, grave-green light |
| Infernal | `#3d0f0b` | `#5a1a12` | `#ff6a3d` | `#ffb03a` | Blackened metal, embers, cracked lava |
| Sylvan | `#163220` | `#2c4a2a` | `#7bd36a` | `#c6ff8a` | Bark, moss, leaves, living wood |
| Celestial | `#2b2a40` | `#4b4868` | `#f3e08a` | `#fff4c2` | White enamel, pale gold, sun emblems |

### Cartoon palette for models

The colours used on the six commander models. A unit leads with its faction colours, adds up to three accents and gold, and uses six to eight materials in all, each with a clear job.

| Faction | Main colours | Accents | Example |
| --- | --- | --- | --- |
| Beast | Ginger fur `#e8873a`, cream `#f7e4bd` | Teal `#1aa391`, plum `#5d3a9b`, red `#e0443c` | Grimble |
| Celestial | White enamel `#e9edf5`, royal blue `#3d5ad6` | Red plume `#e0443c`, chestnut `#8a4b26` | Aldric |
| Celestial (robes) | Cream `#f3ead6`, lavender `#8a7fd0` | Dawn orange `#ff9f43`, rope `#c9a36a` | Brother Osric |
| Infernal | Crimson `#c42a35`, char `#3a2034` | Ember `#ff7a2f`, flame `#ffb03a` | Vexa |
| Undead | Teal-green `#2e7a63`, bone `#efe4c8` | Purple `#7a4fd0`, grave glow `#9dff7a` | Morrow |
| Sylvan | Leaf green `#2f9e57`, lime `#9be35a` | Purple `#b34fd8`, silver `#eef2e6` | Kaela |

Shared colours: gold `#f0b83c`, coin gold `#ffd25e`, ink outline `#1c0f14`, ally team colour `#59c46a`, enemy team colour `#d8453a`.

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

## Characters — bright, cartoon-style 3D fantasy miniatures

Units are chunky cartoon miniatures brought to life: simple bold shapes, saturated colour and dark ink outlines.

**Proportions and shape**
- Cartoon scale: about 3.5 to 4 heads tall, with big heads, hands, feet and weapons so they read from above. The head is scaled up about 15% and tilted up and toward the board camera so the face always shows.
- Shapes are tapered and rounded, never plain blocks or plain balls: limbs taper, robes and coats flare, boots curl, cheek fur and hair stick out in tufts.
- One strong silhouette per unit, recognisable as a solid black shape at 64 px.
- Class sets the silhouette, faction sets the materials and colour:

| Class | Silhouette cue |
| --- | --- |
| Guardian | Broad pauldrons, large shield, helm with crest |
| Arcanist | Tall pointed hat or hood, staff topped with a glowing focus |
| Assassin | Deep hood, shadowed face with glowing eyes, twin blades |
| Ranger | Hood or cap, long bow held across the body |
| Mystic | Open hand holding a glowing light, flowing robe, a staff or lantern |
| Berserker | Horned helm, oversized axe, bare arms |

- Species adds the final read: wolf ears and snout, antlers and branches, horns, wings, beak masks, skulls, ghost tails. Two units that share a class and faction must differ in species, weapon or colour.

**No base**
- Models have no base, plinth or ground disc: the figure stands on nothing in Blender, and on the board's own tiles in the game. Story props belong on the figure (held, worn or hanging from it), not on the ground around it.
- Team is shown by the game, not the model: health bars and the side of the board.

**Star levels**
- 1★: base model.
- 2★: added trim and a brighter rarity glow.
- 3★: gold-leaf details, an extra accessory (cape, crown, rune) and a soft gold aura.

**Faces and expression**
- Big cartoon eyes: a white, a coloured iris (often glowing in the faction colour), a pupil and a white shine.
- Eyebrows set the mood: angled down toward the nose for stern or smug, raised in the middle for kind or worried. From the board camera the two brows need different angles to look symmetrical.
- One defining feature per character: whiskers, a moustache, a fang, a mask, a toothy skull grin.
- Expressions are bold and simple. No realistic detail.

**No halos or floating rings.** Holiness, magic and the Mystic class are shown with glowing hands, emblems, lanterns and effects, never with a ring around the head or body.

**Portraits** (shop cards, tooltips, codex, commander select) are head-and-shoulders crops of the model's render: 256 × 256 WebP with a transparent background. The game draws the faction gradient behind them.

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
- It casts soft, short shadows down and to the right, which anchor units to the tiles.

**Fill and rim**
- Cool, dim fill from the opposite side (`#3a4a6a`, about 20% strength) keeps shadows from going black.
- A thin rim light separates units from the dark table. Allies get a faint warm rim, enemies a faint red rim.

**Toon bands**
- Every model is lit in three hard-edged bands: a cool, purple-tinted shadow, the base colour, and a warm highlight. There are no soft gradients across a surface.
- Metal and gems add one small, hard white highlight.

**Magical glow**
- Emissive sources (eyes, weapons, spells, runes, emblems) are the brightest elements on screen and should bloom lightly.
- Glow takes the faction or element colour. It never washes out a unit's silhouette.
- Ambient light stays low (about 15%). The contrast between the dim world and the bright magic is the look of the game.

**Mood by act:** Act I is warm gold with green fill; Act II leans orange with heavier contrast; Act III is cold, with the key light dimmed and green candle light filling in.

## Materials — flat toon colour, ink outlines

Every surface is one flat colour shaded in the three toon bands, with a dark ink outline around each part. No photographic textures, no painted grime, no soft gradients.

| Material | Treatment |
| --- | --- |
| Metal | White enamel, blue steel or gold, each with a small hard highlight. Infernal metal is char-dark with glowing ember seams. |
| Leather | Warm brown `#7a4a2a` to `#8a4f2a`, a faint highlight. |
| Cloth | Saturated flat colour with a contrasting trim ring or hem in gold or the faction accent. |
| Fur and hair | Flat colour with a few darker stripes or tufts; cream on the muzzle, chest and tail tip. |
| Stone | Grey with a faction tint; white stone on Celestial gear, basalt with lava seams on Infernal gear. |
| Wood | Warm brown, smooth, gold fittings at the ends. |
| Bone | Off-white `#efe4c8`. |
| Glow | Emissive in the faction glow colour: eyes, flames, lanterns, coins, gems. |

**Ink outlines**
- Colour `#1c0f14`, drawn as a slightly larger dark shell behind each part (an inverted hull).
- Thickness scales with the part: about 0.0025 to 0.007 of a tile.
- Tiny details (pupils, emblems, buckles, rims, sparks) get no outline, so they stay crisp.

**Rules**
- Keep detail large. Anything smaller than about 2 px at 64 px disappears; leave it out.
- Faction colours lead; up to three accents plus gold; six to eight materials per unit.
- In Blender the bands come from a Shader to RGB toon material. That does not export to GLB, so game models are exported with flat colours and the game rebuilds the bands (MeshToonMaterial) and the outlines.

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
| Holy | Pale gold `#ffe9a0` | Rays, sun bursts, feathers | Heals, shields, Judgment |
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

**Clips** — every 3D character has the same seven, named exactly so the game finds them:

| Clip | Plays on | Length to author |
| --- | --- | --- |
| Idle | Nothing else happening; loops | 2–4 s |
| Move | Moving between tiles; loops | 0.45 s per cycle |
| Attack | A normal attack | 0.4 s, contact at 0.24 s |
| Special | Casting the unit's ability | Windup to match the ability, then about 0.4 s release |
| Hit | Taking damage; plays over other clips | 0.2 s |
| Death | Dying; holds the last frame | 0.6–0.7 s |
| Victory | Battle won; loops after one play | 1–2 s |

The root bone stays in place in every clip; the game moves the unit between tiles. The game stretches each clip to the exact length of the event that triggered it.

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
| Unit portrait | 256 × 256 WebP, transparent | Head-and-shoulders crop of the 1024 px render; the game adds the faction gradient |
| Unit render | 1024 × 1024 PNG, transparent | From the board camera: orthographic, looking from front-right and above |
| Unit model | GLB (binary glTF) | Under 6,000 triangles (bosses 12,000); under 2 MB; flat-colour materials or one 512 px atlas |
| Unit rig | Shared Blender armature | `biped_large`: 22 bones (root, hips, 2 spine, neck, head; per side shoulder, upper arm, forearm, hand, thigh, shin, foot; `prop_L`, `prop_R`) |
| Trait and relic icons | 64 × 64 SVG | 2–3 px strokes, single colour |
| Tiles | 128 × 64 isometric PNG | Seamless edges, low contrast |
| Effects | Sprite sheets or SVG/CSS | Additive blending, transparent background |
| UI frames | 9-slice PNG or SVG | Gold hairline at 1 px, scales cleanly |

**Scale and orientation:** 1 Blender unit = 1 board tile. There is no base. The feet rest at z = 0.062 (the game lowers models by that much so they stand on its tiles); the figure is about 1.0 to 1.05 tall and faces −Y in Blender.

**Naming:** `category_name_variant.ext`, in lowercase with underscores, using the game's unit id. Examples: `unit_paladin.glb`, `unit_grimble_portrait.webp`, `icon_trait_guardian.svg`, `fx_fireball_impact.webp`, `env_act1_tiles.glb`.

**Formats:** GLB for 3D models; PNG, WebP or SVG for images; MP4 or WebM for video. No AVIF or HEIC.

**Pipeline:** models are built by script in Blender with the shared toon kit (`art/blender/kit/`), following the `hollow-crown-model` skill. Sources live in `art/`; only finished exports go in `assets/`.

## Do and don't

**Do**
- Test every unit as a black silhouette at 64 px.
- Keep the battlefield calmer than the units and the units calmer than the effects.
- Use faction and rarity colours exactly as listed.
- Keep shapes chunky and tapered, colours bright and outlines on.
- Put the big prop (shield, staff, banner) on the viewer's left so it frames the body instead of hiding it.

**Don't**
- Use realistic proportions, photographic textures or grime that muddies colour.
- Put halos or floating rings on characters.
- Put a base, plinth or ground disc under a model.
- Build characters from plain blocks or plain spheres.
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
- [ ] Toon bands and ink outlines on every part except tiny details
- [ ] Face readable from the board camera, with the intended mood
- [ ] Effects use the correct element colour and shape language
- [ ] Animation timing matches the simulation table above, and all seven clips are present and named correctly
- [ ] No base, halo or floating ring
- [ ] Follows the size, format and naming rules
