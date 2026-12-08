#!/usr/bin/env python3
"""The Milo Animation Formula — Scene-Locked.

A handover-ready formula a studio can hand to any model: a locked
character sheet, a locked look, a locked sound bed, and a scene-by-scene
prompt set for "Milo the Orange Cat and the Rain Lantern" — from the
first rainy street to the lantern light.

Deterministic: stdlib only, no randomness, no I/O, no clock. The same
run always prints the same formula.
"""

# ---------------------------------------------------------------------------
# 1. CHARACTER SHEET — locked for every scene, every shot, every model.
# ---------------------------------------------------------------------------
MILO = {
    "name": "Milo",
    "species": "orange tabby cat, short-haired, adult, small build",
    "coat": "warm ginger orange #E8823A base, cream belly #F6D9A8, "
            "dark ginger stripes #B45A1B on forehead (M-mark), back and tail",
    "eyes": "large round amber eyes #D98E1F, black slit pupils, "
            "white catchlight upper-left, never blue, never green",
    "nose_ears": "rose-pink nose #D96A6A, pink inner ears, "
                 "small triangular ears with dark tips",
    "proportions": "head 1 unit, body 1.6 units, tail 1.2 units, "
                   "tail tip cream, paws small and rounded",
    "personality": "curious but cautious, slow blinks, ears forward when "
                   "hopeful, ears flat only in the storm scene",
    "never": ["no long fur", "no collar", "no clothes", "no human face",
              "no extra limbs", "no colour change between scenes"],
}

LANTERN = {
    "name": "the Rain Lantern",
    "shape": "round paper lantern, 22 cm diameter, warm rice-paper skin",
    "light": "amber core #FFB347, glow radius soft, flickers only in Scene 5",
    "handle": "thin dark bamboo handle, Milo carries it by the handle "
              "in his mouth or hooked on one paw — never floating alone",
    "rule": "the lantern is the ONLY warm light source in the film; "
            "everything else is cool rain blue",
}

# ---------------------------------------------------------------------------
# 2. THE LOOK — locked palette, light, camera and motion.
# ---------------------------------------------------------------------------
LOOK = {
    "palette": {
        "rain blue": "#1E3A5F", "wet asphalt": "#2A2F38",
        "neon sign teal": "#2EC4B6", "lantern amber": "#FFB347",
        "Milo ginger": "#E8823A", "cream highlight": "#F6D9A8",
    },
    "lighting": "cool blue moonlight + wet reflections everywhere; "
                "one warm amber pool around the lantern; no other warm light",
    "camera": "16:9, 24 fps, locked-off or slow push-in only, "
              "eye-level with Milo (low angle), shallow depth of field",
    "motion": "rain falls at a constant rate, never speeds up; "
              "Milo moves in small careful steps; no fast cuts",
    "texture": "soft painterly render, visible rain streaks, "
               "puddle reflections mirror the lantern glow",
}

# ---------------------------------------------------------------------------
# 3. TOOLCHAIN + SETTINGS — concrete enough to follow.
# ---------------------------------------------------------------------------
TOOLCHAIN = [
    ("Storyboard / animatic", "Krita or Storyboard Pro, 6 panels, "
     "one per scene, locked before any generation"),
    ("Image model", "any consistent-character image model; "
     "seed LOCKED per scene (see SCENES), character sheet pasted verbatim "
     "into every prompt, reference image = Scene 1 approved frame"),
    ("Video model", "image-to-video, 24 fps, 5 s per shot, "
     "motion strength low (0.25-0.35), camera push-in only"),
    ("Sound", "recorded rain bed (see SOUND), foley for paws and lantern, "
     "no dialogue, no music until Scene 6"),
    ("Edit", "DaVinci Resolve or CapCut, cross-dissolve 12 frames "
     "between scenes, colour grade: lift blues, protect amber"),
]

SETTINGS = {
    "aspect": "16:9", "fps": 24, "total_runtime": "30-36 seconds",
    "shot_length": "5-6 seconds per scene", "transition": "12-frame cross-dissolve",
    "seeds": "locked per scene — changing a seed changes the scene, "
             "never change it mid-film",
    "consistency_check": "after each scene, compare against the Scene 1 "
                         "approved frame: coat colour, eye colour, lantern "
                         "shape, palette. Mismatch = regenerate, never patch",
}

# ---------------------------------------------------------------------------
# 4. SOUND DESIGN — one rain bed, layered per scene.
# ---------------------------------------------------------------------------
SOUND = {
    "bed": "continuous soft rain, -18 dB, same recording all 6 scenes, "
           "never restarts between scenes",
    "scene_layers": {
        1: "distant traffic hum, single thunder rumble at 0:03",
        2: "dripping from awning, Milo's soft mew (once)",
        3: "lantern ignites: soft paper rustle + warm chime, rain quiets -3 dB",
        4: "paw steps in puddles, lantern creak, rain steady",
        5: "wind gusts, rain louder +4 dB, lantern flicker crackle",
        6: "rain fades to drizzle, first birdsong, one warm piano note",
    },
    "rule": "no dialogue, no narration; the lantern chime is the only "
            "melodic sound before Scene 6",
}

