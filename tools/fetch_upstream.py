#!/usr/bin/env python3
"""Download official MADOS files from Printables into upstream/<PART>/.

Reads upstream/printables_models.json (the model list of the MADOS 3D account) and
asks Printables' public GraphQL API for each file. Files are CC0 (see each model page).

Printables gives a file only to a browser that passes its check for a person
[measured 2026-12-31: three files tried, STEP and STL, each answered
"turnstile_verification_failed"]. When it refuses, this script stops at once and lists the
pages to download from by hand; --from then takes the downloads, checks them against the
list and puts them where the other tools look.

    fetch_upstream.py --step-only            # the STEP file of every model
    fetch_upstream.py MADOS-CAD-02 MADOS-20AA  # every file of the named parts
    fetch_upstream.py --recommended MADOS-20HK # only the STL the author recommends printing
    fetch_upstream.py --from ~/Downloads       # put files downloaded in a browser in place

Already-downloaded files are skipped. The downloaded files are data: never run this
script, or anything else, from inside upstream/.
"""
import argparse
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import time
import zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
UP = ROOT / "upstream"
API = "https://api.printables.com/graphql/"
# Says what is asking. Posing as a browser gets a "you have been blocked" page [measured 2026-12-31].
AGENT = "mados-kit-builder (+https://github.com/AlexK-Notable/mados-kit-builder)"
MUTATION = ("mutation D($id: ID!, $modelId: ID!, $fileType: DownloadFileTypeEnum!, "
            "$source: DownloadSourceEnum!){ getDownloadLink(id:$id, printId:$modelId, "
            "fileType:$fileType, source:$source){ ok errors{ field messages } output{ link } } }")


class Refused(Exception):
    """Printables will not give files to this script, so asking for the next one is no use."""


def part_number(name):
    m = re.search(r"MADOS-(?:CAD-\d+|A-\d+|[0-9]{2}[A-Z]{2})", name)
    return m.group(0) if m else None


def download_link(file_id, model_id):
    body = json.dumps({"query": MUTATION, "variables": {
        "id": file_id, "modelId": model_id, "fileType": "stl", "source": "model_detail"}})
    r = subprocess.run(["curl", "-sS", "-A", AGENT, "-H", "Content-Type: application/json",
                        "-w", "\n%{http_code}", API, "--data", body], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stderr.strip())
    answer, status = r.stdout.rsplit("\n", 1)
    if status in ("403", "429"):
        raise Refused(f"HTTP {status}")
    if status != "200":
        raise RuntimeError(f"Printables answered HTTP {status}")
    d = json.loads(answer)["data"]["getDownloadLink"]
    if not d["ok"]:
        if "turnstile" in json.dumps(d["errors"]):
            raise Refused("it wants its check for a person passed first")
        raise RuntimeError(f"no link for file {file_id}: {d['errors']}")
    return d["output"]["link"]


def plain(name):
    """A file name without what a browser or a web host may change in it: case, spaces, " (1)"."""
    stem, dot, ending = name.rpartition(".")
    return re.sub(r"[^a-z0-9]", "", re.sub(r"\s*\(\d+\)$", "", stem).lower()) + dot + ending.lower()


def downloads(folder):
    """What lies in a folder and in the zips in it: {plain name: [(size, function that reads it)]}."""
    found = {}
    for path in sorted(p for p in folder.iterdir() if p.is_file()):
        found.setdefault(plain(path.name), []).append((path.stat().st_size, path.read_bytes))
        if path.suffix.lower() == ".zip":
            try:
                z = zipfile.ZipFile(path)
            except (zipfile.BadZipFile, OSError) as e:
                print(f"{path.name} did not arrive whole and was passed over: {e}")
                continue
            for i in z.infolist():
                found.setdefault(plain(i.filename.rpartition("/")[2]), []).append(
                    (i.file_size, lambda z=z, i=i: z.read(i)))
    return found


