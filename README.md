# The Milo Animation Formula

![make.fun](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)
![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rayarvan77/milo-animation-formula/rank.svg)
![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/rayarvan77/milo-animation-formula/reward.svg)

A scene-locked animation formula for **Milo the Orange Cat and the Rain Lantern** — built for the [make.fun bounty](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d).

## What this is

Most animation prompts drift. The cat changes colour in scene three, the lantern
glows differently in scene five, the rain sounds like a different storm every
cut. This formula fixes that by locking everything that matters *before* any
frame is generated, then handing the studio one reusable prompt template plus a
scene table that fills it in. Run `python3 main.py` and the whole formula prints
out: character sheet, look, toolchain, sound design, template, and all six
scene prompts.

## The character lock

Milo is not "an orange cat". He is a small short-haired ginger tabby with a
warm ginger coat (`#E8823A`), a cream belly (`#F6D9A8`), dark ginger stripes
including the M-mark on his forehead, large round amber eyes (`#D98E1F`) with a
white catchlight in the upper left, a rose-pink nose, and a cream-tipped tail.
His proportions are fixed — head 1 unit, body 1.6, tail 1.2 — so no model can
stretch him into a different cat. The sheet also lists what Milo never is: no
long fur, no collar, no clothes, no colour change between scenes. Every scene
prompt pastes this block verbatim; paraphrasing is banned, because paraphrase
is where drift creeps in.

## How consistency survives six scenes

Four locks hold the film together. First, **one reference frame**: Scene 1 is
approved before anything else is generated, and every later scene is compared
against it — coat, eyes, lantern shape, palette. A mismatch means regenerate,
never patch in the edit. Second, **locked seeds**: each scene has its own seed
(101, 202, 303, 404, 505, 606) and changing a seed mid-film is treated as
making a new scene. Third, **one warm light**: the lantern is the only warm
light source in the entire film; everything else is cool rain blue. Scene 2 is
the deliberate exception — the lantern is still unlit there, so the film has no
warm light at all until Scene 3, which is exactly why the ignition lands.
Fourth, **one rain bed**: a single rain recording at -18 dB runs through all
six scenes and is never restarted, so the storm sounds like one night, not six
different ones.

## The Rain Lantern look

The visual rule is simple enough to remember and strict enough to enforce:
cool blue moonlight and wet reflections everywhere, one warm amber pool around
the lantern. The palette is six colours — rain blue, wet asphalt, neon teal,
lantern amber, Milo ginger, cream highlight — and the grade protects the amber
while lifting the blues. Camera stays low at Milo's eye level, moves only in
slow push-ins, and every scene is 5–6 seconds joined by a 12-frame
cross-dissolve. Rain falls at a constant rate; Milo moves in small careful
steps; nothing fast-cuts.

## Sound design

There is no dialogue and no narration. The rain bed carries the film, and each
scene adds exactly one layer: distant traffic and a single thunder rumble in
Scene 1, dripping from the awning and one soft mew in Scene 2, a paper rustle
and a warm chime when the lantern ignites in Scene 3, paw steps in puddles in
Scene 4, wind gusts and a flicker crackle as the storm peaks in Scene 5, and
finally drizzle, first birdsong and a single piano note at dawn in Scene 6.
The lantern chime is the only melodic sound before the last scene, so the
audience learns to listen for it.

## Scene summaries

1. **First Rainy Street** — Milo alone on a wet street at night, small in
   frame, looking up as the rain falls and neon reflects in puddles.
2. **Alley Shelter** — Milo shakes rain off under an awning and finds the
   unlit paper lantern tucked in a crate.
3. **The Lantern Lights** — One paw touches the lantern; warm amber blooms
   for the first time and the film changes colour temperature.
4. **Lantern Walk** — Milo carries the lantern by its bamboo handle through
   the street while puddles mirror the amber glow.
5. **The Storm Peak** — Wind and hammering rain nearly kill the flame; Milo
   shields the lantern with his body, ears flat.
6. **Dawn Light** — Rain softens to drizzle, dawn breaks, lantern glow meets
   morning sun, and Milo sits calm. Home.

## Run it

```bash
python3 main.py
```

Python 3.13 standard library only, no dependencies, no network, no randomness.
The output is deterministic — run it twice and it prints byte-identical text.

## License

MIT — see [LICENSE](LICENSE).
