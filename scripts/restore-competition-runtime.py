#!/usr/bin/env python3
"""Verify and reassemble external runtime bundle parts copied from delivery media."""

import json
from pathlib import Path
import runpy


restore = runpy.run_path(str(Path(__file__).with_name('restore-competition-models.py')))['restore']


def main():
    root = Path(__file__).resolve().parent.parent / 'competition-assets' / 'runtime-bundles'
    with (root / 'runtime-manifest.json').open('r', encoding='utf-8') as handle:
        manifest = json.load(handle)
    restore(root, manifest)


if __name__ == '__main__':
    main()
