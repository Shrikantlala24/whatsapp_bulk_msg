# whatsapp_bulk_msg

A small Python script that sends personalized WhatsApp messages in bulk using
WhatsApp Web. It builds a message per participant, sends it with
`pywhatkit.sendwhatmsg_instantly`, and keeps logs of successes and failures so
reruns skip contacts that were already messaged.

## What it does

- Sends WhatsApp messages to a list of participants.
- Personalizes the message based on participant role (Solo, Team Leader, Member).
- Waits between messages and pauses between batches to reduce ban risk.
- Retries failed sends and records failures to a separate log.
- Skips participants already logged as sent.

## Requirements

- Windows (tested path for Edge is Windows-specific).
- Python 3.8+.
- Google Chrome or Microsoft Edge installed (Edge is used by default).
- WhatsApp Web is accessible and you can scan the QR code.
- Python packages:
	- `pywhatkit`
	- `pandas` (imported but not used in current script; optional if you remove it)

Install dependencies:

```bash
pip install pywhatkit pandas
```

## How it works

1. Registers Microsoft Edge as the browser for `webbrowser`.
2. Builds a message with `build_message()` using participant fields.
3. Sends messages using `pywhatkit.sendwhatmsg_instantly()`.
4. Writes logs:
	 - `sent_log.json` for successful sends.
	 - `failed_log.json` for failed sends after all retries.
5. Enforces timing controls to reduce rate limits and bans.

## Setup and usage

1. Open [wtsp_bulk.py](wtsp_bulk.py) and update these parts:

	 - **Participants list**: replace placeholders with real names and phone
		 numbers. Phone numbers must include the country code, for example
		 `+919876543210`.
	 - **FORM_LINK**: set your form URL.
	 - **[DEADLINE DATE]** inside `build_message()`.

2. (Optional) Adjust timing values near the top of the send loop:

	 - `MSG_DELAY`: seconds between messages.
	 - `BATCH_SIZE`: how many messages to send before a pause.
	 - `BATCH_PAUSE`: seconds to wait between batches.
	 - `WAIT_TIME`: WhatsApp Web load time per message.
	 - `MAX_RETRIES` and `RETRY_DELAY`.

3. Run the script:

```bash
python wtsp_bulk.py
```

4. The first message will open WhatsApp Web. Scan the QR code if prompted.

## Files created

- `sent_log.json`: appended each successful send.
- `failed_log.json`: appended when all retries fail.

These files are read at startup so reruns skip already sent numbers.

## Notes and limitations

- This uses WhatsApp Web automation. Keep the browser visible and logged in.
- Large batches can trigger rate limits or bans. Increase delays if needed.
- Your system must not sleep during execution.
- The script does not validate phone numbers or detect duplicates beyond logs.

## Troubleshooting

- **Edge path error**: update the path in `webbrowser.BackgroundBrowser` if
	Edge is installed elsewhere, or register Chrome instead.
- **WhatsApp Web not loading**: increase `WAIT_TIME`.
- **Frequent failures**: increase `MSG_DELAY` and `BATCH_PAUSE`, reduce
	`BATCH_SIZE`, and make sure the browser remains active.

## Example message output

```
Hi <NAME>!

You're registered as a *Solo participant* for *Code Clash - 2026* at RAIT, Navi Mumbai.

Action Required:
Please fill this form to confirm your participation:
<FORM_LINK_URL>

Also, reply to this message with YES if you're attending or NO if you can't make it.

Please respond by <DEADLINE DATE>.

Looking forward to seeing you there!
```
