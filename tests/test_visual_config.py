#!/usr/bin/env python3
from __future__ import annotations

from video_pipeline.domain.visual_config import (
    CREATIVE_PAGE_TYPES,
    MOTION_RECIPES,
    TEMPLATE_FAMILIES,
    VISUAL_SUBWORLDS,
    VISUAL_WORLDS,
)
from video_pipeline.domain.design_dna import build_design_dna


def test_visual_config_keeps_avocado_dna() -> None:
    world = VISUAL_WORLDS["Avocado Cream Field Manual"]
    palette = world["palette"]

    assert palette["bg"] == "#fbf8ef"
    assert palette["panel2"] == "#f7f0df"
    assert palette["accent"] == "#2f7654"
    assert "generic AI gradient" in world["motion_avoid"]
    assert "blue tech dashboard" in world["motion_avoid"]


def test_visual_config_page_types_are_motion_ready() -> None:
    expected = {
        "Data Poster",
        "Annotated Desk",
        "Research Card",
        "Timeline Scroll",
        "Relationship Map",
        "Method Notebook",
        "Quote Editorial",
        "Before After Board",
        "Case File",
        "Signal Board",
    }

    assert expected.issubset(CREATIVE_PAGE_TYPES)
    for page_type, config in CREATIVE_PAGE_TYPES.items():
        assert config["template_family"] in TEMPLATE_FAMILIES
        assert config["motion_recipe"] in MOTION_RECIPES
        assert set(config["variants"]) == {"A", "B", "C"}


def test_visual_subworlds_stay_inside_avocado_system() -> None:
    assert VISUAL_SUBWORLDS
    for subworld in VISUAL_SUBWORLDS.values():
        assert subworld["parent"] == "Avocado Cream Field Manual"


def test_design_dna_encodes_video_workflow_principles(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    dna = build_design_dna(project)

    assert dna["visual_world"] == "Avocado Cream Field Manual"
    assert dna["brand_identity"]["account_name"] == "娇姐姐玩AI"
    assert dna["template_policy"]["required_min_template_families"] >= 4
    assert "最后 30%-40% 稳定 hold。" in dna["motion_language"]["timeline"]
    assert any("口播" in rule for rule in dna["layout_grammar"]["rules"])
    assert "phone-first" == dna["mobile_quality"]["priority"]


def test_design_dna_keeps_reference_sample_floor(tmp_path) -> None:
    project = tmp_path / "project"
    (project / "working").mkdir(parents=True)
    dna = build_design_dna(project)

    floor = dna["reference_sample_floor"]
    assert floor["positioning"] == "minimum usable level, not a final ceiling"
    assert floor["minimum_page_requirements"]["max_primary_modules"] == 1
    assert floor["minimum_page_requirements"]["min_visible_evidence_items"] >= 3
    assert floor["page_anatomy"]["subtitle_band"] == "bottom green subtitle/caption band"
