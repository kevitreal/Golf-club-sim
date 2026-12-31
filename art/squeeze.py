# Gzips the binary half of each model pack in assets/ so the first load on a phone is small.
import json, base64, gzip, glob, os
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'assets')
for f in glob.glob(os.path.join(here, '*.json')):
    d = json.load(open(f))
    if 'b' not in d or d.get('z'): continue
    d['b'] = base64.b64encode(gzip.compress(base64.b64decode(d['b']), 9, mtime=0)).decode(); d['z'] = 1
    json.dump(d, open(f, 'w'), separators=(',', ':'))