# ---------------------------------------------------------------------------
# 5. SCENE-BY-SCENE BREAKDOWN — 6 scenes, each with its own prompt.
# ---------------------------------------------------------------------------
SCENES = [
    {
        "n": 1, "title": "First Rainy Street", "seed": 101,
        "duration": "5 s", "shot": "wide, low angle, Milo small in frame",
        "story": "Milo alone on a wet street at night, rain falling, "
                 "neon signs reflected in puddles. He looks up.",
        "prompt": "16:9 cinematic frame, orange tabby cat Milo "
                  "(warm ginger #E8823A coat, cream belly, amber eyes, "
                  "M-mark on forehead, small build) alone on a wet city "
                  "street at night, heavy rain, neon teal signs reflected "
                  "in puddles, cool blue moonlight, painterly soft render, "
                  "low eye-level angle, shallow depth of field, "
                  "Milo small in frame looking up",
        "sound": SOUND["scene_layers"][1],
        "transition_out": "12-frame cross-dissolve",
    },
    {
        "n": 2, "title": "Alley Shelter", "seed": 202,
        "duration": "5 s", "shot": "medium, Milo under an awning",
        "story": "Milo shakes rain off under a shop awning and finds "
                 "the unlit paper lantern tucked in a crate.",
        "prompt": "16:9 cinematic frame, orange tabby cat Milo "
                  "(warm ginger #E8823A coat, cream belly, amber eyes, "
                  "M-mark on forehead, small build) shaking rain off "
                  "under a dark shop awning, discovering a round unlit "
                  "paper lantern in a wooden crate, cool blue rain light, "
                  "painterly soft render, low eye-level angle",
        "sound": SOUND["scene_layers"][2],
        "transition_out": "12-frame cross-dissolve",
    },
    {
        "n": 3, "title": "The Lantern Lights", "seed": 303,
        "duration": "6 s", "shot": "close-up, lantern ignites",
        "story": "Milo touches the lantern with one paw; warm amber "
                 "light blooms, the first warm colour in the film.",
        "prompt": "16:9 cinematic frame, close-up, orange tabby cat Milo "
                  "(warm ginger #E8823A coat, cream belly, amber eyes, "
                  "M-mark on forehead) touching a round paper lantern "
                  "with one paw, lantern igniting with warm amber glow "
                  "#FFB347, amber light pooling on wet ground, cool blue "
                  "rain around it, painterly soft render, shallow depth "
                  "of field",
        "sound": SOUND["scene_layers"][3],
        "transition_out": "12-frame cross-dissolve",
    },
    {
        "n": 4, "title": "Lantern Walk", "seed": 404,
        "duration": "6 s", "shot": "tracking, Milo walks with lantern",
        "story": "Milo carries the lantern by its bamboo handle through "
                 "the rainy street; puddles mirror the amber glow.",
        "prompt": "16:9 cinematic frame, tracking shot, orange tabby cat "
                  "Milo (warm ginger #E8823A coat, cream belly, amber "
                  "eyes, M-mark on forehead, small build) walking through "
                  "a rainy night street carrying a round paper lantern "
                  "by its bamboo handle in his mouth, amber glow "
                  "reflected in puddles, cool blue rain, painterly soft "
                  "render, low eye-level angle, slow push-in",
        "sound": SOUND["scene_layers"][4],
        "transition_out": "12-frame cross-dissolve",
    },
    {
        "n": 5, "title": "The Storm Peak", "seed": 505,
        "duration": "6 s", "shot": "medium-wide, wind and rain",
        "story": "Wind gusts, rain hammers down, the lantern flickers "
                 "and nearly dies. Milo shields it with his body.",
        "prompt": "16:9 cinematic frame, orange tabby cat Milo "
                  "(warm ginger #E8823A coat, cream belly, amber eyes, "
                  "M-mark on forehead, small build, ears flat) shielding "
                  "a flickering round paper lantern with his body in a "
                  "rain storm, wind-blown rain streaks, lantern amber "
                  "glow #FFB347 dimming but alive, cool blue night, "
                  "painterly soft render, low eye-level angle",
        "sound": SOUND["scene_layers"][5],
        "transition_out": "12-frame cross-dissolve",
    },
    {
        "n": 6, "title": "Dawn Light", "seed": 606,
        "duration": "6 s", "shot": "wide, warm dawn",
        "story": "Rain softens to drizzle, dawn breaks, the lantern's "
                 "glow meets the first sun. Milo sits calm, home.",
        "prompt": "16:9 cinematic frame, wide shot, orange tabby cat Milo "
                  "(warm ginger #E8823A coat, cream belly, amber eyes, "
                  "M-mark on forehead, small build) sitting calmly beside "
                  "a glowing round paper lantern at dawn, rain softening "
                  "to drizzle, warm morning light meeting amber lantern "
                  "glow #FFB347, wet street reflecting gold, painterly "
                  "soft render, low eye-level angle, slow push-in",
        "sound": SOUND["scene_layers"][6],
        "transition_out": "end card: title + lantern glow fade to white",
    },
]

