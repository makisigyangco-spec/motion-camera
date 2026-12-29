# Motion camera

A camera that shows only what changes: birds flying, flowers swaying. Anything still goes black.

## Current step

**Phase 1 (build) is done.** `index.html` runs on the student's iPhone through GitHub Pages. It must stay at the top of the repository, or the published link breaks.

**Phase 2 (learn) is next.** Follow the loop in the root `CLAUDE.md`. Start with "a picture is a grid of numbers", then follow the table in `docs/JOURNAL.md`. So far they have explained only `localhost` back.

**Phase 3 (share):** the documentation, journal and slides exist as first versions. The student still needs to fill in the *In my words* parts of the journal, and put their own story on the "Why I made it" slide.

## Good to know

- `python/step1_see_motion.py` shows motion only. `python/step2_modes.py` adds the modes and trails.
- Speed mode uses block matching in the app, but optical flow in Python.
- To test on a laptop, run `python -m http.server 8000 --bind 127.0.0.1` in this folder and open http://localhost:8000.

## Later

An ESP32 version, to put it inside an art piece. The student owns a board. Ask which one, and whether it has a camera, before planning.
