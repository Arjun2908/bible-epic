"""How a unit gets its pictures: 'full' (core story: 1080p clips), 'lite' (720p clips from the cheaper model, enlarged at assembly) or 'paintings' (no clips).
The mode written into state/<id>.json when the unit was claimed wins; otherwise tier2_plan.json decides."""
import os, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = json.load(open(os.path.join(ROOT, 'tier2_plan.json')))
LITE_ENV = {'XAI_VIDEO_MODEL': 'grok-imagine-video-1.5-lite', 'XAI_VIDEO_RES': '720p'}

def planned(unit):
    return 'full' if unit.get('tier') == 1 else 'lite' if unit['id'] in PLAN['lite'] else 'paintings'

def mode(uid):
    unit = next((u for u in json.load(open(os.path.join(ROOT, 'story-spine.json')))['units'] if u['id'] == uid), None)
    if unit is None or unit.get('tier') == 1: return 'full'
    try: return json.load(open(os.path.join(ROOT, 'state', uid + '.json'))).get('art_mode') or planned(unit)
    except OSError: return planned(unit)
