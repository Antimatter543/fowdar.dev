#!/usr/bin/env python3
"""Bundle chosen Hytale RL fights into public/replay/fights.json for the site's 3D replay viewer (public/replay/).

Input: replay JSONs written by hytale-rl's tools/trace2json.py (schema "hytale-rl-replay/1"). Pick one episode per
--fight and give it public labels, a caption and (optionally) how it ended:

    python3 scripts/replay_fights.py public/replay/fights.json \\
        --fight SRC.json EP "label 0" "label 1" "one-line caption" [--end 0:KO] ...

--end K:TEXT (one per --fight, same order; "-" for none) marks fighter K as the winner with a short chip (e.g. "KO").
The server trace stops one tick before the killing blow, so the loser's last HP reads 2-5, not 0: only pass --end
when the source notes say the fight ended that way. Labels and captions are public, so keep them to what the trace
shows (who fought, which weapons). Strings are re-indexed into one table; the log file name is not copied.
Standard library only.
"""
import argparse
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("out")
    ap.add_argument("--fight", nargs=5, action="append", required=True, metavar=("SRC", "EP", "LABEL0", "LABEL1", "CAPTION"))
    ap.add_argument("--end", action="append", default=[], help="K:TEXT per --fight (or -)")
    ap.add_argument("--arena", default="", help="arena name when a source has several (default: the only one)")
    a = ap.parse_args()
    if a.end and len(a.end) != len(a.fight):
        sys.exit("give one --end per --fight (use - for none)")
    strings, index = [""], {"": 0}

    def sid(s):
        if s not in index:
            index[s] = len(strings)
            strings.append(s)
        return index[s]

    episodes, head = [], None
    for n, (src, ep_no, l0, l1, caption) in enumerate(a.fight):
        d = json.load(open(src))
        if d.get("schema") != "hytale-rl-replay/1":
            sys.exit(f"{src}: not a hytale-rl-replay/1 file")
        if head is None:
            head = {k: d[k] for k in ("fields", "flags", "states", "arrow_fields")}
        elif any(head[k] != d[k] for k in head):
            sys.exit(f"{src}: fields/flags/states differ from the first source")
        eps = [e for e in d["episodes"] if e["ep"] == int(ep_no) and (not a.arena or e["arena"] == a.arena)]
        if len(eps) != 1:
            sys.exit(f"{src}: {len(eps)} episodes match ep {ep_no} (pass --arena?)")
        e = eps[0]
        fi = {name: i for i, name in enumerate(d["fields"])}
        for k in (0, 1):
            for row in e["f"][k]:
                row[fi["item"]] = sid(d["strings"][row[fi["item"]]])
                row[fi["inter"]] = sid(d["strings"][row[fi["inter"]]])
        e["labels"] = [l0, l1]
        e["caption"] = caption
        end = a.end[n] if a.end else "-"
        if end != "-":
            k, text = end.split(":", 1)
            e["end"] = {"winner": int(k), "text": text}
        episodes.append(e)
        dur = (e["t"][-1] - e["t"][0]) * e["dt"]
        print(f"  fight {n + 1}: {os.path.basename(src)} ep {e['ep']} ({dur:.1f} s, {e['n']} rows, {len(e['arrows'])} arrows)")
    doc = dict(schema="hytale-rl-replay/1", source="fowdar.dev", labels=episodes[0]["labels"], **head,
               episodes=episodes, strings=strings)
    with open(a.out, "w") as fh:
        json.dump(doc, fh, separators=(",", ":"))
    print(f"wrote {a.out}: {len(episodes)} fights, {os.path.getsize(a.out) / 1024:.0f} KB")


if __name__ == "__main__":
    main()
