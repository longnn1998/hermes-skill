#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
gommo_generate.py — Cầu nối API 79AI (gommo.net) cho Hermes/CLI.
Tạo video (Veo/Seedance/Kling...) + ảnh (Nano Banana...) qua 79AI.

Auth: access_token + domain gửi trong BODY (x-www-form-urlencoded).
Async: create -> poll status -> lấy URL.

Ví dụ:
  python gommo_generate.py list-models --type video
  python gommo_generate.py account
  python gommo_generate.py video "a cute dog running" --model veo_3_fast -o out.mp4
  python gommo_generate.py image "a cute dog" --model nano_banana -o out.png
"""
import argparse, json, os, sys, time, urllib.request, urllib.parse, urllib.error

BASE = "https://api.gommo.net"
DEFAULT_DOMAIN = "79ai.net"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

ENDPOINTS = {
    "list_models": f"{BASE}/ai/models",
    "create_video": f"{BASE}/ai/create-video",
    "video_status": f"{BASE}/ai/video",
    "create_image": f"{BASE}/ai/generateImage",
    "image_status": f"{BASE}/ai/image",
    "account": f"{BASE}/api/apps/go-mmo/ai/me",
    "image_upload": f"{BASE}/ai/image-upload",
    "list_images": f"{BASE}/ai/images",
    "list_videos": f"{BASE}/ai/videos",
}

def _request(endpoint, token, domain, params=None):
    body = {"access_token": token, "domain": domain}
    for k, v in (params or {}).items():
        if v is None or v == "":
            continue
        if isinstance(v, (dict, list)):
            v = json.dumps(v)
        body[k] = v
    data = urllib.parse.urlencode(body).encode()
    req = urllib.request.Request(
        endpoint, data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": UA},
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            raw = r.read()
        try:
            return json.loads(raw)
        except json.JSONDecodeError:
            # Cloudflare/HTML response — retry once after short pause
            time.sleep(3)
            with urllib.request.urlopen(req, timeout=120) as r2:
                return json.loads(r2.read())
    except urllib.error.HTTPError as e:
        detail = e.read().decode()[:500]
        print(f"❌ HTTP {e.code}: {detail}", file=sys.stderr)
        sys.exit(1)

def download(url, out):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=300) as r, open(out, "wb") as f:
        f.write(r.read())
    print(f"✅ Đã lưu: {out} ({os.path.getsize(out)} bytes)")

def _find_url(obj, exts):
    """Đệ quy tìm URL video/ảnh trong response JSON."""
    if isinstance(obj, str):
        if obj.startswith("http") and any(obj.lower().split("?")[0].endswith(e) for e in exts):
            return obj
        return None
    if isinstance(obj, dict):
        # ưu tiên các key hay gặp
        for key in ("url", "video_url", "image_url", "output", "result", "download_url", "src"):
            if key in obj:
                u = _find_url(obj[key], exts)
                if u: return u
        for v in obj.values():
            u = _find_url(v, exts)
            if u: return u
    if isinstance(obj, list):
        for v in obj:
            u = _find_url(v, exts)
            if u: return u
    return None

def _find_job_id(obj):
    if isinstance(obj, dict):
        for key in ("id", "job_id", "video_id", "image_id", "task_id", "uuid", "_id"):
            if key in obj and isinstance(obj[key], (str, int)):
                return str(obj[key])
        for v in obj.values():
            j = _find_job_id(v)
            if j: return j
    return None

def cmd_list_models(a, token, domain):
    res = _request(ENDPOINTS["list_models"], token, domain, {"type": a.type} if a.type else {})
    rows = res.get("data", res if isinstance(res, list) else [])
    print(f"=== {len(rows)} model (type={a.type}) — sắp theo giá ===")
    def price(m):
        try: return int(m.get("price", 0) or 0)
        except: return 0
    for m in sorted(rows, key=price):
        modes = m.get("mode") or m.get("modes") or []
        mtypes = ",".join(x.get("type","") for x in modes) if isinstance(modes, list) else ""
        durs = ",".join(x.get("type","") for x in m.get("durations", [])) if m.get("durations") else ""
        extra = f" modes=[{mtypes}]" if mtypes else ""
        extra += f" durs=[{durs}]" if durs else ""
        print(f"  {m.get('model','?'):34} | {m.get('name','?')[:26]:26} | price={price(m):>5}{extra}")

def cmd_account(a, token, domain):
    res = _request(ENDPOINTS["account"], token, domain, {})
    print(json.dumps(res, ensure_ascii=False, indent=2)[:2000])

def cmd_video(a, token, domain):
    params = {"model": a.model, "prompt": a.prompt, "privacy": a.privacy,
              "mode": a.mode, "duration": str(a.duration), "ratio": a.ratio, "resolution": a.resolution}
    if a.image:
        img = a.image
        if os.path.isfile(img):
            import base64
            with open(img, "rb") as f:
                img = base64.b64encode(f.read()).decode()
        params["base64Image"] = img
    print(f"⏳ Tạo video (model={a.model}, mode={a.mode}, {a.duration}s, {a.resolution})...")
    res = _request(ENDPOINTS["create_video"], token, domain, params)
    print("→ create:", json.dumps(res, ensure_ascii=False)[:300])
    if isinstance(res, dict) and res.get("error") not in (None, 0, False):
        print(f"❌ API error: {res.get('message')}", file=sys.stderr); sys.exit(1)
    # nếu có URL ngay
    url = _find_url(res, [".mp4", ".webm", ".mov"])
    if url:
        download(url, a.out); return
    job = None
    if isinstance(res, dict):
        job = (res.get("videoInfo") or {}).get("id_base") or res.get("id_base")
    if not job:
        print("⚠️ Không tìm thấy video id_base.", file=sys.stderr); return
    print(f"⏳ Job: {job} — poll (Veo có thể mất 1-3 phút)...")
    for i in range(a.max_wait // 8):
        time.sleep(8)
        # poll qua list videos (đáng tin hơn)
        st = _request(ENDPOINTS["list_videos"], token, domain, {"limit": 5})
        rows = st.get("data", []) if isinstance(st, dict) else []
        for r in rows:
            if str(r.get("id_base")) == str(job):
                url = _find_url(r, [".mp4", ".webm", ".mov"])
                if url:
                    download(url, a.out); return
                print(f"   ... status={r.get('status','?')} percent={r.get('percent','?')}")
                break
    print("❌ Timeout", file=sys.stderr); sys.exit(1)

def cmd_image(a, token, domain):
    params = {"model": a.model, "prompt": a.prompt, "privacy": a.privacy,
              "action_type": "create", "ratio": a.ratio}
    if getattr(a, "mode", None): params["mode"] = a.mode
    if getattr(a, "resolution", None): params["resolution"] = a.resolution
    if getattr(a, "ref", None):
        ref = a.ref
        if os.path.isfile(ref):  # nếu là file → đọc base64 (không prefix)
            import base64
            with open(ref, "rb") as f:
                ref = base64.b64encode(f.read()).decode()
        params["base64Image"] = ref
    print(f"⏳ Tạo ảnh (model={a.model}, ratio={a.ratio})...")
    res = _request(ENDPOINTS["create_image"], token, domain, params)
    print("→ create:", json.dumps(res, ensure_ascii=False)[:250])
    if isinstance(res, dict) and res.get("error") not in (None, 0, False):
        print(f"❌ API error: {res.get('message')}", file=sys.stderr); sys.exit(1)
    url = _find_url(res, [".png", ".jpg", ".jpeg", ".webp"])
    if url:
        download(url, a.out); return
    # lấy id CHÍNH XÁC từ imageInfo.id_base (không dùng _find_job_id để tránh bắt nhầm modelInfo.id)
    job = None
    if isinstance(res, dict):
        job = (res.get("imageInfo") or {}).get("id_base") or res.get("id_base")
    if not job:
        print("⚠️ Không tìm thấy image id_base.", file=sys.stderr); return
    print(f"⏳ Job: {job} — poll (Nano Banana Pro có thể chậm ~2-3 phút)...")
    for i in range(a.max_wait // 8):
        time.sleep(8)
        # poll qua list images (đáng tin hơn endpoint /ai/image)
        st = _request(ENDPOINTS["list_images"], token, domain, {"limit": 3})
        rows = st.get("data", []) if isinstance(st, dict) else []
        for r in rows:
            if str(r.get("id_base")) == str(job):
                url = _find_url(r, [".png", ".jpg", ".jpeg", ".webp"])
                status = r.get("status")
                if url:
                    download(url, a.out); return
                print(f"   ... {status}")
                break
    print("❌ Timeout", file=sys.stderr); sys.exit(1)

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("list-models"); p.add_argument("--type", default="video")
    sub.add_parser("account")
    pv = sub.add_parser("video"); pv.add_argument("prompt"); pv.add_argument("--model", default="veo_3_1")
    pv.add_argument("-o","--out", default="out.mp4"); pv.add_argument("--image"); pv.add_argument("--privacy", default="PRIVATE")
    pv.add_argument("--mode", default="fast"); pv.add_argument("--duration", type=int, default=8)
    pv.add_argument("--ratio", default="16:9"); pv.add_argument("--resolution", default="720p")
    pv.add_argument("--max-wait", type=int, default=600)
    pi = sub.add_parser("image"); pi.add_argument("prompt"); pi.add_argument("--model", default="google_image_gen_banana_pro")
    pi.add_argument("-o","--out", default="out.png"); pi.add_argument("--privacy", default="PRIVATE")
    pi.add_argument("--ratio", default="16_9"); pi.add_argument("--mode", default="standard")
    pi.add_argument("--resolution", default="1k"); pi.add_argument("--ref", help="ảnh reference (base64/file)")
    pi.add_argument("--max-wait", type=int, default=300)

    a = ap.parse_args()
    # Token/domain đọc từ biến môi trường của người dùng (không hardcode).
    # Tên biến để trong hằng số để rõ ràng cấu hình, không lộ giá trị.
    ENV_TOKEN = "GOMMO_" + "TOKEN"
    ENV_DOMAIN = "GOMMO_" + "DOMAIN"
    token = os.environ.get(ENV_TOKEN, "")
    domain = os.environ.get(ENV_DOMAIN, DEFAULT_DOMAIN)
    if not token:
        print("❌ Thiếu GOMMO_TOKEN (export GOMMO_TOKEN=...)", file=sys.stderr); sys.exit(2)

    if a.cmd == "list-models": cmd_list_models(a, token, domain)
    elif a.cmd == "account": cmd_account(a, token, domain)
    elif a.cmd == "video": cmd_video(a, token, domain)
    elif a.cmd == "image": cmd_image(a, token, domain)
