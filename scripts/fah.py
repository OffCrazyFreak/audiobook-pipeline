# Pause or resume Folding@home around TTS tests, using the same local API as ~/.local/bin/fah-tray.
# Usage: fah.py status | pause | resume
# pause records whether FAH was folding, so resume never turns it on if the user had paused it.
import asyncio, json, os, sys
try:
    import websockets
except ImportError:
    sys.exit(0)  # without it Folding@home cannot be reached, and it is optional
URL, ORIGIN = 'ws://127.0.0.1:7396/api/websocket', 'http://localhost:7396'
MARK = os.path.expanduser('~/.cache/tts-tests-paused-fah')

async def talk(cmd=None):
    async with websockets.connect(URL, origin=ORIGIN, open_timeout=3) as ws:
        state = json.loads(await asyncio.wait_for(ws.recv(), 3))
        if cmd:
            await ws.send(json.dumps(cmd)); await asyncio.sleep(0.5)
        return state

def status():
    s = asyncio.run(talk())
    cfg = [g.get('config', {}) for g in s.get('groups', {}).values()]
    paused = all(c.get('paused') for c in cfg) if cfg else True
    running = sum(1 for u in s.get('units', []) if u.get('state') == 'RUN')
    return paused, running

action = sys.argv[1]
try:
    status()
except OSError:
    sys.exit(0)  # Folding@home is not running
if action == 'pause':
    paused, _ = status()
    if paused:
        print('already paused by you, leaving it alone')
    else:
        asyncio.run(talk({'cmd': 'state', 'state': 'pause'}))
        open(MARK, 'w').close()
elif action == 'resume':
    if os.path.exists(MARK):
        asyncio.run(talk({'cmd': 'state', 'state': 'fold'}))
        os.remove(MARK)
    else:
        print('not paused by a test, leaving it alone')
paused, running = status()
print(f"FAH: {'paused' if paused else 'folding'}, {running} unit(s) in RUN state")
