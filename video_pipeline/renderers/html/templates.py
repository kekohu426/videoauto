#!/usr/bin/env python3
from __future__ import annotations


APPROVED_CREATIVE_PAGE_TYPES = {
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


APPROVED_TEMPLATE_FAMILIES = {
    "Hero",
    "Track",
    "Inspection",
    "Case File",
    "Timeline Film",
    "Map",
    "Checklist",
    "Quote Poster",
    "Before After Bench",
    "Radar",
    "Summary",
    "Data Evidence Stack",
    "Reading Margin Notes",
    "Argument Card",
}


def is_approved_page_type(value: str | None) -> bool:
    return bool(value in APPROVED_CREATIVE_PAGE_TYPES)


CREATIVE_RENDER_PRIORITY = (
    ("Data Poster", None, "render_creative_data_poster"),
    ("Research Card", None, "render_creative_research_card"),
    ("Timeline Scroll", None, "render_creative_timeline_board"),
    ("Method Notebook", None, "render_creative_method_notebook"),
    ("Relationship Map", None, "render_creative_relationship_map"),
    ("Before After Board", None, "render_before_after_bench"),
    ("Quote Editorial", None, "render_creative_quote_editorial"),
)


FAMILY_RENDERERS = {
    "Hero": "render_hero",
    "Track": "render_track",
    "Split": "render_split",
    "Loop": "render_loop",
    "Inspection": "render_inspection",
    "Gate": "render_gate",
    "Stack": "render_stack",
    "Radar": "render_radar",
    "Case File": "render_case_file",
    "Checklist": "render_checklist",
    "Summary": "render_summary",
    "Quote Poster": "render_quote_poster",
    "Formula Board": "render_formula_board",
    "Quadrant": "render_quadrant",
    "Decision Tree": "render_decision_tree",
    "Funnel": "render_funnel",
    "Timeline Film": "render_timeline_film",
    "Leaderboard": "render_leaderboard",
    "Conversation": "render_conversation",
    "Evidence Wall": "render_evidence_wall",
    "Data Evidence Stack": "render_data_evidence_stack",
    "Before After Bench": "render_before_after_bench",
    "Reading Margin Notes": "render_reading_margin_notes",
    "Argument Card": "render_argument_card",
    "Anatomy": "render_anatomy",
    "Scorecard": "render_scorecard",
    "Myth Fact": "render_myth_fact",
    "Pyramid": "render_pyramid",
    "Canvas Grid": "render_canvas_grid",
    "Calendar": "render_calendar",
    "Spotlight": "render_spotlight",
    "Workflow Device": "render_workflow_device",
    "Paper Table": "render_paper_table",
}


def renderer_name_for(page_type: str, template_family: str | None) -> tuple[str, bool]:
    """Return renderer function name and whether it needs screenshot_dir."""
    if template_family == "Argument Card":
        return "render_argument_card", False
    for creative, excluded_families, renderer_name in CREATIVE_RENDER_PRIORITY:
        if page_type == creative and (not excluded_families or template_family not in excluded_families):
            return renderer_name, False
    renderer_name = FAMILY_RENDERERS.get(str(template_family or ""), "render_map")
    return renderer_name, renderer_name == "render_inspection"
