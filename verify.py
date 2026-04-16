#!/usr/bin/env python3
"""Verify that gmail-agent-shield is set up correctly on the authenticated account."""

import json
import sys
from pathlib import Path

from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.labels",
    "https://www.googleapis.com/auth/gmail.settings.basic",
]

REPO_ROOT = Path(__file__).resolve().parent
TOKEN_FILE = REPO_ROOT / "token.json"
FILTERS_FILE = REPO_ROOT / "filters.json"


def main():
    if not TOKEN_FILE.exists():
        sys.exit("token.json not found. Run `python setup.py` first.")

    creds = Credentials.from_authorized_user_file(str(TOKEN_FILE), SCOPES)
    service = build("gmail", "v1", credentials=creds)

    spec = json.loads(FILTERS_FILE.read_text())

    labels = service.users().labels().list(userId="me").execute().get("labels", [])
    label = next((l for l in labels if l["name"] == spec["label"]), None)
    if label:
        print(f"[OK] Label present: {spec['label']} ({label['id']})")
    else:
        print(f"[MISSING] Label: {spec['label']}")

    existing_filters = service.users().settings().filters().list(userId="me").execute().get("filter", [])
    for f in spec["filters"]:
        hit = next((ef for ef in existing_filters if ef.get("criteria", {}).get("query") == f["query"]), None)
        status = "OK" if hit else "MISSING"
        print(f"[{status}] Filter: {f['name']}")

    print(
        "\nReminder: filters are only one layer. Confirm:\n"
        "  - Your agent's Gmail queries include '-label:AI/Quarantine'\n"
        "  - skill-template.md content is in your agent's instructions"
    )


if __name__ == "__main__":
    main()
