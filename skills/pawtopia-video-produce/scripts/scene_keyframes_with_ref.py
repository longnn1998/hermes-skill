#!/usr/bin/env python3
"""Generate scene keyframes anchored to a Character Reference Sheet (cross-scene SCALE lock).

Solves the "dogs look different sizes each scene" problem. Two phases:
  1. Build ONE reference sheet (both leads, full body, correct relative size, neutral bg).
  2. Generate every scene keyframe with Nano Banana Pro passing that sheet as subjects=[...],
     plus an explicit scale-lock line, with a retry/fallback ladder for the flaky subject quota.

Requires scripts/gommo_mcp.py (same dir) as a working MCP client (User-Agent: node for Cloudflare).

Usage (import and call, or adapt the __main__ demo):
    from scene_keyframes_with_ref import build_reference_sheet, gen_scene
    ref_url = build_reference_sheet(out_dir)
    gen_scene("P05_meadow_sit", "the two dogs sitting in a sunny meadow", ref_url, out_dir)

Key facts baked in (all learned/tested in production):
  * Nano Banana models REQUIRE mode (vip/vip2/vip3/standard/relaxed) or HTTP 500
    "Thiếu tùy chọn bắt buộc mode". Seedream's only mode is vip.
  * subjects=[{url}] anchors character identity + relative scale; TEXT-ONLY desc does NOT lock scale.
  * Subject-anchoring quota is flaky -> "Hiện gói dịch vụ không khả dụng" is TRANSIENT; retry 2-3x.
  * Fallback ladder: bananapro+subjects -> (retry) -> bananapro no-subjects -> Seedream 5 (mode vip).
  * Always add SCALELOCK so the model doesn't puppy-fy the smaller/rounder breed (worst in wide shots).
"""
import sys, os, json, time, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gommo_mcp as g

STYLE = ("Pixar-style 3D cartoon, not realistic, expressive faces, cinematic soft lighting, "
         "detailed stylized fur, full body, eye-level, dogs at consistent scale, 16:9, no text, "
         "single frame not a collage")

SCALELOCK = ("The golden retriever is a FULL-GROWN ADULT dog, exactly the same adult size and body "
             "proportions as the reference, NOT a puppy, normal tail; the two dogs are similar adult "
             "size with the german shepherd only slightly taller; medium framing so both dogs appear "
             "large and clear. ")

UA = {"User-Agent": "node"}


def _create(model, prompt, mode="vip", subjects=None):
    args = {"model": model, "prompt": prompt, "ratio": "16_9", "resolution": "2k",
            "mode": mode, "num_outputs": 1}
    if subjects:
        args["subjects"] = [{"url": u} for u in subjects]
    txt = g.call_tool("gommo.image_create", args)["result"]["content"][0]["text"]
    d = json.loads(txt)
    if "imageInfo" not in d:
        return None, txt[:160]
    return d["imageInfo"]["id_base"], None


def _wait(idb, out_path, timeout_polls=35):
    for _ in range(timeout_polls):
        info = json.loads(g.call_tool("gommo.image_status", {"id_base": idb})
                          ["result"]["content"][0]["text"])["imageInfo"]
        if info["status"] == "SUCCESS":
            req = urllib.request.Request(info["url"], headers=UA)
            open(out_path, "wb").write(urllib.request.urlopen(req, timeout=120).read())
            return info["url"]
        if info["status"] in ("FAILED", "ERROR"):
            return None
        time.sleep(10)
    return None


def build_reference_sheet(out_dir, leads_desc=None):
    """Phase 1: one canonical full-body reference of both leads at correct relative size."""
    os.makedirs(out_dir, exist_ok=True)
    leads_desc = leads_desc or ("a Golden Retriever with a red collar and a German Shepherd with a "
                                "blue collar standing side by side")
    prompt = (f"A Pixar-style 3D cartoon character reference: {leads_desc}, FULL BODY visible head "
              "to paws, both dogs at correct realistic relative size (shepherd slightly taller), "
              "neutral studio background, eye-level shot. " + STYLE)
    idb, err = _create("seedream_5_0", prompt, mode="vip")
    if err:
        raise RuntimeError("reference sheet rejected: " + err)
    url = _wait(idb, os.path.join(out_dir, "REF_characters.png"))
    if not url:
        raise RuntimeError("reference sheet did not finish")
    return url


def gen_scene(name, scene_desc, ref_url, out_dir, max_retries=3):
    """Phase 2: one scene keyframe anchored to ref_url, with retry + fallback ladder.

    Returns (url, method) or (None, 'failed'). method ∈ {bananapro_subj, bananapro_nosubj, seedream}.
    """
    os.makedirs(out_dir, exist_ok=True)
    out = os.path.join(out_dir, name + ".png")
    full = SCALELOCK + scene_desc + ". " + STYLE

    # Rung 1: Nano Banana Pro + subjects (best scale lock), retry the flaky quota
    for attempt in range(max_retries):
        idb, err = _create("google_image_gen_banana_pro", full, mode="vip", subjects=[ref_url])
        if idb:
            url = _wait(idb, out)
            if url:
                return url, "bananapro_subj"
        # transient "gói dịch vụ không khả dụng" -> wait and retry
        time.sleep(20)

    # Rung 2: Nano Banana Pro WITHOUT subjects (loses scale lock; keeps identity via text)
    chardesc = ("Two consistent Pixar cartoon dogs: a fluffy golden retriever with a bright RED "
                "collar and a black-and-tan german shepherd with a BLUE collar, shepherd slightly "
                "taller. ")
    idb, err = _create("google_image_gen_banana_pro", chardesc + full, mode="vip")
    if idb:
        url = _wait(idb, out)
        if url:
            return url, "bananapro_nosubj"

    # Rung 3: Seedream 5 (different package entirely)
    idb, err = _create("seedream_5_0", chardesc + full, mode="vip")
    if idb:
        url = _wait(idb, out)
        if url:
            return url, "seedream"
    return None, "failed"


if __name__ == "__main__":
    g.init()
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "./ref_scenes"
    ref = build_reference_sheet(out_dir)
    print("REF:", ref)
    demo = {
        "S01_meadow": "the two dogs sitting together in a sunny wildflower meadow, calm and happy",
        "S02_beach": "the two dogs walking slowly side by side along a calm sunny beach",
    }
    for nm, desc in demo.items():
        url, method = gen_scene(nm, desc, ref, out_dir)
        print(nm, "->", method, url)
