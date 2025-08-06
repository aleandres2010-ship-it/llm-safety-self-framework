import json

def save_jsonld(data, filepath):
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)