def by_hand(missing, command):
    """Tell the person which files to download, page by page, and what to run afterwards."""
    print("\nDownload these in a web browser, with the Download button beside each file,\n"
          "or \"All model files\" where you need most of a page (the zip can stay as it is):")
    for (model, pn), names in missing.items():
        print(f"\n  {pn}   https://www.printables.com/model/{model}/files")
        for name in names:
            print(f"      {name}")
    print(f"\nThen put them in place, giving the folder they were saved in:\n\n  {command} --from ~/Downloads")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("parts", nargs="*")
    ap.add_argument("--step-only", action="store_true")
    ap.add_argument("--recommended", action="store_true", help="only the STL the author marks as recommended")
    ap.add_argument("--from", dest="folder", type=pathlib.Path, metavar="FOLDER",
                    help="take the files from this folder, where a browser saved them, and download nothing")
    ap.add_argument("--delay", type=float, default=0.4)
    a = ap.parse_args()
    if a.folder and not a.folder.expanduser().is_dir():
        ap.error(f"there is no folder {a.folder}")
    models = json.loads((UP / "printables_models.json").read_text())["data"]["userModels"]["items"]
    wanted = set(a.parts)
    unknown = wanted - {part_number(m["name"]) for m in models}
    if unknown:
        ap.error(f"not in the list of the author's parts: {', '.join(sorted(unknown))}")
    got = skipped = 0
    failed = []
    missing = {}
    refused = None
    here = downloads(a.folder.expanduser()) if a.folder else None
    for m in models:
        pn = part_number(m["name"])
        if pn is None or (wanted and pn not in wanted):
            continue
        for f in m["stls"] or []:
            is_step = f["name"].lower().endswith((".step", ".stp"))
            if a.step_only and not is_step:
                continue
            if a.recommended and "recommend" not in f["name"].lower():
                continue
            safe = re.sub(r"[^\w.\- ]", "_", f["name"])
            dest = UP / pn / safe
            if dest.exists() and dest.stat().st_size == f["fileSize"]:
                skipped += 1
                continue
            if here is not None:
                saved = here.get(plain(f["name"]), [])
                read = next((read for size, read in saved if size == f["fileSize"]), None)
                if read:
                    try:
                        data = read()
                    except Exception as e:          # a zip that did not arrive whole
                        failed.append((pn, f["name"], f"could not be read, download it again: {e}"))
                        continue
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(data)
                    got += 1
                elif saved:
                    failed.append((pn, f["name"], f"is {saved[0][0]} bytes, listed as {f['fileSize']}: "
                                   "not all of it arrived, or the author has changed it since the list was made"))
                else:
                    missing.setdefault((m["id"], pn), []).append(f["name"])
                continue
            if refused:
                missing.setdefault((m["id"], pn), []).append(f["name"])
                continue
            try:
                link = download_link(f["id"], m["id"])
                dest.parent.mkdir(parents=True, exist_ok=True)
                # -C - resumes a partial file; the file host throttles hard after a burst
                subprocess.run(["curl", "-sfL", "-C", "-", "--retry", "3", "-A", AGENT,
                                "-o", str(dest), link], check=True)
                if dest.stat().st_size != f["fileSize"]:
                    raise RuntimeError(f"size {dest.stat().st_size} != listed {f['fileSize']}")
                got += 1
            except Refused as e:
                refused = e
                missing.setdefault((m["id"], pn), []).append(f["name"])
            except Exception as e:  # keep going, report at the end
                failed.append((pn, f["name"], str(e)))
            time.sleep(a.delay)
    print(f"{'put in place' if a.folder else 'downloaded'} {got}, already present {skipped}, failed {len(failed)}")
    for row in failed:
        print("  FAILED", *row)
    if refused:
        print(f"\nPrintables does not give files to this script ({refused}).")
    chosen = ["--step-only"] * a.step_only + ["--recommended"] * a.recommended + a.parts
    if a.folder and not got:
        print(f"Nothing new from the author is in {a.folder}.")
    if missing and (chosen or refused):
        command = [sys.executable, "tools/fetch_upstream.py", *chosen]
        by_hand(missing, subprocess.list2cmdline(command) if os.name == "nt" else shlex.join(command))
    elif missing:            # a folder of whatever was wanted: the rest is not asked for
        print(f"{sum(map(len, missing.values()))} other files in the list are not here. Name a part to see where to get its files.")
    sys.exit(1 if failed or (missing and (chosen or refused or not got)) else 0)


if __name__ == "__main__":
    main()
