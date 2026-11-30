#!/usr/bin/env python3
"""Render the looping thumbnail video of a replay fight: public/videos/<name>.webm + .mp4 + .webp poster.

    python3 scripts/replay_loop.py --fight 0 --start 0.0 --end 9.0 [--name hytale-rl-loop] [--frames DIR]

Opens public/replay/?embed=1 in headless Chromium (Playwright, GPU via EGL; --swiftshader for software GL), hides the
player chrome, and steps through the fight frame by frame: each frame sets the replay position and a smoothed
side-on camera itself, so the result does not depend on wall-clock speed. The last --blend seconds after --end are
cross-faded into the first frames, so the loop has no hard cut. Needs ffmpeg (libvpx-vp9, libx264) and Pillow.
"""
import argparse
import functools
import math
import http.server
import os
import subprocess
import threading
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
PUBLIC = ROOT / "public"

HIDE = """
  footer, #hud, #hint, #endchip, #overlay, #empty { display: none !important; }
  body.embed #app { grid-template-rows: 1fr; }
"""
# Pose of both fighters at row position p (same interpolation as the viewer). The camera circles the pair's smoothed
# midpoint slowly at a fixed distance and height: calmer than the player's side-on camera, which swings as the
# fighters circle each other, and readable at thumbnail size.
STEP = """([p, k, first, dist, elev, az0, spin, alpha]) => {
  const R = window.__replay, ep = R.ep, f = ep.f, n = ep.n;
  const fi = Object.fromEntries(ep._fields.map((x, i) => [x, i]));
  const i0 = Math.max(0, Math.min(n - 1, Math.floor(p))), i1 = Math.min(n - 1, i0 + 1), a = Math.min(1, p - i0);
  const P = [0, 1].map((j) => ({ x: f[j][i0][fi.x] + (f[j][i1][fi.x] - f[j][i0][fi.x]) * a,
                                 y: f[j][i0][fi.y] + (f[j][i1][fi.y] - f[j][i0][fi.y]) * a,
                                 z: f[j][i0][fi.z] + (f[j][i1][fi.z] - f[j][i0][fi.z]) * a }));
  const mid = new R.THREE.Vector3((P[0].x + P[1].x) / 2, (P[0].y + P[1].y) / 2 + 1.0, (P[0].z + P[1].z) / 2);
  const want = Math.max(dist, Math.hypot(P[0].x - P[1].x, P[0].z - P[1].z) * 0.85 + 3);   // back off when they split up
  if (first || !window.__cam) window.__cam = { m: mid.clone(), d: want };
  const c = window.__cam;
  c.m.lerp(mid, alpha); c.d += (want - c.d) * alpha;
  const az = az0 + spin * k, h = Math.sin(elev) * c.d, r = Math.cos(elev) * c.d;
  R.camera.position.set(c.m.x + Math.sin(az) * r, c.m.y + h, c.m.z + Math.cos(az) * r);
  R.controls.target.copy(c.m); R.camera.lookAt(c.m);
  R.pos = p;
}"""


