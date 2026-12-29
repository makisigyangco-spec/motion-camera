# Journal

How this project was made and learned, mistakes included. The first part records what happened. The *In my words* parts are mine to write.

## Part 1: Building it

### 29 December 2026: from an idea to my phone in one evening

The first version was built with an AI tutor (Claude). It wrote most of the code. I chose what to build, tried it and asked for changes.

| Step | What happened |
| --- | --- |
| 1. Only motion | A short Python program that subtracts one frame from the next |
| 2. More ways of seeing | I asked for a still-only mode and colours that change with speed |
| 3. Ghost trails | I suggested borrowing onion skinning from animation |
| 4. Web app | Rewritten in JavaScript so it could run on a phone |
| 5. On my iPhone | Published with GitHub Pages, and it worked |

**What went wrong**

- **I asked for a "delay" and got the wrong thing.** The whole video ran late. I wanted the glowing pixels to stay visible for longer. Naming onion skinning made it clear.
- **My phone could not reach the app.** I typed `http://localhost:8000` into it. That address means "this same device", so the phone was looking for the app on itself.
- **Speed mode was too slow.** It compared too many positions. It now checks fewer pixels and gives up early on bad matches.

**What I learned:** why `localhost` failed. As I explained it that evening: "the web was only ever open to that same device".

**In my words**

- Why I wanted to make this:
- The best moment:
- The most frustrating moment:

## Part 2: Learning it

For each concept I write an outline, then pseudocode. Then I get the syntax I need, write the code myself, and refine it with my tutor. My attempts go in the `learning/` folder.

| Concept | Outline | Pseudocode | Code | I can explain it to anyone |
| --- | --- | --- | --- | --- |
| A picture is a grid of numbers | | | | |
| Showing the camera on a web page | | | | |
| Only motion | | | | |
| Only still | | | | |
| Trails | | | | |
| Colour by speed | | | | |
| The whole app from a blank file | | | | |

Entries go below, newest last.
