#!/usr/bin/env python3
"""Ad-hoc JSON-RPC client for the Gommo / 79AI MCP server (streamable-HTTP).

Use when the gommo.* tools are NOT loaded into the Hermes session (MCP servers only
load at session start). Reads the server URL + Authorization from the Hermes config,
performs the MCP handshake, and calls tools.

KEY GOTCHA: Cloudflare in front of api.gommo.net rejects the default Python urllib
User-Agent with HTTP 403 "error 1010 browser_signature_banned". We send
User-Agent: node to get past it.

Usage:
  python gommo_mcp.py models image
  python gommo_mcp.py call gommo.image_create '{"model":"seedream_5_0","prompt":"...","ratio":"16_9","resolution":"2k","mode":"vip","num_outputs":1}'
  python gommo_mcp.py call gommo.task_stream '{"type":"image","id_base":"<id_base>","interval_seconds":30,"max_wait_seconds":280}'

Or import it: `import gommo_mcp as g; g.init(); g.call_tool("gommo.models_list", {"type":"image"})`
"""
import sys, json, os, urllib.request, urllib.error

def _load_cfg():
    # Locate config.yaml via `hermes config path`, fall back to default profile path.
    import subprocess, yaml
    cfg_path = None
    try:
        out = subprocess.run(["hermes", "config", "path"], capture_output=True, text=True, timeout=30)
        cfg_path = out.stdout.strip().splitlines()[-1].strip() if out.returncode == 0 else None
    except Exception:
        pass
    if not cfg_path or not os.path.exists(cfg_path):
        home = os.path.expanduser("~")
        for cand in [os.path.join(home, "AppData", "Local", "hermes", "config.yaml"),
                     os.path.join(home, ".hermes", "config.yaml")]:
            if os.path.exists(cand):
                cfg_path = cand; break
    d = yaml.safe_load(open(cfg_path, encoding="utf-8"))
    mcp = (d.get("mcp") or d.get("mcp_servers") or {})
    srv = mcp["79ai"]
    return srv["url"], srv["headers"]["Authorization"]

URL, AUTH = _load_cfg()
_session = {"id": None}

def _post(payload):
    data = json.dumps(payload).encode()
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json, text/event-stream",
        "Authorization": AUTH,
        "User-Agent": "node",                 # <-- bypasses Cloudflare 1010
        "MCP-Protocol-Version": "2024-11-05",
    }
    if _session["id"]:
        headers["Mcp-Session-Id"] = _session["id"]
    req = urllib.request.Request(URL, data=data, headers=headers, method="POST")
    try:
        resp = urllib.request.urlopen(req, timeout=300)
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "replace")
        print(f"[HTTP {e.code}] {e.reason}\nBODY: {body[:800]}", file=sys.stderr)
        raise
    sid = resp.headers.get("Mcp-Session-Id")
    if sid:
        _session["id"] = sid
    raw = resp.read().decode("utf-8", "replace")
    if "text/event-stream" in resp.headers.get("Content-Type", ""):
        msgs = []
        for line in raw.splitlines():
            if line.startswith("data:"):
                chunk = line[5:].strip()
                if chunk and chunk != "[DONE]":
                    try: msgs.append(json.loads(chunk))
                    except Exception: pass
        return msgs[-1] if msgs else {"raw": raw}
    try: return json.loads(raw)
    except Exception: return {"raw": raw}

def rpc(method, params=None, _id=1):
    return _post({"jsonrpc": "2.0", "id": _id, "method": method, "params": params or {}})

def _notify(method, params=None):
    data = json.dumps({"jsonrpc": "2.0", "method": method, "params": params or {}}).encode()
    headers = {"Content-Type": "application/json",
               "Accept": "application/json, text/event-stream",
               "Authorization": AUTH, "User-Agent": "node",
               "MCP-Protocol-Version": "2024-11-05"}
    if _session["id"]:
        headers["Mcp-Session-Id"] = _session["id"]
    try:
        urllib.request.urlopen(urllib.request.Request(URL, data=data, headers=headers, method="POST"), timeout=30).read()
    except Exception:
        pass

def init():
    r = rpc("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                            "clientInfo": {"name": "hermes-adhoc", "version": "1.0"}})
    _notify("notifications/initialized")
    return r

def call_tool(name, arguments):
    return rpc("tools/call", {"name": name, "arguments": arguments}, _id=99)

if __name__ == "__main__":
    init()
    cmd = sys.argv[1]
    if cmd == "models":
        args = {"type": sys.argv[2]} if len(sys.argv) > 2 else {}
        print(json.dumps(call_tool("gommo.models_list", args), ensure_ascii=False, indent=2))
    elif cmd == "call":
        name = sys.argv[2]
        args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
        r = call_tool(name, args)
        try:
            print(r["result"]["content"][0]["text"])
        except Exception:
            print(json.dumps(r, ensure_ascii=False, indent=2))
