#!/bin/bash
# remove the self-test players ("T") from the GO list
T=$(curl -s -X POST "https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=AIzaSyB61iaRUlPcTiGJi-8sLI6Gc7mnMT45I-A" -H 'Content-Type: application/json' -d '{"returnSecureToken":true}' | python3 -c "import sys,json;print(json.load(sys.stdin)['idToken'])"); B=https://kashta-fcd15-default-rtdb.europe-west1.firebasedatabase.app/rooms/0000
for k in $(curl -s "$B/mgo.json?auth=$T" | python3 -c "import sys,json;d=json.load(sys.stdin) or {};print(' '.join(k for k,v in d.items() if v.get('n')=='T'))"); do curl -s -o /dev/null -X DELETE "$B/mgo/$k.json?auth=$T"; curl -s -o /dev/null -X DELETE "$B/mgoh/$k.json?auth=$T"; done
for k in $(curl -s "$B/u.json?auth=$T" | python3 -c "import sys,json;d=json.load(sys.stdin) or {};print(' '.join(k for k,v in d.items() if (v or {}).get('n')=='T'))"); do curl -s -o /dev/null -X DELETE "$B/u/$k.json?auth=$T"; done
curl -s "$B/mgo.json?auth=$T" | python3 -c "import sys,json;d=json.load(sys.stdin) or {};print(len(d),[v.get('n') for v in d.values()])"