# ---------------------------------------------------------------------------
# 6. PROMPT TEMPLATE — the reusable block every scene prompt is built from.
# ---------------------------------------------------------------------------
PROMPT_TEMPLATE = (
    "16:9 cinematic frame, {shot}, orange tabby cat Milo "
    "(warm ginger #E8823A coat, cream belly #F6D9A8, amber eyes #D98E1F, "
    "M-mark on forehead, small build, rose-pink nose), {action}, "
    "{lantern_state}, cool blue rain light #1E3A5F with amber lantern glow "
    "#FFB347 as the only warm light, painterly soft render, low eye-level "
    "angle, shallow depth of field, seed {seed}"
)


def print_section(title):
    print("=" * 68)
    print(title)
    print("=" * 68)


def main():
    print("THE MILO ANIMATION FORMULA")
    print("Milo the Orange Cat and the Rain Lantern")
    print("Scene-locked formula: character, look, sound, workflow.")
    print()

    print_section("1. CHARACTER SHEET — MILO (LOCKED)")
    for key, value in MILO.items():
        print(f"- {key}: {value}")
    print()
    print_section("2. THE LANTERN (LOCKED PROP)")
    for key, value in LANTERN.items():
        print(f"- {key}: {value}")
    print()
    print_section("3. THE LOOK (LOCKED)")
    print("Palette:")
    for name, hexcode in LOOK["palette"].items():
        print(f"  - {name}: {hexcode}")
    for key in ("lighting", "camera", "motion", "texture"):
        print(f"- {key}: {LOOK[key]}")
    print()
    print_section("4. TOOLCHAIN + SETTINGS")
    for tool, detail in TOOLCHAIN:
        print(f"- {tool}: {detail}")
    print()
    for key, value in SETTINGS.items():
        print(f"- {key}: {value}")
    print()
    print_section("5. SOUND DESIGN")
    print(f"- rain bed: {SOUND['bed']}")
    print(f"- rule: {SOUND['rule']}")
    for n, layer in SOUND["scene_layers"].items():
        print(f"- scene {n}: {layer}")
    print()
    print_section("6. PROMPT TEMPLATE (REUSABLE)")
    print(PROMPT_TEMPLATE)
    print()
    print("How to use it: fill {shot}, {action}, {lantern_state}, {seed} "
          "from the scene table below. Never edit the locked blocks.")
    print()
    print_section("7. SCENE-BY-SCENE BREAKDOWN")
    for s in SCENES:
        print(f"Scene {s['n']}: {s['title']} "
              f"(seed {s['seed']}, {s['duration']}, {s['shot']})")
        print(f"  Story: {s['story']}")
        print(f"  Prompt: {s['prompt']}")
        print(f"  Sound: {s['sound']}")
        print(f"  Transition out: {s['transition_out']}")
        print()
    print_section("8. CONSISTENCY LOCK — THE CHECK THAT KEEPS IT STABLE")
    print("- Approve Scene 1 frame first; it is the reference for all scenes.")
    print("- Every prompt pastes the Milo block verbatim; no paraphrasing.")
    print("- One warm light only: the lantern. If a frame has a second warm")
    print("  light, regenerate it. Exception: Scene 2, where the lantern is")
    print("  still unlit — that scene has NO warm light at all, which is")
    print("  exactly what makes Scene 3's ignition land.")
    print("- One rain bed, one recording, all six scenes; never restart it.")
    print("- Locked seeds per scene; a changed seed means a new scene,")
    print("  never a mid-film fix.")
    print("- After each scene: coat, eyes, lantern shape, palette vs Scene 1.")
    print("  Any mismatch = regenerate, never patch in the edit.")
    print()
    print_section("9. HANDOVER CHECKLIST (STUDIO SIGN-OFF)")
    print("[ ] Scene 1 frame approved as the character reference")
    print("[ ] All 6 seeds locked (101, 202, 303, 404, 505, 606)")
    print("[ ] Rain bed recorded once, -18 dB, reused in every scene")
    print("[ ] Lantern chime recorded; no dialogue anywhere")
    print("[ ] Grade check: blues lifted, amber protected, no second warm light")
    print("[ ] Final watch-through: Milo's coat, eyes and lantern identical")
    print("      in Scene 1 and Scene 6")
    print()
    print("Formula complete. 6 scenes, 34 seconds (5+5+6+6+6+6), one cat,")
    print("one rain, one warm light — locked from the first street to dawn.")


if __name__ == "__main__":
    main()
