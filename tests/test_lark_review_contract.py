#!/usr/bin/env python3
from __future__ import annotations

import json

from scripts import export_storyboard_to_lark_base as exporter
from scripts import sync_lark_review_feedback as syncer


def test_lark_export_schema_uses_readable_chinese_fields() -> None:
    field_names = [field["name"] for field in exporter.BASE_FIELDS]
    assert field_names[:6] == ["分镜", "状态", "修改意见", "口播稿", "画面图片", "画面动效视频"]
    assert exporter.STATUS_PENDING == "待审核"
    assert exporter.STATUS_REVISION == "需修改"
    assert exporter.STATUS_APPROVED == "已通过"
    assert exporter.RECORD_FIELDS[:4] == ["分镜", "状态", "修改意见", "口播稿"]
    assert "鍒嗛暅" not in json.dumps(exporter.BASE_FIELDS, ensure_ascii=False)


def test_lark_sync_recognizes_pass_and_blocks_missing_rows(tmp_path, monkeypatch) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    (project / "working" / "scene_manifest.json").write_text(
        json.dumps({"scenes": [{"scene_id": 1}, {"scene_id": 2}]}, ensure_ascii=False),
        encoding="utf-8",
    )

    def fake_fetch_records(base_token: str, table_id: str) -> dict:
        return {
            "data": {
                "fields": ["分镜", "状态", "修改意见"],
                "data": [["01", "已通过", ""]],
                "record_id_list": ["rec_1"],
            }
        }

    monkeypatch.setattr(syncer, "fetch_records", fake_fetch_records)
    feedback = syncer.build_feedback(project, "base", "table")
    assert feedback["decision"] == "blocked"
    assert feedback["summary"]["passed"] == 1
    assert feedback["summary"]["missing_scene_rows"] == ["02"]
    assert feedback["blocked"][0]["status"] == "缺少飞书审核行"


def test_lark_sync_legacy_fields_are_read_only_compatible(tmp_path, monkeypatch) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    (project / "working" / "scene_manifest.json").write_text(
        json.dumps({"scenes": [{"scene_id": 1}]}, ensure_ascii=False),
        encoding="utf-8",
    )

    def fake_fetch_records(base_token: str, table_id: str) -> dict:
        return {
            "data": {
                "fields": ["鍒嗛暅", "鐘舵€?", "淇敼鎰忚"],
                "data": [["01", "宸查€氳繃", ""]],
                "record_id_list": ["rec_1"],
            }
        }

    monkeypatch.setattr(syncer, "fetch_records", fake_fetch_records)
    feedback = syncer.build_feedback(project, "base", "table")
    assert feedback["decision"] == "pass"
    assert feedback["pass_status"] == "已通过"
    assert feedback["items"][0]["status"] == "已通过"
    assert feedback["legacy_fields_used"] == ["鍒嗛暅", "鐘舵€?", "淇敼鎰忚"]
