import webbrowser
webbrowser.register(
    'edge',
    None,
    webbrowser.BackgroundBrowser("C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe")
)
webbrowser.get('edge')

import pywhatkit
import pandas as pd
import time
import json
from pathlib import Path

# ── Participant data (parsed from your document) ──────────────────────────────

participants = [
    # SOLOS
    # {"name": "<SOLO_NAME_1>", "phone": "+<COUNTRY_CODE><NUMBER>", "type": "Solo", "team": ""},
    # {"name": "<SOLO_NAME_2>", "phone": "+<COUNTRY_CODE><NUMBER>", "type": "Solo", "team": ""},

    # # TEAM 1
    # {"name": "<TEAM_1_LEADER>", "phone": "+<COUNTRY_CODE><NUMBER>", "type": "Team Leader", "team": "Team 1"},
    # {"name": "<TEAM_1_MEMBER_1>", "phone": "+<COUNTRY_CODE><NUMBER>", "type": "Member", "team": "Team 1"},

    # # TEAM 2
    # {"name": "<TEAM_2_LEADER>", "phone": "+<COUNTRY_CODE><NUMBER>", "type": "Team Leader", "team": "Team 2"},
    # {"name": "<TEAM_2_MEMBER_1>", "phone": "+<COUNTRY_CODE><NUMBER>", "type": "Member", "team": "Team 2"},
    {"name": "Umang mishra", "phone": "<COUNTRY_CODE><NUMBER>", "type": "Solo",        "team": ""}

]

# ── Message builder ───────────────────────────────────────────────────────────

FORM_LINK = "<FORM_LINK_URL>"

def build_message(name, ptype, team):
    # Line 1: greeting
    greeting = f"Hi {name}! 👋"

    # Line 2: role-specific line
    if ptype == "Solo":
        role_line = "You're registered as a *Solo participant* for *Code Clash - 2026* at RAIT, Navi Mumbai."
    elif ptype == "Team Leader":
        role_line = f"You're registered as the *Team Leader of {team}* for *Code Clash - 2026* at RAIT, Navi Mumbai."
    else:
        role_line = f"You're registered as a *Member of {team}* for *Code Clash - 2026* at RAIT, Navi Mumbai."

    # Form + confirmation ask
    body = (
        f"{greeting}\n\n"
        f"{role_line}\n\n"
        f"📋 *Action Required:*\n"
        f"Please fill this form to *confirm your participation*:\n"
        f"{FORM_LINK}\n\n"
        f"✅ Also, reply to this message with *YES* if you're attending or *NO* if you can't make it.\n\n"
        f"⏰ Please respond by [DEADLINE DATE].\n\n"
        f"Looking forward to seeing you there! 💻🔥"
    )
    return body

# ── Send loop ─────────────────────────────────────────────────────────────────

BATCH_SIZE   = 50
MSG_DELAY    = 20    # seconds between messages (increase for slow internet)
BATCH_PAUSE  = 7200  # 2 hours between batches
WAIT_TIME    = 20    # seconds for WhatsApp Web to load
MAX_RETRIES  = 3
RETRY_DELAY  = 15    # seconds before retry

SENT_LOG_PATH   = Path("sent_log.json")
FAILED_LOG_PATH = Path("failed_log.json")

def load_log(path):
    if path.exists():
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            return []
    return []

def save_log(path, data):
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")

sent_log = load_log(SENT_LOG_PATH)
failed_log = load_log(FAILED_LOG_PATH)
sent_phones = {item["phone"] for item in sent_log}

for i, p in enumerate(participants):
    if p["phone"] in sent_phones:
        print(f"↩️  Skipping {p['name']} (already sent)")
        continue

    msg = build_message(p["name"], p["type"], p["team"])

    sent_ok = False
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            pywhatkit.sendwhatmsg_instantly(
                phone_no=p["phone"],
                message=msg,
                wait_time=WAIT_TIME,
                tab_close=True
            )
            print(f"✅ [{i+1}/{len(participants)}] Sent to {p['name']} ({p['type']})")
            sent_ok = True
            sent_log.append({"name": p["name"], "phone": p["phone"], "type": p["type"], "team": p["team"]})
            save_log(SENT_LOG_PATH, sent_log)
            sent_phones.add(p["phone"])
            break
        except Exception as e:
            print(f"❌ Attempt {attempt}/{MAX_RETRIES} failed for {p['name']}: {e}")
            time.sleep(RETRY_DELAY)

    if not sent_ok:
        failed_log.append({"name": p["name"], "phone": p["phone"], "type": p["type"], "team": p["team"]})
        save_log(FAILED_LOG_PATH, failed_log)

    # Batch pause every 50 messages
    if (i + 1) % BATCH_SIZE == 0 and (i + 1) < len(participants):
        print(f"\n⏸ Batch done. Pausing 2 hours to avoid ban...\n")
        time.sleep(BATCH_PAUSE)
    else:
        time.sleep(MSG_DELAY)


print(f"\n🎉 Done! Sent to {len(participants)} participants.")


### What the messages look like

# **For a Solo participant (e.g. <SOLO_NAME>):**
# ```
# Hi <SOLO_NAME>! 👋

# You're registered as a *Solo participant* for *Code Clash - 2026* at RAIT, Navi Mumbai.

# 📋 *Action Required:*
# Please fill this form to *confirm your participation*:
# https://docs.google.com/forms/d/e/...

# ✅ Also, reply with *YES* if attending or *NO* if you can't make it.

# ⏰ Please respond by [DEADLINE DATE].

# Looking forward to seeing you there! 💻🔥
# ```

# **For a Team Leader (e.g. <TEAM_LEADER_NAME>):**
# ```
# Hi <TEAM_LEADER_NAME>! 👋

# You're registered as the *Team Leader of Team 2* for *Code Clash - 2026* at RAIT, Navi Mumbai.
# ...