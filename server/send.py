"""CLI privada para enviar regalos desde Codex u Ovis."""
import argparse
import json
import os
import urllib.request
import uuid

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--message", default="")
    p.add_argument("--creature")
    p.add_argument("--element", default="natural")
    p.add_argument("--id", default=None, help="Reutilizar UUID al reintentar")
    a = p.parse_args()
    gift = {"id": a.id or str(uuid.uuid4()), "kind": "creature" if a.creature else "message", "message": a.message}
    if a.creature:
        gift["creature"] = {"name": a.creature, "element": a.element}
    # Mostrar ID antes de enviar permite reintentar tras una caída.
    print("ID:", gift["id"], flush=True)
    req = urllib.request.Request("http://127.0.0.1:" + os.getenv("POKE_PORT","8765") + "/v1/admin/gifts",
        data=json.dumps(gift).encode(), headers={"Content-Type":"application/json","Authorization":"Bearer "+os.environ["POKE_ADMIN_TOKEN"]}, method="POST")
    with urllib.request.urlopen(req, timeout=10) as res:
        print(res.read().decode())

if __name__ == "__main__":
    main()
