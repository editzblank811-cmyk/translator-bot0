# Hindi Translate Bot (Telegram)

Send a **.epub** or **.txt** file (up to 15 MB). The bot translates **Chinese or English into Hindi** and sends the file back.

- Live progress bar with time used and time left
- Many free translate engines work together; failed or untranslated lines are retried
- EPUB layout, images and styles are kept; TXT keeps its line breaks
- Files wait in a queue (`/queue`)
- Pure Python, nothing to install

## Deploy on Render (free)

1. In Telegram, open **@BotFather**, send `/newbot` and copy the token.
2. Sign up at render.com with GitHub.
3. **New → Blueprint**, pick this repo, enter `BOT_TOKEN`, and deploy.
   (Or **New → Web Service**, Language **Docker**, Instance **Free**, add `BOT_TOKEN`.)
4. Open the Telegram bot and send `/start`.

`start.py` calls the service's own URL every 10 minutes so the free service does not sleep.
This is a workaround. If the bot stops answering, open the `onrender.com` URL once,
or add a 10-minute ping on cron-job.org as a backup.

Run only one copy of the bot per token.

## Optional settings

| Setting | Meaning |
|---|---|
| `MAX_JOBS` | Files translated at once (Dockerfile sets 1) |
| `MAX_QUEUE` / `MAX_PER_CHAT` | Waiting files in total (20) / per user (3) |
| `CACHE_MAX` | Lines kept in memory (Dockerfile sets 50000) |
| `DISABLE_ENGINES` | Comma list, e.g. `yandex,mymemory` |
| `LINGVA_URLS` | Your own list of Lingva mirrors |
| `LIBRETRANSLATE_URLS` / `LIBRETRANSLATE_API_KEY` | Your own LibreTranslate server |
| `MYMEMORY_EMAIL` | Raises the MyMemory daily limit |
| `HEDGE_AFTER` | Seconds before a slow batch is copied to another engine (5) |
| `STALL_SECONDS` | Give up if nothing translates for this long (240) |

## Limits

- Max file size 15 MB. DRM-protected EPUBs cannot be translated.
- Free Render has 512 MB RAM and 0.1 CPU, so big files can be slow.
- A restart or redeploy clears the queue; send the file again.
- Free translate engines can rate-limit.

## Tests

`python -m unittest -v` and `python -m unittest -v test_speed` (if the test files are in the repo).
