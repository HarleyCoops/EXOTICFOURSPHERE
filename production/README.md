# Production record

This folder is the record of the run that made the film.

- Run: `20261205-032746-mnt-user-data-uploads-26114566-exotic-four-spher`, completed 5 December 2026, 03:47 UTC.
- Pipeline: [Math-To-Manim](https://github.com/HarleyCoops/Math-To-Manim) at commit `d0ab49fa73e887f51fd0568ba1667f109b9fde11`, not changed.
- Command: `python scripts/operate_mythos_chain.py <stages> --model claude-fable-5-2 --render -q h --companions paper,lean`
- Operator: a Claude Fable 5.2 session answered each stage. The harness checked each reply.
- Machine: a cloud Linux workspace with 2 CPU cores, set up with `scripts/bootstrap-render.sh` (Manim 0.22.1). Lean 4.33.1 and Mathlib `0df444a` were in the Lake project that `M2M_LEAN_PROJECT` named.

| File | Stage | Content |
|---|---|---|
| [`prompt.txt`](prompt.txt) | input | The production prompt, as given |
| [`01_intent.json`](01_intent.json) | intent | Core claim, audience, scope, the big zoom |
| [`02_knowledge_map.json`](02_knowledge_map.json) | cartographer | 16 concepts, their prerequisites and the spine |
| [`03_curriculum.json`](03_curriculum.json) | curriculum | 9 acts |
| [`04_math_dossier.json`](04_math_dossier.json) | math director | 33 formulas in LaTeX parts, the colour cast, the numbers |
| [`05_shot_list.json`](05_shot_list.json) | cinematographer | 118 shots |
| [`06_scene_spec.json`](06_scene_spec.json) | scene composer | Objects, timeline, constraints, acceptance checks |
| [`prompts/`](prompts/) | harness | The exact prompt that each stage received, and the prompts of the paper and Lean stages |
| [`mythos_scene.py`](mythos_scene.py) | codegen | `ExoticFourSpheresJourney`, one Manim `ThreeDScene` |
| [`validation.json`](validation.json) | harness | The static check of the scene |
| [`manifest.json`](manifest.json) | harness | The run manifest: stages, render, companions |
| [`lean_build.txt`](lean_build.txt) | harness | Output of `lake env lean Companion.lean` |

## Results in the manifest

- `status.outcome`: `film_ready`. Static check: passed.
- Render: quality `h` (1920 × 1080, 60 fps), exit code 0, 1,188.3 seconds, 327 animations, 443.65 seconds of film.
- Paper: static check passed; built with pdflatex; 9 pages; no undefined references.
- Lean: static check passed; built with `lake env lean`; 0 warnings; axioms `propext`, `Classical.choice`, `Quot.sound`.

The paths in `manifest.json` are paths in the cloud workspace.

## Before the recorded run

The first version of the scene was rendered at 480p on the production PC (Windows, Manim 0.22.1) with `manim -ql`. It ran without errors. A review of its frames found seven layout defects. The operator corrected them in the scene file and rebuilt the six stage replies, so that the dossier, the shot list and the scene agree. The files here are the corrected versions. The first versions are not kept.

## To change the film

See [Change the film: edit the agent files](../README.md#change-the-film-edit-the-agent-files) in the root README.

## To render the film again

```bash
git clone https://github.com/HarleyCoops/Math-To-Manim.git && cd Math-To-Manim
git checkout d0ab49fa73e887f51fd0568ba1667f109b9fde11
bash scripts/bootstrap-render.sh
.venv/bin/manim -qh /path/to/production/mythos_scene.py ExoticFourSpheresJourney
```

The scene uses the fonts Poppins and Lora. If they are not installed, Pango substitutes other fonts.

## Limits

- The harness checks form: JSON contracts, Python syntax, LaTeX structure. It does not judge the mathematics or the pictures.
- The Lean build checks only the statements in `Companion.lean`.
- No independent reviewer checked the film, the paper or the Lean file.
