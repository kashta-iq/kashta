#!/bin/bash
# read the «بلّغ عن مشكلة» reports of كشتة
T=$(curl -s -X POST "https://identitytoolkit.googleapis.com/v1/accounts:signUp?key=AIzaSyB61iaRUlPcTiGJi-8sLI6Gc7mnMT45I-A" -H 'Content-Type: application/json' -d '{"returnSecureToken":true}' | python3 -c "import sys,json;print(json.load(sys.stdin)['idToken'])")
curl -s "https://kashta-fcd15-default-rtdb.europe-west1.firebasedatabase.app/rooms/0000/rep.json?auth=$T" > /tmp/reports.json
python3 -c "
import json,datetime;d=json.load(open('/tmp/reports.json')) or {}
for u,v in d.items():
  for k,r in v.items(): print('==',datetime.datetime.fromtimestamp(r['at']/1000),r.get('n'),r.get('v'),'|',r.get('note'));print(json.dumps(r.get('state'),ensure_ascii=False)[:400])
"
