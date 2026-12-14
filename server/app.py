"""Servidor de regalos v1. Biblioteca estándar; una instancia/un dispositivo."""
import hmac
import json
import os
import sqlite3
import uuid
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

MAX_BODY = 8192
DEMO = Path(__file__).resolve().parents[1] / "simulator" / "index.html"

def validate_id(value):
    # Identificadores canónicos permiten reintentos idempotentes.
    if not isinstance(value, str) or str(uuid.UUID(value)) != value:
        raise ValueError("id UUID inválido")
    return value

def validate_gift(data):
    if not isinstance(data, dict):
        raise ValueError("objeto requerido")
    ident = validate_id(data.get("id"))
    kind = data.get("kind")
    msg = data.get("message", "")
    if not isinstance(msg, str) or len(msg) > 500:
        raise ValueError("mensaje inválido")
    if kind == "message" and msg.strip():
        return {"id": ident, "kind": kind, "message": msg}
    if kind == "creature":
        creature = data.get("creature")
        if not isinstance(creature, dict):
            raise ValueError("criatura requerida")
        fields = {}
        for field in ("name", "element"):
            value = creature.get(field)
            if not isinstance(value, str) or not value.strip() or len(value) > 40:
                raise ValueError("campo de criatura inválido")
            fields[field] = value
        return {"id": ident, "kind": kind, "message": msg, "creature": fields}
    raise ValueError("tipo o contenido inválido")

class Store:
    def __init__(self, path):
        self.path = path
        with closing(self.connect()) as db, db:
            db.execute("CREATE TABLE IF NOT EXISTS gifts (seq INTEGER PRIMARY KEY, id TEXT UNIQUE NOT NULL, body TEXT NOT NULL, ack INTEGER NOT NULL DEFAULT 0)")

    def connect(self):
        return sqlite3.connect(self.path, timeout=5)

    def put(self, gift):
        body = json.dumps(gift, ensure_ascii=False, sort_keys=True)
        with closing(self.connect()) as db, db:
            # La transacción serializa envíos concurrentes.
            db.execute("BEGIN IMMEDIATE")
            old = db.execute("SELECT body FROM gifts WHERE id=?", (gift["id"],)).fetchone()
            if old:
                return "duplicate" if old[0] == body else "conflict"
            db.execute("INSERT INTO gifts(id,body) VALUES (?,?)", (gift["id"], body))
            return "created"

    def inbox(self):
        with closing(self.connect()) as db:
            return [json.loads(row[0]) for row in db.execute("SELECT body FROM gifts WHERE ack=0 ORDER BY seq LIMIT 20")]

    def ack(self, ident):
        with closing(self.connect()) as db, db:
            return db.execute("UPDATE gifts SET ack=1 WHERE id=?", (ident,)).rowcount > 0

def make_server(path, admin, device, port=8765):
    if min(len(admin), len(device)) < 32 or admin == device:
        raise ValueError("Usar dos tokens diferentes de al menos 32 caracteres")
    store = Store(path)

    class Handler(BaseHTTPRequestHandler):
        def reply(self, status, obj):
            body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def authorized(self, token):
            actual = self.headers.get("Authorization", "").encode("utf-8")
            if not hmac.compare_digest(actual, ("Bearer " + token).encode("utf-8")):
                self.reply(401, {"error": "unauthorized"})
                return False
            return True

        def read_json(self):
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_BODY:
                raise ValueError("tamaño inválido")
            if self.headers.get("Content-Type", "").split(";")[0].strip() != "application/json":
                raise ValueError("Content-Type inválido")
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("objeto requerido")
            return data

        def do_GET(self):
            if self.path == "/health":
                return self.reply(200, {"ok": True, "version": 1})
            if self.path == "/demo":
                body = DEMO.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Cache-Control", "no-store")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                return self.wfile.write(body)
            if self.path == "/v1/device/inbox":
                if self.authorized(device):
                    return self.reply(200, {"version": 1, "gifts": store.inbox()})
                return
            self.reply(404, {"error": "not found"})

        def do_POST(self):
            if self.path not in ("/v1/admin/gifts", "/v1/device/ack"):
                return self.reply(404, {"error": "not found"})
            is_admin = self.path == "/v1/admin/gifts"
            if not self.authorized(admin if is_admin else device):
                return
            try:
                data = self.read_json()
                if is_admin:
                    result = store.put(validate_gift(data))
                    return self.reply({"created":201,"duplicate":200,"conflict":409}[result], {"status": result})
                ident = validate_id(data.get("id"))
                found = store.ack(ident)
                return self.reply(200 if found else 404, {"ack": found})
            except (ValueError, UnicodeError, TypeError, AttributeError):
                return self.reply(400, {"error": "invalid request"})
            except sqlite3.Error:
                return self.reply(503, {"error": "retry later"})

    return ThreadingHTTPServer(("127.0.0.1", port), Handler)

if __name__ == "__main__":
    # Tokens y ruta privados mediante entorno; nunca argumentos ni repositorio.
    os.umask(0o077)
    server = make_server(os.getenv("POKE_DB", "pokecharm.sqlite"), os.environ["POKE_ADMIN_TOKEN"], os.environ["POKE_DEVICE_TOKEN"], int(os.getenv("POKE_PORT", "8765")))
    print("PokéCharm: http://127.0.0.1:" + str(server.server_port), flush=True)
    server.serve_forever()
