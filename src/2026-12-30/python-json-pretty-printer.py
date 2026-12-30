import json
raw='{"class":"10","subject":"Computer","marks":88}'
print(json.dumps(json.loads(raw),indent=2,sort_keys=True))
