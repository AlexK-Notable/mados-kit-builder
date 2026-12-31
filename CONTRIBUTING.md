# Contributing

Thank you for wanting to help. This is a small community project for people who build
with [MADOS](https://www.mados3d.com/); it is not run by MADOS 3D.

## Ways to help that need no code

- **Tell us where the builder is wrong about a joint.** If two parts go together in your
  hands and the builder refuses them, or the builder allows something that does not fit,
  open an issue with the part numbers and, if you can, a photo. Printed evidence settles
  these; most of the joiner rules came from test prints.
- **Share a build.** Build > Save to a file gives a small file that can be attached to an
  issue. Good ones can become examples in the Build menu.
- **Say what confused you.** The builder is meant for beginners. If a message or a button
  did not make sense, that is a fault worth reporting.

## Getting set up

To run the builder you need Python 3 and a browser:

    python3 serve.py

To run the quick tests you need Node 20 or newer, and nothing else:

    node --test tests/app/*.test.mjs

To make parts you also need the Python packages, and to rebuild the data all of the author's
files, most of which are not kept here. Printables only gives them to a person in a web browser, so
the last command lists the pages to download from and how to put the files in place:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt
    .venv/bin/python tools/fetch_upstream.py --step-only

`AGENTS.md` explains how the code is arranged and the rules it keeps to. Please read
"What must stay true" there before changing how parts join.

## Sending a change

1. Make a branch and keep the change to one subject.
2. Run the checks that fit the change:

   | You changed | Run |
   |---|---|
   | anything in `app/` | `node --test tests/app/*.test.mjs` |
   | the interface | also the browser checks (`tools/browser_smoke.js`), and retake the README pictures if it looks different (`tools/screenshots.js`) |
   | the service worker, `offline.js` or `tools/publish.py` | also the published-copy check (`tools/browser_offline.js`) |
   | the mesh format | both readers together (`src/mados_kit/meshfile.py`, `app/mesh.js`), then `tools/refresh_data.py` |
   | the joint rule, a generator or a part's joints | also `tools/check_kit.py`, and rebuild the parts involved with `tools/build_app_data.py NAME...` |
   | blocks, twist blocks or covers | also `tools/build_tiles.py` |
   | how a part is made at another joint strength, or a part that has plugs | also `tools/build_patches.py`, then `tools/check_strength.py` |
   | the print plates | `node --test tests/app/plate.test.mjs`, and open a plate in a slicer |

3. Open a pull request. Say what changed for someone using the builder, and how you
   checked it. For a joint rule, say what the evidence is: a measurement, the author's
   file, or a print.

The quick tests also run on every push and pull request.

## Style

- Comments say why, in plain words. Numbers say where they came from.
- Text on screen is written for someone who has never seen the system before.
- No new dependencies in `app/`: it is a static page that any host can serve.
- Do not commit more of the author's files (`upstream/MADOS-*`) than the ones already here, or anything personal.

## Licence

This project is dedicated to the public domain under [CC0 1.0](LICENSE). By contributing
you agree that your contribution is released on the same terms.