def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(PUBLIC))
    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--fight", type=int, default=0, help="index into public/replay/fights.json")
    ap.add_argument("--start", type=float, default=0.0, help="seconds into the fight")
    ap.add_argument("--end", type=float, default=9.0)
    ap.add_argument("--blend", type=float, default=0.4, help="cross-fade length at the loop point (s)")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--width", type=int, default=800)
    ap.add_argument("--height", type=int, default=500, help="16:10 like the project-row thumbnails")
    ap.add_argument("--dist", type=float, default=6.5, help="closest camera distance from the pair (m)")
    ap.add_argument("--elev", type=float, default=32.0, help="camera elevation (degrees)")
    ap.add_argument("--azimuth", type=float, default=180.0, help="starting camera bearing around the pair (degrees)")
    ap.add_argument("--spin", type=float, default=25.0, help="degrees the camera circles over the clip")
    ap.add_argument("--poster-at", type=float, default=None, help="seconds into the fight for the poster (default: mid)")
    ap.add_argument("--name", default="hytale-rl-loop")
    ap.add_argument("--frames", default=str(ROOT / ".loop-frames"), help="scratch dir for PNG frames")
    ap.add_argument("--swiftshader", action="store_true", help="software WebGL instead of the GPU")
    a = ap.parse_args()

    frames = Path(a.frames)
    frames.mkdir(parents=True, exist_ok=True)  # frames are overwritten by index; only indices < this run's count are read
    srv = serve()
    gl = (["--use-angle=swiftshader", "--enable-unsafe-swiftshader"] if a.swiftshader else
          ["--use-angle=gl-egl", "--use-gl=angle", "--enable-gpu", "--ignore-gpu-blocklist"])
    n_main = round((a.end - a.start) * a.fps)
    n_blend = round(a.blend * a.fps)
    with sync_playwright() as pw:
        b = pw.chromium.launch(headless=True, args=gl + ["--enable-webgl"])
        pg = b.new_page(viewport={"width": a.width, "height": a.height}, device_scale_factor=2)
        pg.on("pageerror", lambda e: print("pageerror", e))
        pg.add_init_script("(()=>{let t=0; performance.now=()=>t;})();")   # freeze the swing-arc pulse
        pg.goto(f"http://127.0.0.1:{srv.server_port}/replay/?embed=1")
        pg.wait_for_function("window.__replay && window.__replay.ep", timeout=60000)
        pg.add_style_tag(content=HIDE)
        pg.evaluate(f"""() => {{ const R = window.__replay; R.setPlaying(false); R.selectEpisode({a.fight});
            R.setCamMode('free'); R.controls.enableDamping = false;
            window.dispatchEvent(new Event('resize')); }}""")
        fields = pg.evaluate("() => fetch('fights.json').then(r => r.json()).then(d => d.fields)")
        pg.evaluate("(f) => { window.__replay.ep._fields = f; }", fields)
        info = pg.evaluate("() => { const e = window.__replay.ep; return [e.dt, e.t[1] - e.t[0], e.n]; }")
        dt, step, n = info
        rows_per_s = 1 / (dt * step)
        total = n_main + n_blend
        for k in range(total):
            t = a.start + k / a.fps
            p = min(n - 1, t * rows_per_s)
            pg.evaluate(STEP, [p, k, k == 0, a.dist, math.radians(a.elev), math.radians(a.azimuth), math.radians(a.spin) / max(1, n_main),
                                     1 - math.exp(-1 / (a.fps * 0.45))])
            pg.screenshot(path=str(frames / f"raw_{k:05d}.png"))
        poster_t = a.poster_at if a.poster_at is not None else (a.start + a.end) / 2
        b.close()
    srv.shutdown()

    # cross-fade the tail into the head so the loop point is seamless, and downscale the 2x frames
    size = (a.width, a.height)
    for k in range(n_main):
        im = Image.open(frames / f"raw_{k:05d}.png").convert("RGB")
        if k < n_blend:
            tail = Image.open(frames / f"raw_{n_main + k:05d}.png").convert("RGB")
            im = Image.blend(tail, im, (k + 0.5) / n_blend)
        im.resize(size, Image.LANCZOS).save(frames / f"f_{k:05d}.png")
    poster_k = max(0, min(n_main - 1, round((poster_t - a.start) * a.fps)))
    out = PUBLIC / "videos"
    out.mkdir(exist_ok=True)
    Image.open(frames / f"f_{poster_k:05d}.png").save(out / f"{a.name}-poster.webp", quality=82, method=6)
    src = ["-framerate", str(a.fps), "-i", str(frames / "f_%05d.png")]
    run = lambda *args: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *args], check=True)
    run(*src, "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "36", "-row-mt", "1", "-deadline", "good", "-cpu-used", "2",
        "-pix_fmt", "yuv420p", "-an", str(out / f"{a.name}.webm"))
    run(*src, "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", "-an", str(out / f"{a.name}.mp4"))
    for ext in ("webm", "mp4"):
        f = out / f"{a.name}.{ext}"
        print(f"{f.relative_to(ROOT)}: {os.path.getsize(f) / 1024:.0f} KB")
    print(f"poster: {(out / (a.name + '-poster.webp')).relative_to(ROOT)} (t = {poster_t:.1f} s), frames in {frames}")


if __name__ == "__main__":
    main()
