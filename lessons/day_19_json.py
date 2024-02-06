# JSON
import json
data = '{"name": "Kshitija", "skills": ["Python"]}'
parsed = json.loads(data)
print("Parsed:", parsed["name"])
print("Dumped:", json.dumps(parsed))
