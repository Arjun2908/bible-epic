# Live status page refresh

Arjun's status page is the claude.ai artifact "Bible epic status" (slug `887830ec-2b2f-4e82-a6e7-824e51127642`). It reads one database document, `status/current`, and since 25 Dec 2026 shows the finished parts to watch (`parts`) instead of the art queue.

To refresh it:
1. `python pipeline/status.py > /tmp/status.json` (from the repo root, after `git pull`).
2. Read `/tmp/status.json` and write it with the artifact tool's `db_write`: slug above, one op `{"op": "set", "path": "status/current", "data": <the JSON>, "ifVersion": <current version>}`. Get the current version first with `db_get` on `status/current`.
3. Do nothing else: do not republish the page or change its files.
