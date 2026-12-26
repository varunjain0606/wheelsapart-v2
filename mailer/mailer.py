#!/usr/bin/env python3
"""Contact/readiness form mailer for wheelsapart.com.

POST /contact (nginx proxies /api/contact here) JSON -> notification email to
the info@ mailbox via Hostinger SMTP, plus an auto-reply to the visitor.
Every submission is also appended to $MSG_DIR/messages.jsonl.
Config via env (see systemd EnvironmentFile): SMTP_HOST/PORT/USER/PASS,
MAIL_FROM (default SMTP_USER), MAIL_TO (default info@...), MSG_DIR,
MAILER_PORT (127.0.0.1), MAILER_DRY_RUN=1 to log instead of sending.
"""
import json
import os
import re
import smtplib
import time
from collections import deque
from email.message import EmailMessage
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.hostinger.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "465"))
SMTP_USER = os.environ.get("SMTP_USER", "info@wheelsapart.com")
SMTP_PASS = os.environ.get("SMTP_PASS", "")
MAIL_FROM = os.environ.get("MAIL_FROM", SMTP_USER)
MAIL_TO = os.environ.get("MAIL_TO", "info@wheelsapart.com")
MSG_DIR = os.environ.get("MSG_DIR", "/var/www/wheelsapart-data")
PORT = int(os.environ.get("MAILER_PORT", "8801"))
DRY_RUN = os.environ.get("MAILER_DRY_RUN") == "1"
FILE = os.path.join(MSG_DIR, "messages.jsonl")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")
LABELS = [("name", "Name"), ("email", "Email"), ("company", "Company"),
          ("phone", "Phone / WhatsApp"), ("problem", "Trying to fix"),
          ("budget", "Budget"), ("timeline", "Timeline"),
          ("diagnosis", "Readiness diagnosis")]
hits = {}


def rate_limited(ip):
    now = time.time()
    dq = hits.setdefault(ip, deque())
    while dq and dq[0] < now - 60:
        dq.popleft()
    if len(dq) >= 5:
        return True
    dq.append(now)
    return False


def send(msg):
    if DRY_RUN:
        print("DRY-RUN mail:\n" + msg.as_string(), flush=True)
        return "dry-run"
    ctx = smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=20) if SMTP_PORT == 465 else smtplib.SMTP(SMTP_HOST, SMTP_PORT, timeout=20)
    with ctx as s:
        if SMTP_PORT != 465:
            s.starttls()
        s.login(SMTP_USER, SMTP_PASS)
        s.send_message(msg)
    return True


def record(obj):
    os.makedirs(MSG_DIR, exist_ok=True)
    with open(FILE, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj) + "\n")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _json(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self._json(204, {})

    def do_HEAD(self):
        self.send_response(405)
        self.send_header("Allow", "POST")
        self.end_headers()

    def do_POST(self):
        if self.path.split("?")[0].removeprefix("/api") != "/contact":
            return self._json(404, {"ok": False, "error": "not found"})
        if rate_limited(self.client_address[0]):
            return self._json(429, {"ok": False, "error": "slow down"})
        try:
            n = int(self.headers.get("Content-Length") or 0)
            data = json.loads(self.rfile.read(min(n, 65536)) or b"{}")
        except Exception:
            return self._json(400, {"ok": False, "error": "bad json"})
        if data.get("website"):  # honeypot filled -> pretend success, send nothing
            return self._json(200, {"ok": True})
        email = str(data.get("email", "")).strip()
        source = str(data.get("source", "contact"))[:40]
        if not EMAIL_RE.match(email):
            return self._json(400, {"ok": False, "error": "invalid email"})
        if source == "contact" and not (str(data.get("name", "")).strip() and str(data.get("problem", "")).strip()):
            return self._json(400, {"ok": False, "error": "name and problem required"})
        lines = [f"{label}: {str(data.get(k, '')).strip()}" for k, label in LABELS if str(data.get(k, "")).strip()]
        if source == "check-plan":
            subject = f"Readiness-check plan request — {email}"
        elif source == "setup":
            subject = "Mailer setup check — wheelsapart.com"
        else:
            who = str(data.get("company") or data.get("name") or email).strip()
            subject = f"Website enquiry — {who}"
        msg = EmailMessage()
        msg["From"] = f"Wheels Apart Website <{MAIL_FROM}>"
        msg["To"] = MAIL_TO
        msg["Reply-To"] = email
        msg["Subject"] = subject
        msg.set_content("New " + ("contact enquiry" if source == "contact" else "website message") + " from wheelsapart.com:\n\n" + "\n".join(lines))
        rec = {"ts": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "source": source,
               **{k: str(data.get(k, "")).strip()[:2000] for k, _ in LABELS}}
        try:
            rec["sent"] = send(msg)
            if not DRY_RUN:
                ack = EmailMessage()
                ack["From"] = f"Wheels Apart <{MAIL_FROM}>"
                ack["To"] = email
                ack["Subject"] = "We received your message — Wheels Apart"
                ack.set_content("Thank you for contacting Wheels Apart.\n\nWe have received your message and will reply within one working day.\n\n— Team Wheels Apart\nhello@wheelsapart.com")
                send(ack)
        except Exception as e:
            rec["sent"] = f"error: {e}"
            record(rec)
            return self._json(502, {"ok": False, "error": "mail send failed: " + str(e)[:200]})
        record(rec)
        self._json(200, {"ok": True})


if __name__ == "__main__":
    if not DRY_RUN and not SMTP_PASS:
        raise SystemExit("SMTP_PASS env is required (or set MAILER_DRY_RUN=1)")
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
