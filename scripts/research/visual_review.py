#!/usr/bin/env python3
import json
import sys
from pathlib import Path


def resolve_media_path(raw_path: str, manifest_path: Path) -> Path:
    path = Path(raw_path)
    if path.is_absolute():
        return path
    return (manifest_path.parent / path).resolve()


def main():
    if len(sys.argv) != 4:
        print('Usage: visual_review.py <scene_manifest.json> <preproduction_manifest.json> <output_review.json>')
        raise SystemExit(1)
    manifest_path = Path(sys.argv[1]).resolve()
    preprod_path = Path(sys.argv[2]).resolve()
    out_path = Path(sys.argv[3]).resolve()
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    preprod = json.loads(preprod_path.read_text(encoding='utf-8'))
    storyboard_by_id = {s['scene_id']: s for s in preprod.get('storyboard', [])}
    scene_reviews = []
    screenshot_ready = 0
    failures = []
    for scene in manifest.get('scenes', []):
        sid = scene.get('scene_id')
        story = storyboard_by_id.get(sid, {})
        image_path = resolve_media_path(scene.get('image') or '', manifest_path) if scene.get('image') else None
        image_exists = bool(image_path and image_path.exists() and image_path.stat().st_size > 0)
        must_show_text = story.get('must_show_text') or []
        overlay_texts = scene.get('overlay_texts') or []
        entities = story.get('must_show_entities') or []
        metadata_values = set(must_show_text + overlay_texts + [e.get('value', '') for e in entities])
        required_values_present = all(value in metadata_values for value in must_show_text)
        has_screenshot_reason = bool(story.get('screenshot_reason'))
        if has_screenshot_reason:
            screenshot_ready += 1
        passed = image_exists and bool(must_show_text) and required_values_present and has_screenshot_reason
        if not passed:
            failures.append(sid)
        scene_reviews.append({
            'scene_id': sid,
            'image': str(image_path) if image_path else None,
            'image_exists': image_exists,
            'must_show_text': must_show_text,
            'overlay_texts': overlay_texts,
            'must_show_entities': entities,
            'screenshot_reason': story.get('screenshot_reason'),
            'metadata_checks_passed': passed,
            'notes': 'v1 review checks structured metadata and file existence; use manual/OCR review for final text accuracy.',
        })
    passed = not failures and screenshot_ready >= 2
    review = {
        'decision': 'pass' if passed else 'rewrite',
        'screenshot_ready_scene_count': screenshot_ready,
        'failed_scene_ids': failures,
        'scene_reviews': scene_reviews,
    }
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(review, ensure_ascii=False, indent=2), encoding='utf-8')
    print(str(out_path))
    if not passed:
        raise SystemExit(2)


if __name__ == '__main__':
    main()
