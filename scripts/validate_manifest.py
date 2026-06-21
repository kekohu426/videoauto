#!/usr/bin/env python3
import json
import sys
from pathlib import Path

try:
    import jsonschema
except ImportError:
    print('Missing dependency: jsonschema. Install with: pip install jsonschema', file=sys.stderr)
    sys.exit(2)


def main():
    if len(sys.argv) != 3:
        print('Usage: validate_manifest.py <schema.json> <manifest.json>', file=sys.stderr)
        sys.exit(1)
    schema_path = Path(sys.argv[1])
    manifest_path = Path(sys.argv[2])
    schema = json.loads(schema_path.read_text(encoding='utf-8'))
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    jsonschema.validate(instance=manifest, schema=schema)
    print('VALID')


if __name__ == '__main__':
    main()
