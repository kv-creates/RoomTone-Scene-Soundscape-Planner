import json
def run(root):
 scenes=[('arrival','low','rain','sparse'),('discovery','medium','room-tone','pulse'),('chase','high','city','dense'),('aftermath','low','wind','open')];r=[{'scene':s,'emotional_intensity':i,'ambience':a,'rhythmic_density':d} for s,i,a,d in scenes];p=root/'artifacts/soundscape_plan.json';p.parent.mkdir(exist_ok=True);p.write_text(json.dumps(r,indent=2));return p
