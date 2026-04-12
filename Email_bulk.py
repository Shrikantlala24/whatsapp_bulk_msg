import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import time




# ── Your Gmail credentials ────────────────────────────────────────────────────
SENDER_EMAIL = "youremail@gmail.com"
APP_PASSWORD  = "abcd efgh ijkl mnop"   # paste your 16-char app password here



# ── Participant data with emails ──────────────────────────────────────────────
participants = [
    {"name": "Tharani K",               "email": "tharani@example.com",   "type": "Solo",        "team": ""},
    # ... add all 59 participants with their emails
]

FORM_LINK = "https://docs.google.com/forms/d/e/1FAIpQLSdS1x3lWXfVVrxmHOdJnEv4D1aha-FkglK9tWS97c5xtMsfPQ/viewform"



# ── Email builder ─────────────────────────────────────────────────────────────
def build_email(name, ptype, team):
    subject = "Action Required — Code Clash 2026 Participation Confirmation"

    if ptype == "Solo":
        role_line = "You are registered as a <b>Solo Participant</b>"
        team_line = ""
    elif ptype == "Team Leader":
        role_line = f"You are registered as the <b>Team Leader of {team}</b>"
        team_line = f"<p>As team leader, please ensure your teammates also fill the form.</p>"
    else:
        role_line = f"You are registered as a <b>Member of {team}</b>"
        team_line = ""

    html_body = f"""
    <div style="font-family: Arial, sans-serif; font-size: 15px; color: #222; max-width: 600px;">
        <p>Hi <b>{name}</b>,</p>
        <p>{role_line} for <b>Code Clash - 2026</b> at RAIT, Navi Mumbai.</p>
        {team_line}
        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">

        <p>📋 <b>Action Required:</b><br>
        Please fill the form below to <b>confirm your participation</b>:</p>

        <p>
            <a href="{FORM_LINK}"
            style="background-color:#4A90E2; color:white; padding:10px 20px;
                    text-decoration:none; border-radius:5px; font-size:15px;">
            ✅ Fill Confirmation Form
            </a>
        </p>

        <p>Also, reply to this email with <b>YES</b> if you're attending or <b>NO</b> if you can't make it.</p>

        <p>⏰ <b>Please respond by [DEADLINE DATE].</b></p>

        <hr style="border: none; border-top: 1px solid #ddd; margin: 20px 0;">

        <p>Looking forward to seeing you at Code Clash 2026! 💻🔥</p>

        <p style="color: #888; font-size: 13px;">
            This message was sent to you because you registered for Code Clash 2026.<br>
            RAIT, Navi Mumbai
        </p>

    </div>
    """
    return subject, html_body

# ── Send loop ─────────────────────────────────────────────────────────────────

def send_emails(participants):
    # Connect to Gmail SMTP once, reuse for all emails
    try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()   # TLS = Transport Layer Security, encrypts the connection
        server.login(SENDER_EMAIL, APP_PASSWORD)
        print("✅ Logged into Gmail successfully\n")
    except Exception as e:
        print(f"❌ Login failed: {e}")
        return

    for i, p in enumerate(participants):
        subject, html_body = build_email(p["name"], p["type"], p["team"])

        msg = MIMEMultipart("alternative")
        msg["Subject"] = subject
        msg["From"]    = SENDER_EMAIL
        msg["To"]      = p["email"]

        msg.attach(MIMEText(html_body, "html"))  # sends as rich HTML email

        try:
            server.sendmail(SENDER_EMAIL, p["email"], msg.as_string())
            print(f"✅ [{i+1}/{len(participants)}] Sent to {p['name']} — {p['email']}")
        except Exception as e:
            print(f"❌ Failed for {p['name']}: {e}")

        time.sleep(2)  # 2 seconds between emails is enough — email is much safer than WhatsApp

    server.quit()
    print(f"\n🎉 Done! Emails sent to {len(participants)} participants.")

send_emails(participants)