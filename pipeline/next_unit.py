#!/usr/bin/env python3
"""Work queue for parallel scheduled runs. One small file per unit in state/ so runs do not collide on a shared ledger.
  next_unit.py              -> shows the unit this run should work on (a stale unfinished one first, else the next unclaimed)
  next_unit.py --claim      -> also writes/refreshes state/<id>.json; commit and push it at once to hold the claim
  next_unit.py --summary    -> progress and estimated spend
State file: {"id", "status": claimed|written|stills|selected|clips|banked|blocked, "claimed_at", "updated_at", "images", "clip_seconds", "cost_usd" (copy from review/<id>/manifest.json), "next_step", "notes"}
A unit not updated for STALE_HOURS and not banked may be resumed by any run. Update the file (and push) after every step."""
import sys, os, json, glob, datetime as dt
if os.path.exists(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'GENERATION_OVER')) and '--summary' not in sys.argv: sys.exit('GENERATION IS OVER: read COMPILE.md and use pipeline/next_task.py')
from art_mode import PLAN, planned
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
STALE_HOURS = 2.0; BUDGET_USD = 24800; PRICE_IMAGE = 0.07; PRICE_CLIP_SECOND = 0.22    # deliberately pessimistic prices
DEADLINE = dt.date(2027, 12, 31); GOSPELS_NO_LATER_THAN = dt.date(2027, 12, 31)   # Arjun, 24 Dec 2026: the xAI credits did not expire on 30 Nov; no known expiry now
now = dt.datetime.now(dt.timezone.utc)
units = json.load(open(os.path.join(ROOT, 'story-spine.json')))['units']
state = {}
for f in glob.glob(os.path.join(ROOT, 'state', '*.json')):
    s = json.load(open(f)); state[s['id']] = s
for s in state.values():      # the manifest written by the workflow holds the real running cost; state files often lag behind it
    try: s['cost_usd'] = max(s.get('cost_usd') or 0, json.load(open(os.path.join(ROOT, 'review', s['id'], 'manifest.json'))).get('cost_usd') or 0)
    except (OSError, ValueError): pass
images = sum(s.get('images', 0) for s in state.values()); secs = sum(s.get('clip_seconds', 0) for s in state.values())
est = sum(s['cost_usd'] if s.get('cost_usd') else s.get('images', 0) * PRICE_IMAGE + s.get('clip_seconds', 0) * PRICE_CLIP_SECOND for s in state.values())   # real cost where recorded
banked = sum(1 for s in state.values() if s['status'] == 'banked')
if '--summary' in sys.argv:
    by = {}
    for s in state.values(): by[s['status']] = by.get(s['status'], 0) + 1
    print(f'{banked}/{len(units)} banked | {by} | {images} images, {secs:.0f} clip seconds | pessimistic estimate ${est:,.0f} of ${BUDGET_USD:,} cap'); sys.exit(0)
if now.date() > DEADLINE: print('DEADLINE PASSED: do not trigger generation. Assemble banked units instead.'); sys.exit(3)
if est >= BUDGET_USD: print(f'BUDGET STOP: pessimistic estimate ${est:,.0f} reached the ${BUDGET_USD:,} cap. Do not trigger generation.'); sys.exit(4)
def age(s): return (now - dt.datetime.fromisoformat(s['updated_at'])).total_seconds() / 3600
order = units
if now.date() >= GOSPELS_NO_LATER_THAN:      # do not let the Gospels miss the credit deadline
    order = [u for u in units if u['season'] == 8] + [u for u in units if u['season'] != 8]
tier1_open = [u for u in units if u.get('tier') == 1 and state.get(u['id'], {}).get('status') not in ('banked', 'blocked')]
if tier1_open: order = [u for u in order if u.get('tier') == 1]      # the core story first: no tier 2 unit while a core unit is unfinished (Arjun's $3,500 of 25 Dec 2026 is for the core)
pick = next((u for u in order if u['id'] in state and state[u['id']]['status'] not in ('banked', 'blocked') and age(state[u['id']]) > STALE_HOURS), None)
resume = pick is not None
if pick is None: pick = next((u for u in order if u['id'] not in state), None)
if pick is None: print('NOTHING TO CLAIM: every unit is banked or in progress' + (f' ({len(tier1_open)} core units still open; tier 2 waits for them).' if tier1_open else '.')); sys.exit(5)
art = state.get(pick['id'], {}).get('art_mode') or planned(pick)
if art == 'lite' and not resume:      # keep enough money back for every other open unit; if that no longer fits, this one becomes paintings only
    usd = PLAN['usd']; keep = 0
    for u in units:
        s = state.get(u['id'], {})
        if u.get('tier') == 1 or u['id'] == pick['id'] or s.get('status') in ('banked', 'blocked'): continue
        m = s.get('art_mode') or planned(u); keep += max(0, usd['paintings' if m == 'lite' and not s else m] - (s.get('cost_usd') or 0))
    if est + keep + usd['lite'] > BUDGET_USD: art = 'paintings'; print(f'MONEY: ${est:,.0f} spent and ${keep:,.0f} kept for other units, so this story gets paintings instead of clips.')
print('ART MODE: ' + {'full': 'full (1080p clips)', 'lite': 'lite (720p clips from the Lite model; see "Outside the core" in PIPELINE.md)', 'paintings': 'paintings (NO clips; see "Outside the core" in PIPELINE.md)'}[art])
print(('RESUME ' if resume else 'NEW ') + json.dumps(pick, ensure_ascii=False))
if resume: print('previous state: ' + json.dumps(state[pick['id']], ensure_ascii=False))
if '--claim' in sys.argv:
    s = state.get(pick['id'], dict(id=pick['id'], status='claimed', claimed_at=now.isoformat(timespec='seconds'), images=0, clip_seconds=0, next_step='write episode file', notes=''))
    s['updated_at'] = now.isoformat(timespec='seconds'); s['art_mode'] = art; s['claim'] = os.urandom(4).hex()      # makes every claim unique: two workers who claimed one unit in the same second wrote identical files, so git saw no conflict and both kept it (s05e06e, 25 Dec 2026)
    json.dump(s, open(os.path.join(ROOT, 'state', pick['id'] + '.json'), 'w'), indent=1); print('claimed', pick['id'])
