# OAuth setup (one-time, ~5 minutes)

The Python scripts (`setup.py`, `verify.py`) need an OAuth client credential to call the Gmail API on your behalf. Google Cloud Console is the canonical way to get one.

## Steps

1. Go to https://console.cloud.google.com/ and create a new project (or pick an existing one). A project is free; the name doesn't matter.
2. Enable the Gmail API for the project: **APIs & Services → Library → search "Gmail API" → Enable**.
3. Configure the OAuth consent screen: **APIs & Services → OAuth consent screen**.
   - User type: **External** (consumer Gmail) or **Internal** (Google Workspace org)
   - App name: anything — e.g. `gmail-agent-shield`
   - User support email: your email
   - Scopes: you can skip adding scopes here; they'll be requested at runtime
   - Test users (if External): add your own Gmail address
   - Publishing status: leave in **Testing** — no need to verify the app for personal use
4. Create OAuth client credentials: **APIs & Services → Credentials → Create Credentials → OAuth client ID**.
   - Application type: **Desktop app**
   - Name: anything
   - Click Create, then **Download JSON**
5. Rename the downloaded file to `credentials.json` and save it in the root of this repo.
6. Run `python setup.py`. A browser window will open for you to grant consent. Accept all requested scopes.

## Testing-mode caveat (consumer Gmail)

Google policy: consumer Gmail (`@gmail.com`) accounts can only run OAuth apps in **Testing** mode — you cannot verify the app for production use of your own mailbox. That's fine for this use case, with one gotcha: refresh tokens issued by a Testing-mode app expire every 7 days. If your `token.json` stops working, just delete it and re-run `python setup.py` to re-consent.

Google Workspace accounts (`@yourcompany.com`) can use **Internal** consent and avoid this expiration entirely.

## Scopes this repo requests

- `gmail.labels` — create and list labels
- `gmail.settings.basic` — create, list, delete filters
- `gmail.modify` — only used when you pass `--backfill` to apply filters to existing messages

Nothing else. No send, no read of individual message bodies. You can verify this at https://myaccount.google.com/permissions.

## Revoking

If you want to remove access later, go to https://myaccount.google.com/permissions, find the app name you configured, and click Remove. Your filters and labels stay (they're server-side Gmail state) — you just revoke this repo's ability to manage them.
