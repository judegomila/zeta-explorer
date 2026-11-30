import json, sys
for f in sys.argv[1:]:
    print('##', f)
    for l in open(f):
        try:
            r = json.loads(l)
        except Exception:
            continue
        print({k: (float('%.6g' % v) if isinstance(v, float) else v) for k, v in r.items()})
