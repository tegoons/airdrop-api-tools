"""Output helpers."""
import json


def to_json(obj):
    return json.dumps(obj, indent=2, ensure_ascii=False)


def print_json(obj):
    print(to_json(obj))
