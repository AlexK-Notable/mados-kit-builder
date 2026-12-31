# MADOS kit builder

A builder for [MADOS](https://www.mados3d.com/), the open (CC0) 3D-printed building
block system by MADOS 3D. Drag parts into a scene, let go, and they snap together by the
system's own joint rules. When the build is done, the builder tells you how many of each
part to print and hands you the files.

**[Try it in your browser](https://alexk-notable.github.io/mados-kit-builder/)**: nothing to
install, and it keeps working without a connection once it has been opened.

![The builder with a frame corner in it, one brace selected](docs/builder.png)

This is an unofficial community project. It is not made or endorsed by MADOS 3D.

## Use it

The quickest way is the [copy on the web](https://alexk-notable.github.io/mados-kit-builder/).
To run it on your own computer you need Python 3 and a current browser. Nothing has to
be installed.

    python3 serve.py

opens the builder at http://127.0.0.1:8377/. The `app/` folder is a plain static web
page, so any web host can serve it as it is. `python3 tools/publish.py _site` makes a
copy that does more for visitors: see "On a web host" below.

**Building.** Drag a part out of the list, or click it to stand it on the floor. Hold it
over another part: a green outline shows where it will go, and if it cannot go there the
builder says why. Let go and it snaps in.

![A bar held over two joiners, with a green outline where it will snap and a note saying it makes two joints](docs/snapping.png)

- While holding a part, `R` or the mouse wheel spins it to the next way it fits, and `F`
  tips it over. `Esc` puts it back.
- A part held near several joiners takes the place that joins the most of them, so a bar
  laid across two posts closes the frame. Pointing through a gap in the build finds the
  parts around the gap, not the floor behind it.
- Green rings mark the free plugs a held part can join. Plain blocks only have sockets,
  so two of them need something between: the builder says so, and points at the parts
  that do it.
- Drag a placed part to move it. `Shift` brings everything joined to it; `Alt` carries
  off a copy. Dragging a part back onto the list removes it.
- Click a part to see what it is, how big it is and what it weighs, and to copy, turn,
  tip, lift or remove it. "Turn in place" (`T`) turns one joined part in its joint.
  Hinges and wrap covers show buttons to swing or fold them. A joiner that is selected
  shows through the blocks around it.
- Shadows on the floor show how high a part is. If taking a part out leaves others in
  the air, the builder says so and sets them down in one press.
- To act on several parts at once, press **Select** (or hold `Shift`) and drag a box over
  empty space: every part whose middle is inside it is selected. `Shift`-click adds one
  part or takes it out, `Ctrl`+`A` selects everything, and `Shift`-click on a row of the
  parts list selects every part of that row. The panel then sets their joint strength
  together, or removes them.
- Without a mouse: `[` and `]` step through the placed parts, `Enter` on a part in the
  list joins one onto the selected part, and `N` moves it to the next place it fits.
- The search box knows sizes ("40mm", "20x60"), part numbers ("20KG") and everyday words
  ("lid", "connector", "bracket").
- Undo and redo cover everything. The build is kept in the browser as you go.

**Threads that meet.** Every face of a block has a threaded opening in its middle, and
the author cuts a small notch on its edge: the threads of two blocks only continue in
each other when their notches point the same way, which is what lets a grub joiner or an
M8 rod pass from block to block. A plain block looks the same turned 24 ways, so the
builder minds this for you. A part that can be turned without changing what it is or
where it stands is put down the way that lines its threads up with the build. Every
joiner that slides into an opening has a small tab for that notch, and is put in with its
tab in it: a threaded nut goes in one way only. A grub joiner is refused, with the reason,
between two parts whose threads cannot meet. Select a part and an orange dot marks each
of its notches; when you assemble, put them on the same side, as the builder has them.

**Joint strength.** The author publishes every part that grips at ten strengths, 0
(loosest) to 9, and recommends one for each part: 1 for a short twist block, 4 for a
200 mm one. The builder starts every part at the strength he recommends. Which strength
suits a printer and a filament is usually a step or two either side of that, the same way
for every part, so a build has one setting, **Joint strength**: "As recommended", "1
tighter", "2 looser". A part, or several selected together, can be given a strength of
its own for a joint that has to hold harder (`+` and `-`). The parts list shows the
strength of every part, and a part used at two strengths gets two rows. "Print a test
first" opens a small set of the same joints at several strengths to try on your printer.

Every strength is the author's own: his plug shapes for that strength are put on the
part in place of the ones it is kept with, and wherever his file of that strength differs
besides (the strength number engraved on the part, above all) that piece of his file is
set in. Every part at every strength is checked against his own file. Joiners, which grip with bumps and threads of their
own, use his file of that strength whole.

**Printing.** "Download for printing" shows how many of each part to print, about how
much filament that is, and which parts want finer layers, then gives a zip with:

- print plates: 3MF files with every part laid out on a bed of the size you pick, each
  as many times as the build needs, ready to open in a slicer. Parts that want finer
  layers get plates of their own;
- one STL for each kind of part at each strength, named the way the author names his
  (`MADOS-20AA-1`), for laying out yourself;
- a parts list with the author's print advice, and the build itself so it can be opened
  again.

![The list of what to print, with sizes and layer heights](docs/print-list.png)

**Keeping and sharing.** The Build menu saves a build to a file and opens it again,
copies a link that carries the whole build, saves a picture of the view, and opens four
small example builds, each with notes on what to look at. A build can be given a name,
which goes into its file, its link and its parts list. A saved build can also be dropped
onto the page.

**Without a connection.** The builder keeps what it has fetched, so a part seen once is
there next time without asking the network. On a web host, Build > Use without a
connection offers to fetch everything (about 7 MB), after which the whole builder, the print
files included, works with no connection at all. It can be installed like an app from
the browser's menu.

**Other screens.** There are dark colours (they follow the system, or Build > Dark
colours), and on a phone the list moves under the view: pull a part up out of it, or rest
a finger on it, to pick it up.

| | |
|---|---|
| ![The builder in dark colours with a hinge selected](docs/dark.png) | ![The builder on a phone-sized screen](docs/phone.png) |

The list holds all 63 of the author's parts under his own names and numbers, and seven
parts of this builder's own making that his range does not have (a 40 mm cube of four
blocks in one piece, three wrap covers and three hinges at other lengths). Blocks,
twist blocks, double twist blocks and covers each have one card with a size stepper: at a
size the author makes it is his part, and at any other size (blocks to 300 mm, covers to
200 x 300 mm) the builder puts the part together itself from 20 mm sections cut from the
official joint shapes. Four kinds of joint are modelled:

- the plugs and sockets on faces;
- the threaded opening in the middle of each face tile. The grub joiner screws through
  it, half into each of two blocks. The bar joiners slide into the same channel, turned
  corner up: the 40 mm ones join two blocks, and the nuts (20FA, 20FK, 20FL) sit flush
  inside one block to take an M8 bolt. Only one joiner can pass through the middle of a
  block;
- the hollow on the pointed side of each plate tile, where the nuts of the plate joiners
  (20FC, 20FD) and the boss of the block to plate joiner (20FB) sit flush;
- the moving joints of hinges and wrap covers.

## Parts made to order

Blocks, twist blocks and covers of any size need nothing: the page makes them, at any
joint strength. Wrap covers and hinges at other lengths are made by the launcher,
which needs the Python packages and the author's files; until both are there, "Make a
part in another size" says which is missing:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements.txt

Printables, where the author publishes his files, only gives them to a person in a web
browser, so download these yourself. From each of the first five
pages take the one STEP file; from the last, the STL of every tightness you want hinges in:

- [MADOS-CAD-01](https://www.printables.com/model/1903865/files): `MADOS Joint Tool.step`
- [MADOS-CAD-02](https://www.printables.com/model/1903872/files): `MADOS Snap Fit Joint Tool Strength All.step`
- [MADOS-CAD-03](https://www.printables.com/model/1903877/files): `MADOS Half Snap Fit Joint Tool Strength All.step`
- [MADOS-CAD-04](https://www.printables.com/model/1903881/files): `MADOS Twist Joint Tool Strength All.step`
- [MADOS-CAD-05](https://www.printables.com/model/1903884/files): `MADOS Diagonal Joint Tool Strength All.step`
- [MADOS-20HO](https://www.printables.com/model/1902792/files): the hinge the generated hinges are
  cut from, `MADOS-20HO-3.stl` for tightness 3 and so on (only for hinges)

Then put them in place, giving the folder your browser saved them in, and start the builder:

    .venv/bin/python tools/fetch_upstream.py --from ~/Downloads
    .venv/bin/python serve.py

Generated parts are cut with the author's own joint tools, so they carry the same plug
and socket shapes as his parts.

## On a web host

    python3 tools/publish.py _site

makes the copy to put on a host: 9 MB, of which a first visit fetches about 2 MB (under
1 MB through a host that compresses text, which most do). In that copy the page's own
files are kept in the browser as one checked set, so a second visit starts without
fetching anything and a newer version takes over all at once when the visitor says so.
Meshes and pictures are named by their content and fetched once, when first wanted.
The copy works from any folder of any static host; `.github/workflows/pages.yml`
publishes it to GitHub Pages when started by hand, which is how the copy linked above
is made.

## What is not right yet

- Two test prints (PLA, 0.2 mm and 0.12 mm layers) are behind the joint rules: the twist
  joint, a generated block and twist block against official parts, a block and cover at
  1.5 times scale (slightly looser than at normal size), the pull joiner, the corner brace
  and open plate in an inside corner, and how the grub, the nuts and the plate joiners
  really go together. Parts that were not in those prints, the hinges among them, follow
  the rules of the printed parts of the same kind.
- Joiners take up room only against each other. Two joiners cannot cross inside a block,
  but a cover can still go on over a joiner that sticks out, and the M8 bolts the nuts
  are for are not part of the builder.
- On a large plate a joiner's boss also fits where four tiles meet. The builder only
  offers the middles of tiles.
- The author's blocks and twist blocks are kept as 20 mm sections, and a section that
  two parts have in common is kept once. Put back together, a part matches the mesh made
  from his file to within 0.03 mm, with its own embossed part number.
- The builder does not check that a part can physically be pushed into place, only that
  it fits once there.
- A part is accepted with only some of its plugs in a socket. In the test print a twist
  block on one plug of four held, but weakly; the builder allows it and marks the part as
  partly joined.
- Sockets on stepped or inset faces of nine official parts are not found, so those faces
  refuse parts they would really take.

## What is in here

    app/                 the builder: a static web page, served as it is
      data/              generated: catalogue, meshes, shared sections, part pictures (about 7.5 MB)
      examples/          the example builds the Build menu offers
      vendor/            three.js and Manifold
    src/mados_kit/       the Python side
      generators.py      part generators: blocks, twist blocks, covers, wrap covers, hinges
      joints.py          the joint rule, and finding the joints on a part
      parts.py           parts as bodies, joints and moving joints
      catalogue.py       a part's record, meshes and description for the app
      strength.py        one stored part, printable at any of the author's ten strengths
      meshfile.py        the compact mesh format
      store.py           how the data files are named and kept
      server.py          the local launcher, and parts made to order
    tests/app/           the app's tests
    tools/               scripts that build the data, check it, measure the author's files, and take the pictures
    examples/            ten example generated parts with their checks
    docs/                pictures for this page, and a running log of ways to make the builder faster and smaller
    upstream/            the list of the author's files; the files themselves are downloaded, not kept here
    serve.py             starts the builder: python3 serve.py

In `app/`: `kit.js` is the joint rule, `scene.js` the build, `app.js` the interface,
`families.js` parts at any size, `mesh.js` and `solid.js` read meshes and join sections
for printing and make a part at another joint strength, `stl.js`, `plate.js` and `zip.js`
write the download, `share.js` puts a build in a
link, and `sw.js` with `offline.js` keeps the builder working without a connection. `AGENTS.md` says how the code is arranged and what it keeps to; `CONTRIBUTING.md`
says how to report a wrong joint or send a change.

`app/data/` is rebuilt from the author's files: the STEP file of every part
(`tools/fetch_upstream.py --step-only`) and the print files of the hinges and the 20AV block
(`tools/fetch_upstream.py --recommended MADOS-20HA MADOS-20HB MADOS-20HC MADOS-20HD MADOS-20HK MADOS-20HM MADOS-20AV`).
Each command lists the pages to download from and the command that puts the files in place.
Then run `tools/build_app_data.py` (about a quarter of an hour; `build_app_data.py NAME...`
rebuilds only the named parts) and `tools/build_tiles.py`, which cuts the repeating parts
into sections and checks each against the mesh it was cut from.

## How it is checked

- Generated parts are compared with the author's part of the same kind and size
  (`tools/check_against_stock.py`).
- The joint rule is checked against the real meshes: every placement it allows must seat
  without the solids overlapping (`tools/check_kit.py`).
- The JavaScript in the app must give the same answers as the Python reference
  (`node --test tests/app/*.test.mjs`).
- The interface is driven with a real mouse and with touch, and what it does is compared
  with what it should do (`tools/browser_smoke.js`).
- A published copy is opened in a real browser, the connection is cut, and it must still
  open, draw, and make print files; then a newer version is published and must take over
  when asked (`tools/browser_offline.js`).

## Licence and credit

The code and generated data of this project are dedicated to the public domain under
[CC0 1.0](LICENSE), the same terms MADOS itself is published under.

MADOS, its parts, part names and part descriptions are the work of
[MADOS 3D](https://www.mados3d.com/), who publish the parts under CC0. The meshes in
`app/data/` are made from those files.

[three.js](https://threejs.org/) draws the 3D view and is included in `app/vendor/`
under the MIT licence (`app/vendor/LICENSE-three.txt`).
[Manifold](https://github.com/elalish/manifold) joins sections into one solid for
printing and is included in `app/vendor/manifold/` under the Apache 2.0 licence.
