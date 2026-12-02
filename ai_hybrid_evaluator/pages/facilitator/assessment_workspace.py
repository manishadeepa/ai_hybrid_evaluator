"""
Assessment Workspace — tabbed page for a single assessment.

Tabs (state-based, no route change):
  1. Question Paper  ← built in this feature
  2. Evaluation      ← placeholder (Feature 4)
  3. Results         ← placeholder (Feature 5)
"""

import reflex as rx
from ai_hybrid_evaluator.components.locked_controls import locked_control
from ai_hybrid_evaluator.components.layout.facilitator_shell import facilitator_shell
from ai_hybrid_evaluator.state.facilitator_state import FacilitatorState
from ai_hybrid_evaluator.theme import COLORS, FONT_BODY, FONT_DISPLAY

# 12-hour minute-level time options (1,440 options covering 00-59 minutes across AM/PM)
TIME_PICKER_OPTIONS: list[str] = [
    f"{h:02d}:{m:02d} {p}"
    for p in ("AM", "PM")
    for h in [12] + list(range(1, 12))
    for m in range(60)
]
TIME_PICKER_OPTIONS_VAR = rx.Var.create(TIME_PICKER_OPTIONS)


# ──────────────────────────────────────────────────────────────────────────────
# Tab bar
# ──────────────────────────────────────────────────────────────────────────────

def workspace_tab(label: str, icon: str, key: str, active_tab) -> rx.Component:
    """active_tab is a Reflex Var — all conditionals must use rx.cond."""
    is_active = active_tab == key
    return rx.box(
        rx.hstack(
            rx.icon(
                icon,
                size=14,
                color=rx.cond(is_active, COLORS["primary"], COLORS["slate"]),
            ),
            rx.text(
                label,
                font_family=FONT_BODY,
                size="2",
                weight=rx.cond(is_active, "bold", "regular"),
                color=rx.cond(is_active, COLORS["primary"], COLORS["slate"]),
            ),
            spacing="2",
            align_items="center",
        ),
        padding="0.65em 1.2em",
        border_bottom=rx.cond(
            is_active,
            f"2px solid {COLORS['primary']}",
            "2px solid transparent",
        ),
        cursor="pointer",
        on_click=FacilitatorState.set_workspace_tab(key),
        _hover={"border_bottom": f"2px solid {COLORS['line']}"},
    )


def workspace_tab_bar() -> rx.Component:
    return rx.hstack(
        workspace_tab("Question Paper", "file-spreadsheet", "question_paper",
                      FacilitatorState.active_workspace_tab),
        workspace_tab("Evaluation", "pencil-line", "evaluation",
                      FacilitatorState.active_workspace_tab),
        workspace_tab("Weightage", "sliders-horizontal", "weightage",
                      FacilitatorState.active_workspace_tab),
        workspace_tab("Results", "bar-chart-2", "results",
                      FacilitatorState.active_workspace_tab),
        spacing="0",
        border_bottom=f"1px solid {COLORS['line']}",
        width="100%",
        padding_bottom="0",
        margin_bottom="1.8em",
        flex_wrap="wrap",
        overflow_x="auto",
    )


# ──────────────────────────────────────────────────────────────────────────────
# Question Paper Tab (Test-wise Upload & Real File Browsing)
# ──────────────────────────────────────────────────────────────────────────────

def test_qp_status_pill(test_name: str, is_final: bool) -> rx.Component:
    """Selectable test button at the top of the Question Paper tab."""
    is_active = FacilitatorState.selected_test_name == test_name
    has_file = FacilitatorState.current_assessment_qp_dict.contains(test_name)
    return rx.box(
        rx.hstack(
            rx.cond(
                is_final,
                rx.icon("award", size=14, color=rx.cond(is_active, "#B45309", COLORS["slate"])),
                rx.icon("file-text", size=14, color=rx.cond(is_active, COLORS["primary"], COLORS["slate"])),
            ),
            rx.vstack(
                rx.text(
                    test_name,
                    font_family=FONT_BODY,
                    size="2",
                    weight=rx.cond(is_active, "bold", "medium"),
                    color=rx.cond(
                        is_active,
                        rx.cond(is_final, "#92400E", COLORS["primary"]),
                        COLORS["ink"],
                    ),
                ),
                rx.cond(
                    has_file,
                    rx.hstack(
                        rx.box(width="6px", height="6px", border_radius="50%", background="#027A48"),
                        rx.text("QP Uploaded", font_family=FONT_BODY, size="1", color="#027A48", weight="medium"),
                        spacing="1",
                        align_items="center",
                    ),
                    rx.hstack(
                        rx.box(width="6px", height="6px", border_radius="50%", background="#D97706"),
                        rx.text("Pending QP", font_family=FONT_BODY, size="1", color="#D97706"),
                        spacing="1",
                        align_items="center",
                    ),
                ),
                spacing="0",
                align_items="start",
            ),
            spacing="2",
            align_items="center",
        ),
        padding="0.6em 1em",
        border_radius="10px",
        cursor="pointer",
        background=rx.cond(
            is_active,
            rx.cond(is_final, "#FEF3C7", COLORS["primary_soft"]),
            COLORS["surface"],
        ),
        border=rx.cond(
            is_active,
            rx.cond(is_final, "1.5px solid #F59E0B", f"1.5px solid {COLORS['primary']}"),
            f"1px solid {COLORS['line']}",
        ),
        on_click=FacilitatorState.set_selected_test(test_name),
        _hover={"background": rx.cond(is_active, rx.cond(is_final, "#FEF3C7", COLORS["primary_soft"]), COLORS["canvas"])},
    )


def active_test_uploaded_card() -> rx.Component:
    """Card shown when active test has a question paper uploaded."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.box(
                    rx.icon("file-spreadsheet", size=26, color="#027A48"),
                    background="#ECFDF3",
                    padding="0.8em",
                    border_radius="10px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.vstack(
                    rx.text(
                        FacilitatorState.current_test_filename,
                        font_family=FONT_BODY,
                        size="3",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.icon("circle-check", size=13, color="#027A48"),
                        rx.text(
                            "Question Paper Uploaded for ", FacilitatorState.selected_test_name,
                            font_family=FONT_BODY,
                            size="1",
                            color="#027A48",
                            weight="medium",
                        ),
                        spacing="1",
                        align_items="center",
                    ),
                    spacing="0",
                    align_items="start",
                ),
                rx.spacer(),
                rx.hstack(
                    rx.button(
                        rx.icon("eye", size=13),
                        "View Questions",
                        on_click=FacilitatorState.open_qp_preview(FacilitatorState.selected_test_name, FacilitatorState.selected_assessment_name),
                        size="1",
                        variant="soft",
                        color_scheme="indigo",
                        font_family=FONT_BODY,
                    ),
                    locked_control(rx.button(
                        rx.icon("refresh-cw", size=13),
                        "Replace",
                        on_click=FacilitatorState.start_replacing_qp(FacilitatorState.selected_test_name),
                        disabled=FacilitatorState.is_selected_test_locked,
                        size="1",
                        variant="outline",
                        color_scheme="gray",
                        font_family=FONT_BODY,
                    ), FacilitatorState.is_selected_test_locked),
                    locked_control(rx.button(
                        rx.icon("trash-2", size=13),
                        "Remove",
                        on_click=FacilitatorState.remove_current_test_question_paper,
                        disabled=FacilitatorState.is_selected_test_locked,
                        size="1",
                        variant="soft",
                        color_scheme="red",
                        font_family=FONT_BODY,
                    ), FacilitatorState.is_selected_test_locked),
                    spacing="2",
                    align_items="center",
                ),
                spacing="3",
                align_items="center",
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border="1px solid #A6F4C5",
        border_radius="12px",
        padding="1.3em 1.5em",
        width="100%",
    )


def active_test_dropzone_card() -> rx.Component:
    """Browse & Dropzone card for uploading question paper for active test."""
    return rx.box(
        rx.vstack(
            rx.cond(
                FacilitatorState.is_replacing_qp & FacilitatorState.has_current_test_qp,
                rx.hstack(
                    rx.box(
                        rx.icon("info", size=15, color="#B45309"),
                        background="#FEF3C7",
                        padding="0.3em",
                        border_radius="4px",
                    ),
                    rx.text(
                        "Replacing question paper for ", FacilitatorState.selected_test_name, ". Choose a new file to replace the existing one.",
                        font_family=FONT_BODY,
                        size="2",
                        color="#92400E",
                        weight="medium",
                    ),
                    rx.spacer(),
                    rx.button(
                        rx.icon("x", size=13),
                        "Cancel Replace",
                        on_click=FacilitatorState.cancel_replacing_qp,
                        size="1",
                        variant="outline",
                        color_scheme="gray",
                        font_family=FONT_BODY,
                    ),
                    spacing="2",
                    align_items="center",
                    width="100%",
                    background="#FFFBEB",
                    border="1px solid #FDE68A",
                    padding="0.6em 1em",
                    border_radius="8px",
                    margin_bottom="0.8em",
                ),
            ),
            locked_control(rx.upload(
                rx.vstack(
                    rx.box(
                        rx.icon("cloud-upload", size=32, color=COLORS["primary"]),
                        background=COLORS["primary_soft"],
                        padding="0.85em",
                        border_radius="50%",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.vstack(
                        rx.text(
                            "Upload Question Paper for ", FacilitatorState.selected_test_name,
                            font_family=FONT_BODY,
                            size="3",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            "Click Browse to select file from your computer or drag & drop here",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                            text_align="center",
                        ),
                        spacing="0",
                        align_items="center",
                    ),
                    rx.button(
                        rx.icon("folder-open", size=15),
                        "Browse File",
                        size="2",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        type="button",
                        _hover={"background": COLORS["primary_hover"]},
                    ),

                    align_items="center",
                    spacing="2",
                ),
                id="test_qp_file_upload",
                disabled=FacilitatorState.is_selected_test_locked,
                border=f"2px dashed {COLORS['line']}",
                border_radius="12px",
                padding="2em 1.5em",
                background=COLORS["canvas"],
                width="100%",
                cursor="pointer",
                accept={
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": [".xlsx"],
                    "application/vnd.ms-excel": [".xls"],
                    "application/pdf": [".pdf"],
                    "application/vnd.openxmlformats-officedocument.wordprocessingml.document": [".docx"],
                    "application/msword": [".doc"],
                    "text/csv": [".csv"],
                },
                max_files=1,
            ), FacilitatorState.is_selected_test_locked),
            # File selection feedback and confirm upload button
            rx.cond(
                rx.selected_files("test_qp_file_upload").length() > 0,
                rx.box(
                    rx.hstack(
                        # File icon — fixed, never shrinks
                        rx.box(
                            rx.icon("file-check-2", size=18, color="#027A48"),
                            background="#ECFDF3",
                            padding="0.4em",
                            border_radius="6px",
                            flex_shrink="0",
                        ),
                        # Middle info — flexible, shrinks, truncates long filenames on one line
                        rx.box(
                            rx.text(
                                "Selected file ready to upload:",
                                font_family=FONT_BODY,
                                size="1",
                                color=COLORS["slate"],
                                white_space="nowrap",
                                overflow="hidden",
                                text_overflow="ellipsis",
                            ),
                            rx.text(
                                rx.selected_files("test_qp_file_upload")[0],
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color=COLORS["ink"],
                                white_space="nowrap",
                                overflow="hidden",
                                text_overflow="ellipsis",
                            ),
                            flex="1",
                            min_width="0",
                            overflow="hidden",
                        ),
                        # Upload button — fixed, never shrinks or overflows
                        locked_control(rx.button(
                            rx.icon("upload", size=14),
                            "Upload to ", FacilitatorState.selected_test_name,
                            on_click=FacilitatorState.handle_upload_for_test(rx.upload_files(upload_id="test_qp_file_upload")),
                            disabled=FacilitatorState.is_selected_test_locked,
                            size="2",
                            background="#027A48",
                            color="white",
                            font_family=FONT_BODY,
                            flex_shrink="0",
                            white_space="nowrap",
                            _hover={"background": "#05603A"},
                        ), FacilitatorState.is_selected_test_locked),
                        spacing="3",
                        align_items="center",
                        width="100%",
                    ),
                    background="#ECFDF3",
                    border="1px solid #A6F4C5",
                    border_radius="10px",
                    padding="0.8em 1.2em",
                    width="100%",
                    margin_top="1em",
                ),
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.5em",
        width="100%",
    )


def question_paper_overview_row(test_name: str, is_final: bool) -> rx.Component:
    has_file = FacilitatorState.current_assessment_qp_dict.contains(test_name)
    fname = FacilitatorState.current_assessment_qp_dict.get(test_name, "")
    is_active = FacilitatorState.selected_test_name == test_name
    return rx.table.row(
        rx.table.cell(
            rx.hstack(
                rx.cond(
                    is_final,
                    rx.icon("award", size=15, color="#B45309"),
                    rx.icon("file-text", size=15, color=COLORS["primary"]),
                ),
                rx.text(test_name, font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                spacing="2",
                align_items="center",
            )
        ),
        rx.table.cell(
            rx.cond(
                has_file,
                rx.hstack(
                    rx.icon("file-spreadsheet", size=14, color="#027A48"),
                    rx.text(fname, font_family=FONT_BODY, size="2", color=COLORS["ink"], weight="medium"),
                    spacing="1",
                    align_items="center",
                ),
                rx.text("No question paper uploaded", font_family=FONT_BODY, size="2", color=COLORS["placeholder"]),
            )
        ),
        rx.table.cell(
            rx.cond(
                has_file,
                rx.badge("Uploaded", color_scheme="green", variant="soft", size="1", font_family=FONT_BODY),
                rx.badge("Pending", color_scheme="orange", variant="soft", size="1", font_family=FONT_BODY),
            )
        ),
        rx.table.cell(
            rx.hstack(
                rx.cond(
                    has_file,
                    rx.button(
                        rx.icon("eye", size=12),
                        "View",
                        on_click=FacilitatorState.open_qp_preview(test_name, FacilitatorState.selected_assessment_name),
                        size="1",
                        variant="soft",
                        color_scheme="indigo",
                        font_family=FONT_BODY,
                    ),
                ),
                locked_control(rx.button(
                    rx.cond(has_file, "Replace", "Browse & Upload"),
                    on_click=FacilitatorState.start_replacing_qp(test_name),
                    disabled=FacilitatorState.current_test_lock_states.get(test_name, False),
                    size="1",
                    variant=rx.cond(is_active, "solid", "outline"),
                    color_scheme=rx.cond(is_final, "amber", "indigo"),
                    font_family=FONT_BODY,
                ), FacilitatorState.current_test_lock_states.get(test_name, False)),
                rx.cond(
                    has_file,
                    locked_control(rx.button(
                        rx.icon("trash-2", size=12),
                        on_click=FacilitatorState.remove_test_question_paper(test_name),
                        disabled=FacilitatorState.current_test_lock_states.get(test_name, False),
                        size="1",
                        variant="ghost",
                        color=COLORS["danger"],
                        _hover={"background": "#FEE4E2"},
                    ), FacilitatorState.current_test_lock_states.get(test_name, False)),
                ),
                spacing="2",
                align_items="center",
            )
        ),
    )


def test_management_card(test: dict) -> rx.Component:
    t_name = test["name"]
    t_date = test["date"]
    is_final = test["is_final"]
    has_file = test["has_qp"]
    is_active = FacilitatorState.selected_test_name == t_name

    return rx.box(
        rx.hstack(
            # Left: Icon & Info
            rx.hstack(
                rx.box(
                    rx.cond(
                        is_final,
                        rx.icon("award", size=20, color="#D97706"),
                        rx.icon("file-text", size=20, color=COLORS["primary"]),
                    ),
                    background=rx.cond(
                        is_final,
                        "#FEF3C7",
                        "#EDE9FE",
                    ),
                    padding="0.65em",
                    border_radius="10px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    flex_shrink=0,
                ),
                rx.vstack(
                    rx.text(
                        t_name,
                        font_family=FONT_BODY,
                        size="3",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.icon("calendar", size=13, color=COLORS["slate"]),
                        rx.vstack(
                            rx.text("Test Date", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                            rx.text(
                                rx.cond(t_date != "", t_date, "Not scheduled"),
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color=COLORS["ink"],
                            ),
                            spacing="0",
                            align_items="start",
                        ),
                        spacing="2",
                        align_items="start",
                        padding_top="0.3em",
                    ),
                    spacing="0",
                    align_items="start",
                ),
                spacing="3",
                align_items="start",
            ),
            rx.spacer(),
            # Right: Status badge & Actions
            rx.vstack(
                rx.hstack(
                    rx.cond(
                        has_file,
                        rx.badge(
                            rx.hstack(
                                rx.icon("circle-check", size=12),
                                rx.text("Question Paper Uploaded"),
                                spacing="1",
                                align_items="center",
                            ),
                            color_scheme="green",
                            variant="soft",
                            size="1",
                            border_radius="12px",
                            padding="0.3em 0.7em",
                        ),
                        rx.badge(
                            rx.hstack(
                                rx.icon("clock", size=12),
                                rx.text("Pending Question Paper"),
                                spacing="1",
                                align_items="center",
                            ),
                            color_scheme="amber",
                            variant="soft",
                            size="1",
                            border_radius="12px",
                            padding="0.3em 0.7em",
                        ),
                    ),
                    rx.menu.root(
                        rx.menu.trigger(
                            rx.icon_button(
                                rx.icon("ellipsis-vertical", size=14),
                                variant="ghost",
                                color_scheme="gray",
                                size="1",
                                cursor="pointer",
                            ),
                        ),
                        rx.menu.content(
                            rx.cond(
                                has_file,
                                rx.menu.item(
                                    "View Question Paper",
                                    on_click=FacilitatorState.open_qp_preview(t_name, FacilitatorState.selected_assessment_name),
                                ),
                            ),
                            locked_control(rx.menu.item(
                                rx.cond(has_file, "Replace Question Paper", "Upload Question Paper"),
                                on_click=FacilitatorState.start_replacing_qp(t_name),
                                disabled=test["is_locked"],
                            ), test['is_locked']),
                            rx.cond(
                                has_file,
                                locked_control(rx.menu.item(
                                    "Remove Question Paper",
                                    on_click=FacilitatorState.remove_test_question_paper(t_name),
                                    color="red",
                                    disabled=test["is_locked"],
                                ), test['is_locked']),
                            ),
                            rx.menu.separator(),
                            locked_control(rx.menu.item(
                                "Delete Test",
                                on_click=FacilitatorState.facilitator_remove_test(t_name),
                                color="red",
                                disabled=test["is_locked"],
                            ), test['is_locked']),
                        ),
                    ),
                    spacing="2",
                    align_items="center",
                ),
                rx.button(
                    "Manage",
                    rx.icon("arrow-right", size=13),
                    on_click=FacilitatorState.set_selected_test(t_name),
                    size="1",
                    variant="outline",
                    color_scheme="gray",
                    font_family=FONT_BODY,
                    border_radius="6px",
                    margin_top="0.8em",
                    cursor="pointer",
                ),
                align_items="end",
                spacing="0",
            ),
            width="100%",
            align_items="start",
        ),
        padding="1.1em 1.3em",
        border_radius="12px",
        background=rx.cond(is_active, "#FAFAFE", COLORS["surface"]),
        border=rx.cond(
            is_active,
            f"1.5px solid {COLORS['primary']}",
            f"1px solid {COLORS['line']}",
        ),
        cursor="pointer",
        on_click=FacilitatorState.set_selected_test(t_name),
        _hover={
            "border_color": rx.cond(is_active, COLORS["primary"], "#CBD5E1"),
            "background": rx.cond(is_active, "#FAFAFE", "#FAFAFC"),
        },
        transition="all 0.15s ease",
        width="100%",
    )


def test_management_left_column() -> rx.Component:
    assessment = FacilitatorState.my_assessments[FacilitatorState.selected_assessment_index]
    test_items = assessment["test_items"]

    return rx.vstack(
        # Section Header
        rx.hstack(
            rx.vstack(
                rx.text(
                    "Test Management",
                    font_family=FONT_DISPLAY,
                    size="4",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.text(
                    "Create and manage tests for this assessment.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                rx.text(
                    "Select a test to upload or replace its question paper.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                spacing="0",
                align_items="start",
            ),
            rx.spacer(),
            rx.button(
                rx.icon("plus", size=14),
                "Add Test",
                on_click=FacilitatorState.open_add_test_modal,
                size="2",
                background=COLORS["primary"],
                color="white",
                font_family=FONT_BODY,
                border_radius="8px",
                _hover={"background": COLORS["primary_hover"]},
                cursor="pointer",
            ),
            width="100%",
            align_items="start",
            padding_bottom="0.5em",
        ),
        # Cards List
        rx.vstack(
            rx.foreach(
                test_items,
                test_management_card,
            ),
            spacing="3",
            width="100%",
        ),
        spacing="3",
        width="100%",
        align_items="stretch",
    )


def question_paper_right_column() -> rx.Component:
    return rx.vstack(
        # ── Top Card (Selected Test Summary) ──
        rx.hstack(
            rx.hstack(
                rx.box(
                    rx.cond(
                        FacilitatorState.is_selected_test_summative,
                        rx.icon("award", size=22, color="#D97706"),
                        rx.icon("file-text", size=22, color=COLORS["primary"]),
                    ),
                    background=rx.cond(
                        FacilitatorState.is_selected_test_summative,
                        "#FEF3C7",
                        "#EDE9FE",
                    ),
                    padding="0.65em",
                    border_radius="10px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.vstack(
                    rx.text(
                        FacilitatorState.selected_test_name,
                        font_family=FONT_DISPLAY,
                        size="4",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.text(
                            "Test Date: ",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        rx.text(
                            rx.cond(
                                FacilitatorState.current_selected_test_date != "",
                                FacilitatorState.current_selected_test_date,
                                "Not scheduled",
                            ),
                            font_family=FONT_BODY,
                            size="2",
                            weight="medium",
                            color=COLORS["ink"],
                        ),
                        spacing="1",
                        align_items="center",
                    ),
                    spacing="0",
                    align_items="start",
                ),
                spacing="3",
                align_items="center",
            ),
            rx.spacer(),
            rx.hstack(
                rx.cond(
                    FacilitatorState.has_current_test_qp,
                    rx.badge(
                        rx.hstack(
                            rx.icon("circle-check", size=13),
                            rx.text("Question Paper Uploaded"),
                            spacing="1",
                            align_items="center",
                        ),
                        color_scheme="green",
                        variant="soft",
                        size="2",
                        border_radius="16px",
                        padding="0.3em 0.8em",
                    ),
                    rx.badge(
                        rx.hstack(
                            rx.icon("clock", size=13),
                            rx.text("Pending Question Paper"),
                            spacing="1",
                            align_items="center",
                        ),
                        color_scheme="amber",
                        variant="soft",
                        size="2",
                        border_radius="16px",
                        padding="0.3em 0.8em",
                    ),
                ),
                rx.menu.root(
                    rx.menu.trigger(
                        rx.icon_button(
                            rx.icon("ellipsis-vertical", size=16),
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                        ),
                    ),
                    rx.menu.content(
                        rx.cond(
                            FacilitatorState.has_current_test_qp,
                            rx.menu.item(
                                "View File",
                                on_click=FacilitatorState.open_qp_preview(FacilitatorState.selected_test_name, FacilitatorState.selected_assessment_name),
                            ),
                        ),
                        locked_control(rx.menu.item(
                            rx.cond(FacilitatorState.has_current_test_qp, "Replace File", "Upload File"),
                            on_click=FacilitatorState.start_replacing_qp(FacilitatorState.selected_test_name),
                            disabled=FacilitatorState.is_selected_test_locked,
                        ), FacilitatorState.is_selected_test_locked),
                        rx.cond(
                            FacilitatorState.has_current_test_qp,
                            locked_control(rx.menu.item(
                                "Remove Question Paper",
                                on_click=FacilitatorState.remove_current_test_question_paper,
                                color="red",
                                disabled=FacilitatorState.is_selected_test_locked,
                            ), FacilitatorState.is_selected_test_locked),
                        ),
                        rx.menu.separator(),
                        locked_control(rx.menu.item(
                            "Delete Test",
                            on_click=FacilitatorState.facilitator_remove_test(FacilitatorState.selected_test_name),
                            color="red",
                            disabled=FacilitatorState.is_selected_test_locked,
                        ), FacilitatorState.is_selected_test_locked),
                    ),
                ),
                spacing="2",
                align_items="center",
            ),
            width="100%",
            align_items="center",
            background=COLORS["surface"],
            border=f"1px solid {COLORS['line']}",
            border_radius="12px",
            padding="1.1em 1.4em",
        ),

        # ── Question Paper Section ──
        rx.vstack(
            rx.hstack(
                rx.icon("file-text", size=16, color=COLORS["ink"]),
                rx.text(
                    "Question Paper",
                    font_family=FONT_BODY,
                    size="3",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
                padding_top="0.6em",
            ),
            # Content Card
            rx.cond(
                FacilitatorState.has_current_test_qp & ~FacilitatorState.is_replacing_qp,
                # Uploaded Card View
                rx.box(
                    rx.vstack(
                        rx.box(
                            rx.icon("cloud-upload", size=30, color="#7C3AED"),
                            background="#F5F3FF",
                            padding="0.9em",
                            border_radius="50%",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        rx.text(
                            "Question Paper Uploaded",
                            font_family=FONT_BODY,
                            size="3",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.hstack(
                            rx.text(
                                FacilitatorState.current_test_filename,
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["slate"],
                                weight="medium",
                            ),
                            rx.text(
                                "(2.4 MB)",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["placeholder"],
                            ),
                            spacing="1",
                            align_items="center",
                        ),
                        rx.cond(
                            FacilitatorState.is_selected_test_locked,
                            rx.badge("Locked · View only", color_scheme="gray", variant="soft"),
                        ),
                        rx.hstack(
                            rx.button(
                                rx.icon("eye", size=14),
                                "View File",
                                variant="outline",
                                color_scheme="gray",
                                font_family=FONT_BODY,
                                size="2",
                                border_radius="8px",
                                on_click=FacilitatorState.open_qp_preview(FacilitatorState.selected_test_name, FacilitatorState.selected_assessment_name),
                                cursor="pointer",
                            ),
                            locked_control(rx.button(
                                rx.icon("refresh-cw", size=14),
                                "Replace File",
                                background=COLORS["primary"],
                                color="white",
                                font_family=FONT_BODY,
                                size="2",
                                border_radius="8px",
                                on_click=FacilitatorState.start_replacing_qp(FacilitatorState.selected_test_name),
                                disabled=FacilitatorState.is_selected_test_locked,
                                _hover={"background": COLORS["primary_hover"]},
                                cursor="pointer",
                            ), FacilitatorState.is_selected_test_locked),
                            spacing="3",
                            align_items="center",
                            padding_top="0.5em",
                        ),

                        spacing="2",
                        align_items="center",
                        width="100%",
                        padding="3.5em 2em",
                    ),
                    border=f"1.5px dashed {COLORS['line']}",
                    border_radius="14px",
                    background="#FAFAFC",
                    width="100%",
                ),
                # Dropzone View (when pending or replacing)
                rx.box(
                    rx.vstack(
                        rx.cond(
                            FacilitatorState.is_replacing_qp,
                            rx.hstack(
                                rx.text(
                                    "Replacing file for ", FacilitatorState.selected_test_name,
                                    font_family=FONT_BODY,
                                    size="2",
                                    color="#92400E",
                                ),
                                rx.spacer(),
                                rx.button(
                                    "Cancel",
                                    size="1",
                                    variant="ghost",
                                    on_click=FacilitatorState.cancel_replacing_qp,
                                ),
                                width="100%",
                                background="#FFFBEB",
                                padding="0.4em 0.8em",
                                border_radius="6px",
                            ),
                        ),
                        locked_control(rx.upload(
                            rx.vstack(
                                rx.box(
                                    rx.icon("cloud-upload", size=30, color=COLORS["primary"]),
                                    background="#F5F3FF",
                                    padding="0.9em",
                                    border_radius="50%",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.text(
                                    "Upload Question Paper for ", FacilitatorState.selected_test_name,
                                    font_family=FONT_BODY,
                                    size="3",
                                    weight="bold",
                                    color=COLORS["ink"],
                                ),
                                rx.text(
                                    "Drag & drop file here or click Browse File",
                                    font_family=FONT_BODY,
                                    size="2",
                                    color=COLORS["slate"],
                                ),
                                rx.button(
                                    rx.icon("folder-open", size=14),
                                    "Browse File",
                                    variant="outline",
                                    color_scheme="indigo",
                                    font_family=FONT_BODY,
                                    size="2",
                                    border_radius="8px",
                                    cursor="pointer",
                                ),

                                spacing="2",
                                align_items="center",
                                width="100%",
                            ),
                            id="test_qp_file_upload",
                            disabled=FacilitatorState.is_selected_test_locked,
                            padding="3.5em 2em",
                            width="100%",
                        ), FacilitatorState.is_selected_test_locked),
                        rx.cond(
                            rx.selected_files("test_qp_file_upload"),
                            rx.hstack(
                                rx.foreach(
                                    rx.selected_files("test_qp_file_upload"),
                                    lambda f: rx.badge(f, color_scheme="indigo", size="2"),
                                ),
                                rx.spacer(),
                                locked_control(rx.button(
                                    rx.icon("upload", size=14),
                                    "Confirm Upload",
                                    on_click=FacilitatorState.handle_upload_for_test(rx.upload_files(upload_id="test_qp_file_upload")),
                                    disabled=FacilitatorState.is_selected_test_locked,
                                    background="#027A48",
                                    color="white",
                                    size="2",
                                    border_radius="8px",
                                    _hover={"background": "#05603A"},
                                ), FacilitatorState.is_selected_test_locked),
                                spacing="2",
                                width="100%",
                                padding="0.8em 1.2em",
                                background="#ECFDF3",
                                border_radius="8px",
                                align_items="center",
                            ),
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    border=f"1.5px dashed {COLORS['line']}",
                    border_radius="14px",
                    background="#FAFAFC",
                    width="100%",
                ),
            ),
            # Status Banner
            rx.cond(
                FacilitatorState.has_current_test_qp,
                rx.box(
                    rx.hstack(
                        rx.icon("circle-check", size=20, color="#027A48"),
                        rx.vstack(
                            rx.text(
                                "Question paper is ready for evaluation.",
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color="#027A48",
                            ),
                            rx.text(
                                "You can replace the file if needed.",
                                font_family=FONT_BODY,
                                size="1",
                                color="#027A48",
                            ),
                            spacing="0",
                            align_items="start",
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    background="#ECFDF3",
                    border="1px solid #A6F4C5",
                    border_radius="10px",
                    padding="0.9em 1.2em",
                    width="100%",
                ),
                rx.box(
                    rx.hstack(
                        rx.icon("clock", size=20, color="#B45309"),
                        rx.vstack(
                            rx.text(
                                "Question paper pending upload.",
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color="#92400E",
                            ),
                            rx.text(
                                "Upload a question paper above so candidates can take this test.",
                                font_family=FONT_BODY,
                                size="1",
                                color="#92400E",
                            ),
                            spacing="0",
                            align_items="start",
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    background="#FFFBEB",
                    border="1px solid #FDE68A",
                    border_radius="10px",
                    padding="0.9em 1.2em",
                    width="100%",
                ),
            ),
            spacing="3",
            width="100%",
            align_items="stretch",
        ),
        spacing="4",
        width="100%",
        align_items="stretch",
    )


def tests_tab_card(test: dict) -> rx.Component:
    """Reference-image style full-width test card with QP status and actions."""
    t_name = test["name"]
    t_date = test["date"]
    is_final = test["is_final"]
    has_file = test["has_qp"]
    is_selected_test = FacilitatorState.selected_test_name == t_name

    return rx.box(
        rx.hstack(
            # Left: Icon box
            rx.box(
                rx.icon("file-text", size=22, color="#7C3AED"),
                background="#F5F3FF",
                padding="0.85em",
                border_radius="12px",
                display="flex",
                align_items="center",
                justify_content="center",
                flex_shrink=0,
            ),
            # Center: Name, type badge, date, QP status
            rx.vstack(
                rx.hstack(
                    rx.text(
                        t_name,
                        font_family=FONT_DISPLAY,
                        size="3",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.badge(
                        rx.cond(is_final, "Summative", "Formative"),
                        color_scheme=rx.cond(is_final, "purple", "blue"),
                        variant="soft",
                        size="1",
                        border_radius="12px",
                        padding="0.2em 0.7em",
                    ),
                    spacing="2",
                    align_items="center",
                ),
                rx.cond(
                    test["is_locked"],
                    rx.badge("Locked · View only", color_scheme="gray", variant="soft"),
                ),
                rx.hstack(
                    rx.icon("calendar", size=13, color=COLORS["slate"]),
                    rx.text(
                        "Test Date: ",
                        font_family=FONT_BODY,
                        size="2",
                        color=COLORS["slate"],
                    ),
                    rx.text(
                        rx.cond(t_date != "", t_date, "Not scheduled"),
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    spacing="1",
                    align_items="center",
                ),
                rx.cond(
                    has_file,
                    rx.hstack(
                        rx.icon("circle-check", size=14, color="#10B981"),
                        rx.text(
                            "Question Paper Uploaded",
                            font_family=FONT_BODY,
                            size="2",
                            color="#047857",
                            weight="medium",
                        ),
                        spacing="1",
                        align_items="center",
                        background="#ECFDF5",
                        border="1px solid #A7F3D0",
                        border_radius="20px",
                        padding="0.2em 0.8em",
                    ),
                    rx.hstack(
                        rx.icon("clock", size=14, color="#64748B"),
                        rx.text(
                            "No Question Paper",
                            font_family=FONT_BODY,
                            size="2",
                            color="#64748B",
                            weight="medium",
                        ),
                        spacing="1",
                        align_items="center",
                        background="#F8FAFC",
                        border="1px solid #E2E8F0",
                        border_radius="20px",
                        padding="0.2em 0.8em",
                    ),
                ),
                spacing="1",
                align_items="start",
            ),
            rx.spacer(),
            # Vertical divider
            rx.box(
                width="1px",
                height="54px",
                background="#F1F5F9",
                margin_x="0.5em",
                flex_shrink=0,
            ),
            # Right: Action buttons + 3-dot menu
            rx.hstack(
                # Lock Test is backed by persisted creator-owned state.
                locked_control(rx.button(
                    rx.icon("lock", size=14),
                    rx.cond(test["is_locked"], "Locked", "Lock Test"),
                    on_click=FacilitatorState.open_lock_test_confirmation(test["test_id"]),
                    disabled=rx.cond(
                        test["is_locked"],
                        True,
                        rx.cond(
                            test["can_lock"],
                            FacilitatorState.lock_test_request_in_progress,
                            True,
                        ),
                    ),
                    title=rx.cond(
                        test["is_locked"],
                        "Locked",
                        rx.cond(test["can_lock"], "", "Only the facilitator who created this test can evaluate or lock it."),
                    ),
                    size="2",
                    variant="outline",
                    color_scheme="gray",
                    color="#1E293B",
                    font_family=FONT_BODY,
                    border_radius="8px",
                    cursor="pointer",
                ), test['is_locked']),
                # View File (only when QP uploaded)
                rx.cond(
                    has_file,
                    rx.button(
                        rx.icon("eye", size=14),
                        "View File",
                        on_click=FacilitatorState.open_qp_preview(t_name, FacilitatorState.selected_assessment_name),
                        size="2",
                        variant="outline",
                        color_scheme="gray",
                        color="#1E293B",
                        font_family=FONT_BODY,
                        border_radius="8px",
                        cursor="pointer",
                    ),
                ),
                # Replace File / Upload File
                rx.cond(
                    has_file,
                    locked_control(rx.button(
                        rx.icon("refresh-cw", size=14),
                        "Replace File",
                        on_click=FacilitatorState.start_replacing_qp(t_name),
                        disabled=test["is_locked"],
                        size="2",
                        background="#4F46E5",
                        color="white",
                        font_family=FONT_BODY,
                        border_radius="8px",
                        _hover={"background": "#4338CA"},
                        cursor="pointer",
                    ), test['is_locked']),
                    locked_control(rx.button(
                        rx.icon("upload", size=14),
                        "Upload File",
                        on_click=FacilitatorState.start_replacing_qp(t_name),
                        disabled=test["is_locked"],
                        size="2",
                        variant="outline",
                        color_scheme="indigo",
                        font_family=FONT_BODY,
                        border_radius="8px",
                        cursor="pointer",
                    ), test['is_locked']),
                ),
                # 3-dot menu
                rx.menu.root(
                    rx.menu.trigger(
                        rx.icon_button(
                            rx.icon("ellipsis-vertical", size=14),
                            variant="outline",
                            color_scheme="gray",
                            size="2",
                            border_radius="8px",
                            cursor="pointer",
                        ),
                    ),
                    rx.menu.content(
                        rx.cond(
                            has_file,
                            rx.menu.item(
                                "View Question Paper",
                                on_click=FacilitatorState.open_qp_preview(t_name, FacilitatorState.selected_assessment_name),
                            ),
                        ),
                        locked_control(rx.menu.item(
                            rx.cond(has_file, "Replace Question Paper", "Upload Question Paper"),
                            on_click=FacilitatorState.start_replacing_qp(t_name),
                            disabled=test["is_locked"],
                        ), test['is_locked']),
                        rx.cond(
                            has_file,
                            locked_control(rx.menu.item(
                                "Remove Question Paper",
                                on_click=FacilitatorState.remove_test_question_paper(t_name),
                                color="red",
                                disabled=test["is_locked"],
                            ), test['is_locked']),
                        ),
                        rx.menu.separator(),
                        locked_control(rx.menu.item(
                            "Delete Test",
                            on_click=FacilitatorState.facilitator_remove_test(t_name),
                            color="red",
                            disabled=test["is_locked"],
                        ), test['is_locked']),
                    ),
                ),
                spacing="2",
                align_items="center",
                flex_shrink=0,
            ),
            spacing="3",
            align_items="center",
            width="100%",
        ),
        padding="1.2em 1.4em",
        border_radius="12px",
        background=rx.cond(is_selected_test, "#FAF8FF", COLORS["surface"]),
        border=rx.cond(
            is_selected_test,
            "1.5px solid #7C3AED",
            f"1px solid {COLORS['line']}",
        ),
        width="100%",
        _hover={"border_color": rx.cond(is_selected_test, "#6D28D9", "#CBD5E1"), "background": rx.cond(is_selected_test, "#F5F0FF", "#FAFAFC")},
        transition="all 0.15s ease",
        cursor="pointer",
        on_click=FacilitatorState.select_test_card(t_name),
    )


def tests_tab() -> rx.Component:
    """Tests tab — full-width card list matching the reference image."""
    assessment = FacilitatorState.my_assessments[FacilitatorState.selected_assessment_index]
    test_items = assessment["test_items"]

    # When no tests configured
    empty_state = rx.center(
        rx.vstack(
            rx.box(
                rx.icon("layers", size=36, color=COLORS["primary"]),
                background=COLORS["primary_soft"],
                padding="1.2em",
                border_radius="50%",
            ),
            rx.text("No tests yet", font_family=FONT_DISPLAY, size="4", weight="bold", color=COLORS["ink"]),
            rx.text("Get started by adding tests to this assessment.", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
            rx.button(
                rx.icon("plus", size=14),
                "Add Test",
                on_click=FacilitatorState.open_add_test_modal,
                size="2",
                background=COLORS["primary"],
                color="white",
                font_family=FONT_BODY,
                border_radius="8px",
                _hover={"background": COLORS["primary_hover"]},
                margin_top="0.5em",
                cursor="pointer",
            ),
            align_items="center",
            spacing="2",
            padding="4em 2em",
        ),
        width="100%",
        background=COLORS["surface"],
        border=f"1.5px dashed {COLORS['line']}",
        border_radius="16px",
    )

    cards_view = rx.vstack(
        # Page header with + Add Test button
        rx.hstack(
            rx.vstack(
                rx.text(
                    rx.cond(
                        FacilitatorState.selected_assessment_name != "",
                        "Assessment Name: " + FacilitatorState.selected_assessment_name,
                        "Assessment Name",
                    ),
                    font_family=FONT_DISPLAY,
                    size="3",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.text(
                    "Tests",
                    font_family=FONT_DISPLAY,
                    size="6",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.text(
                    "Create and manage tests for this assessment. Upload or replace question papers.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                spacing="0",
                align_items="start",
            ),
            rx.spacer(),
            rx.button(
                rx.icon("plus", size=14),
                "Add Test",
                on_click=FacilitatorState.open_add_test_modal,
                size="2",
                background=COLORS["primary"],
                color="white",
                font_family=FONT_BODY,
                border_radius="8px",
                _hover={"background": COLORS["primary_hover"]},
                cursor="pointer",
            ),
            width="100%",
            align_items="center",
            padding_bottom="1.2em",
        ),
        # Test cards list
        rx.vstack(
            rx.foreach(test_items, tests_tab_card),
            spacing="3",
            width="100%",
        ),
        spacing="0",
        width="100%",
        align_items="stretch",
    )

    return rx.cond(
        test_items.length() > 0,
        cards_view,
        rx.vstack(
            rx.hstack(
                rx.vstack(
                    rx.text(
                        rx.cond(
                            FacilitatorState.selected_assessment_name != "",
                            "Assessment Name: " + FacilitatorState.selected_assessment_name,
                            "Assessment Name",
                        ),
                        font_family=FONT_DISPLAY,
                        size="3",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.text(
                        "Tests",
                        font_family=FONT_DISPLAY,
                        size="6",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.text(
                        "Create and manage tests for this assessment. Upload or replace question papers.",
                        font_family=FONT_BODY,
                        size="2",
                        color=COLORS["slate"],
                    ),
                    spacing="0",
                    align_items="start",
                ),
                rx.spacer(),
                rx.button(
                    rx.icon("plus", size=14),
                    "Add Test",
                    on_click=FacilitatorState.open_add_test_modal,
                    size="2",
                    background=COLORS["primary"],
                    color="white",
                    font_family=FONT_BODY,
                    border_radius="8px",
                    _hover={"background": COLORS["primary_hover"]},
                    cursor="pointer",
                ),
                width="100%",
                align_items="center",
                padding_bottom="1.2em",
            ),
            empty_state,
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
    )


def question_paper_tab() -> rx.Component:
    """Backward compatibility alias for tests_tab."""
    return tests_tab()


# ──────────────────────────────────────────────────────────────────────────────
# Evaluation Tab Components (Visually matching reference design)
# ──────────────────────────────────────────────────────────────────────────────

def evaluation_test_header() -> rx.Component:
    return rx.hstack(
        # Left: Test info
        rx.vstack(
            rx.text("Test:", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
            rx.text(
                FacilitatorState.selected_test_name,
                font_family=FONT_DISPLAY,
                size="6",
                weight="bold",
                color=COLORS["ink"],
            ),
            spacing="0",
            align_items="start",
        ),
        width="100%",
        align_items="center",
        padding_bottom="1.5em",
    )


def candidate_submission_popup() -> rx.Component:
    """Popup modal titled 'Candidate Submission Status' matching reference screenshot exactly:
    blue document icon header, subtitle, table with #/Candidate Name/Submission Status/Submitted On, Close button."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # ── Modal Header ──────────────────────────────────────────
                rx.hstack(
                    rx.hstack(
                        rx.box(
                            rx.icon("file-text", size=22, color="#2563EB"),
                            background="#EFF6FF",
                            border="1px solid #DBEAFE",
                            padding="0.5em",
                            border_radius="10px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        rx.vstack(
                            rx.text(
                                "Candidate Submission Status",
                                font_family=FONT_DISPLAY,
                                font_size="1.15rem",
                                weight="bold",
                                color="#0F172A",
                            ),
                            rx.text(
                                "List of candidates and their test submission status.",
                                font_family=FONT_BODY,
                                font_size="0.8rem",
                                color="#64748B",
                            ),
                            spacing="0",
                            align_items="start",
                        ),
                        spacing="3",
                        align_items="center",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.box(
                            rx.icon("x", size=18, color="#94A3B8"),
                            cursor="pointer",
                            padding="0.3em",
                            border_radius="6px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                            _hover={"color": "#475569", "background": "#F1F5F9"},
                            on_click=FacilitatorState.close_candidate_submission_popup,
                        ),
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                ),

                # ── Candidate Table ───────────────────────────────────────
                rx.box(
                    # Table Header
                    rx.hstack(
                        rx.text("#", font_family=FONT_BODY, font_size="0.78rem", weight="bold", color="#64748B", width="40px"),
                        rx.text("Candidate Name", font_family=FONT_BODY, font_size="0.78rem", weight="bold", color="#64748B", flex="1"),
                        rx.text("Submission Status", font_family=FONT_BODY, font_size="0.78rem", weight="bold", color="#64748B", width="130px"),
                        rx.text("Evaluation Status", font_family=FONT_BODY, font_size="0.78rem", weight="bold", color="#64748B", width="130px"),
                        rx.text("Submitted On", font_family=FONT_BODY, font_size="0.78rem", weight="bold", color="#64748B", width="170px"),
                        width="100%",
                        background="#F8FAFC",
                        padding="0.7em 1.1em",
                        border_bottom="1px solid #E2E8F0",
                        align_items="center",
                    ),
                    # Table Body Rows
                    rx.box(
                        rx.cond(
                            FacilitatorState.eval_candidate_submission_list.length() > 0,
                            rx.vstack(
                                rx.foreach(
                                    FacilitatorState.eval_candidate_submission_list,
                                    lambda item: rx.hstack(
                                        rx.text(item["sno"], font_family=FONT_BODY, font_size="0.85rem", color="#64748B", width="40px"),
                                        rx.text(item["name"], font_family=FONT_BODY, font_size="0.875rem", font_weight="500", color="#0F172A", flex="1"),
                                        rx.box(
                                            rx.badge(
                                                item["status"],
                                                color_scheme=rx.cond(
                                                    item["status"] == "Submitted",
                                                    "green",
                                                    "orange",
                                                ),
                                                variant="soft",
                                                size="1",
                                                border_radius="4px",
                                                padding="0.2em 0.6em",
                                                font_weight="500",
                                            ),
                                            width="130px",
                                        ),
                                        rx.box(
                                            rx.badge(
                                                item["eval_status"],
                                                color_scheme=rx.cond(
                                                    item["eval_status"] == "Completed",
                                                    "green",
                                                    rx.cond(
                                                        item["eval_status"] == "In Progress",
                                                        "amber",
                                                        "gray",
                                                    ),
                                                ),
                                                variant="soft",
                                                size="1",
                                                border_radius="4px",
                                                padding="0.2em 0.6em",
                                                font_weight="500",
                                            ),
                                            width="130px",
                                        ),
                                        rx.text(
                                            item["submitted_on"],
                                            font_family=FONT_BODY,
                                            font_size="0.8rem",
                                            color="#64748B",
                                            width="170px",
                                        ),
                                        width="100%",
                                        padding="0.8em 1.1em",
                                        border_bottom="1px solid #F1F5F9",
                                        align_items="center",
                                        _hover={"background": "#FAFAFA"},
                                    ),
                                ),
                                spacing="0",
                                width="100%",
                            ),
                            # Empty state
                            rx.box(
                                rx.vstack(
                                    rx.icon("users", size=24, color="#94A3B8"),
                                    rx.text("No candidates assigned to this test.", font_family=FONT_BODY, size="2", color="#64748B"),
                                    spacing="2",
                                    align_items="center",
                                    padding="2.5em 1em",
                                ),
                                width="100%",
                            ),
                        ),
                        max_height="300px",
                        overflow_y="auto",
                        width="100%",
                    ),
                    width="100%",
                    border="1px solid #E2E8F0",
                    border_radius="10px",
                    overflow="hidden",
                ),

                # ── Modal Footer with Close Button ─────────────────────────
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Close",
                            font_family=FONT_BODY,
                            font_size="0.85rem",
                            font_weight="500",
                            background="white",
                            color="#374151",
                            border="1px solid #D1D5DB",
                            border_radius="6px",
                            padding="0.45em 1.5em",
                            cursor="pointer",
                            _hover={"background": "#F9FAFB"},
                            on_click=FacilitatorState.close_candidate_submission_popup,
                        ),
                    ),
                    width="100%",
                    padding_top="0.8em",
                    align_items="center",
                ),
                spacing="3",
                width="100%",
            ),
            max_width="640px",
            width="92vw",
            padding="1.6em",
            border_radius="14px",
            background="white",
            box_shadow="0 20px 45px -10px rgba(0, 0, 0, 0.2)",
        ),
        open=FacilitatorState.show_candidate_submission_popup,
        on_open_change=FacilitatorState.set_show_candidate_submission_popup,
    )


def evaluation_candidate_selection_card() -> rx.Component:
    """Top section matching reference screenshot 2 exactly:
    1. Select Test dropdown
    2. Select Candidate dropdown
    3. Total Candidates Assigned card (purple icon + count)
    4. Candidate Submission Status card (blue icon + 2/2 + green underline bar)
    5. Evaluation Status card (green circle-check + Completed pill badge)
    6. See Report -> purple button
    """
    return rx.box(
        rx.hstack(
            # 1. Select Test Dropdown
            rx.vstack(
                rx.text("Select Test", font_family=FONT_BODY, font_size="0.78rem", font_weight="700", color="#1E293B"),
                rx.select(
                    FacilitatorState.evaluation_test_options,
                    value=FacilitatorState.selected_evaluation_test,
                    on_change=FacilitatorState.set_evaluation_selected_test,
                    placeholder="Choose a test…",
                    size="2",
                    width="170px",
                    border_radius="8px",
                ),
                spacing="1",
                align_items="start",
                flex_shrink="0",
            ),

            # 2. Select Candidate Dropdown
            rx.vstack(
                rx.text("Select Candidate", font_family=FONT_BODY, font_size="0.78rem", font_weight="700", color="#1E293B"),
                rx.select(
                    FacilitatorState.evaluation_candidate_options,
                    value=FacilitatorState.selected_evaluation_candidate,
                    on_change=FacilitatorState.set_selected_evaluation_candidate,
                    placeholder="Choose a candidate…",
                    size="2",
                    width="170px",
                    border_radius="8px",
                ),
                spacing="1",
                align_items="start",
                flex_shrink="0",
            ),

            rx.spacer(),

            # 3. Total Candidates Assigned Card
            rx.box(
                rx.hstack(
                    rx.box(
                        rx.icon("users", size=20, color="#7C3AED"),
                        background="#EDE9FE",
                        padding="0.55em",
                        border_radius="10px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            "Total Candidates\nAssigned",
                            font_family=FONT_BODY,
                            font_size="0.7rem",
                            color="#64748B",
                            font_weight="500",
                            line_height="1.2",
                            white_space="pre-line",
                        ),
                        rx.text(
                            FacilitatorState.eval_total_assigned_count.to_string(),
                            font_family=FONT_DISPLAY,
                            font_size="1.35rem",
                            font_weight="bold",
                            color="#0F172A",
                            line_height="1",
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    spacing="3",
                    align_items="center",
                ),
                background="#F8F9FE",
                border="1px solid #EEF0FB",
                border_radius="12px",
                padding="0.65em 1.1em",
                flex_shrink="0",
            ),

            # 4. Candidate Submission Status Card (Clickable to open popup)
            rx.box(
                rx.hstack(
                    rx.box(
                        rx.icon("file-text", size=20, color="#2563EB"),
                        background="#DBEAFE",
                        padding="0.55em",
                        border_radius="10px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            "Candidate Submission\nStatus",
                            font_family=FONT_BODY,
                            font_size="0.7rem",
                            color="#64748B",
                            font_weight="500",
                            line_height="1.2",
                            white_space="pre-line",
                        ),
                        rx.vstack(
                            rx.text(
                                FacilitatorState.eval_submission_fraction,
                                font_family=FONT_DISPLAY,
                                font_size="1.25rem",
                                font_weight="bold",
                                color="#15803D",
                                line_height="1",
                            ),
                            rx.box(
                                width="100%",
                                height="3px",
                                background="#15803D",
                                border_radius="2px",
                                margin_top="3px",
                            ),
                            spacing="0",
                            width="100%",
                            align_items="start",
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    spacing="3",
                    align_items="center",
                ),
                background="#F0F7FF",
                border="1px solid #DBEAFE",
                border_radius="12px",
                padding="0.65em 1.1em",
                cursor="pointer",
                on_click=FacilitatorState.open_candidate_submission_popup,
                _hover={"background": "#E6F0FD", "border_color": "#BFDBFE"},
                title="Click to view candidate submission status",
                flex_shrink="0",
            ),

            # 5. Evaluation Status Card
            rx.box(
                rx.hstack(
                    rx.box(
                        rx.icon("circle-check", size=24, color=FacilitatorState.eval_status_color),
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            "Evaluation Status",
                            font_family=FONT_BODY,
                            font_size="0.7rem",
                            color="#64748B",
                            font_weight="500",
                        ),
                        rx.box(
                            rx.text(
                                FacilitatorState.eval_status_label,
                                font_family=FONT_BODY,
                                font_size="0.75rem",
                                font_weight="bold",
                                color="white",
                            ),
                            background=FacilitatorState.eval_status_color,
                            padding="0.25em 0.85em",
                            border_radius="9999px",
                            display="inline-flex",
                            align_items="center",
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    spacing="3",
                    align_items="center",
                ),
                background="#F0FDF4",
                border="1px solid #DCFCE7",
                border_radius="12px",
                padding="0.65em 1.1em",
                flex_shrink="0",
            ),

            # 6. See Report Button
            rx.button(
                rx.hstack(
                    rx.text("See Report", font_family=FONT_BODY, font_size="0.875rem", font_weight="600"),
                    rx.icon("arrow-right", size=16),
                    spacing="2",
                    align_items="center",
                ),
                background="#7C3AED",
                color="white",
                border_radius="10px",
                padding="0.75em 1.25em",
                cursor="pointer",
                _hover={"background": "#6D28D9"},
                on_click=FacilitatorState.set_workspace_tab("results"),
                flex_shrink="0",
            ),

            spacing="4",
            width="100%",
            align_items="center",
            flex_wrap="wrap",
        ),
        background="white",
        border="1px solid #E2E8F0",
        border_radius="14px",
        padding="1em 1.3em",
        width="100%",
        margin_bottom="1.2em",
        box_shadow="0 1px 3px rgba(0, 0, 0, 0.04)",
    )



def evaluation_files_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                "Evaluation Files",
                font_family=FONT_BODY,
                size="3",
                weight="bold",
                color=COLORS["ink"],
                padding_bottom="0.4em",
            ),

            # Row 1: Question Paper
            rx.hstack(
                rx.box(
                    rx.icon("file-spreadsheet", size=18, color="#027A48"),
                    background="#ECFDF3",
                    padding="0.5em",
                    border_radius="8px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.vstack(
                    rx.text("Question Paper", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                    rx.text(FacilitatorState.eval_qp_filename, font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                    spacing="0",
                    align_items="start",
                ),
                rx.spacer(),
                rx.cond(
                    FacilitatorState.has_eval_qp,
                    rx.badge("Available", color_scheme="green", variant="soft", size="1"),
                    rx.badge("Not Uploaded", color_scheme="gray", variant="soft", size="1"),
                ),
                rx.button(
                    rx.icon("eye", size=13),
                    "View File",
                    on_click=FacilitatorState.open_qp_preview(FacilitatorState.selected_test_name, FacilitatorState.selected_assessment_name),
                    size="1",
                    variant="soft",
                    color_scheme="indigo",
                    font_family=FONT_BODY,
                    disabled=~FacilitatorState.has_eval_qp,
                ),
                spacing="3",
                align_items="center",
                width="100%",
                padding_y="0.6em",
            ),

            rx.divider(color_scheme="gray", size="4"),

            # Row 2: Candidate Response / All Candidate Responses
            rx.hstack(
                rx.box(
                    rx.icon("file-text", size=18, color=COLORS["primary"]),
                    background=COLORS["primary_soft"],
                    padding="0.5em",
                    border_radius="8px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.vstack(
                    rx.text(
                        rx.cond(
                            FacilitatorState.is_all_candidates_evaluation,
                            "All Candidate Responses",
                            "Candidate Response",
                        ),
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.cond(
                        ~FacilitatorState.is_all_candidates_evaluation,
                        rx.text(
                            FacilitatorState.current_candidate_excel_file,
                            font_family=FONT_BODY,
                            size="1",
                            color=COLORS["slate"],
                        ),
                    ),
                    spacing="0",
                    align_items="start",
                ),
                rx.spacer(),
                rx.cond(
                    FacilitatorState.is_all_candidates_evaluation,
                    rx.box(
                        rx.icon(
                            "users",
                            size=14,
                            color=COLORS["slate"],
                            position="absolute",
                            left="10px",
                            top="50%",
                            transform="translateY(-50%)",
                            pointer_events="none",
                            z_index="2",
                        ),
                        rx.select(
                            FacilitatorState.submitted_candidate_options,
                            value=FacilitatorState.eval_files_selected_candidate,
                            on_change=FacilitatorState.set_eval_files_selected_candidate,
                            placeholder="Select Candidate",
                            color_scheme="purple",
                            size="1",
                            radius="medium",
                            font_family=FONT_BODY,
                            width="230px",
                        ),
                        position="relative",
                        style={
                            "& .rt-SelectTrigger": {
                                "paddingLeft": "32px !important",
                                "borderRadius": "8px !important",
                                "border": "1px solid #E2E8F0",
                                "backgroundColor": "#FFFFFF",
                                "cursor": "pointer",
                                "height": "32px",
                            },
                            "& .rt-SelectTrigger:focus, & .rt-SelectTrigger[data-state='open']": {
                                "borderColor": "#7C3AED !important",
                                "boxShadow": "0 0 0 1px #7C3AED !important",
                            },
                        },
                    ),
                    rx.cond(
                        FacilitatorState.has_submitted_response,
                        rx.badge("Submitted", color_scheme="green", variant="soft", size="1"),
                        rx.badge("Not Submitted", color_scheme="gray", variant="soft", size="1"),
                    ),
                ),
                rx.button(
                    rx.icon("eye", size=13),
                    rx.cond(FacilitatorState.is_all_candidates_evaluation, "View Responses", "View Response"),
                    on_click=FacilitatorState.open_candidate_response_modal,
                    size="1",
                    variant="soft",
                    color_scheme="indigo",
                    font_family=FONT_BODY,
                    disabled=FacilitatorState.view_responses_disabled,
                ),
                rx.button(
                    rx.icon("download", size=13),
                    "Download Excel",
                    on_click=FacilitatorState.download_candidate_response,
                    size="1",
                    variant="outline",
                    color_scheme="gray",
                    font_family=FONT_BODY,
                    disabled=~FacilitatorState.has_submitted_response,
                ),
                spacing="2",
                align_items="center",
                width="100%",
                padding_y="0.6em",
            ),

            spacing="1",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.5em",
        width="100%",
    )


def evaluation_left_column() -> rx.Component:
    return rx.vstack(
        evaluation_candidate_selection_card(),
        evaluation_files_card(),
        spacing="0",
        flex="1",
        width="50%",
        align_items="stretch",
    )


def evaluation_methods_card() -> rx.Component:
    return rx.vstack(
        rx.vstack(
            rx.text(
                "Evaluation Method",
                font_family=FONT_BODY,
                size="3",
                weight="bold",
                color=COLORS["ink"],
            ),
            rx.text(
                rx.cond(
                    FacilitatorState.is_all_candidates_evaluation,
                    "Choose the evaluation method for all assigned candidates.",
                    "Choose the evaluation method you want to use for this candidate.",
                ),
                font_family=FONT_BODY,
                size="2",
                color=COLORS["slate"],
            ),
            spacing="0",
            align_items="start",
            padding_bottom="0.8em",
        ),
        rx.hstack(
            # Card 1: Manual Evaluation
            rx.box(
                rx.vstack(
                    rx.box(
                        rx.icon("pencil", size=22, color=COLORS["primary"]),
                        background=COLORS["primary_soft"],
                        padding="0.85em",
                        border_radius="50%",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.text("Manual Evaluation", font_family=FONT_BODY, size="3", weight="bold", color=COLORS["ink"]),
                    rx.text(
                        rx.cond(
                            FacilitatorState.is_all_candidates_evaluation,
                            "Manual evaluation requires selecting an individual candidate.",
                            "Evaluate candidate response yourself, question by question.",
                        ),
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                        text_align="center",
                        min_height="36px",
                    ),
                    rx.hstack(
                        locked_control(rx.button(
                            rx.icon("pencil", size=14),
                            "Manual Evaluation",
                            on_click=lambda: FacilitatorState.open_candidate_test_status("manual"),
                            disabled=~FacilitatorState.can_evaluate_selected_test,
                            title=FacilitatorState.evaluation_permission_tooltip,
                            size="2",
                            background=COLORS["primary"],
                            color="white",
                            font_family=FONT_BODY,
                            border_radius="8px",
                            flex="1",
                            _hover={"background": COLORS["primary_hover"]},
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        rx.button(
                            rx.icon("eye", size=14),
                            "Review Evaluation",
                            on_click=lambda: FacilitatorState.open_review_evaluation("manual"),
                            size="2",
                            variant="outline",
                            border=f"1px solid {COLORS['primary']}",
                            color=COLORS["primary"],
                            font_family=FONT_BODY,
                            border_radius="8px",
                            flex="1",
                            _hover={"background": COLORS["primary_soft"]},
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                ),
                background=COLORS["surface"],
                border=f"1px solid {COLORS['line']}",
                border_radius="12px",
                padding="1.6em 1.2em",
                flex="1",
            ),
            # Card 2: AI Evaluation
            rx.box(
                rx.vstack(
                    rx.box(
                        rx.icon("sparkles", size=22, color="#027A48"),
                        background="#ECFDF3",
                        padding="0.85em",
                        border_radius="50%",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.text("AI Evaluation", font_family=FONT_BODY, size="3", weight="bold", color=COLORS["ink"]),
                    rx.text(
                        rx.cond(
                            FacilitatorState.is_all_candidates_evaluation,
                            "Evaluate all assigned candidates using AI engine with answer key and scoring criteria.",
                            "Evaluate using AI engine with answer key and scoring criteria.",
                        ),
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                        text_align="center",
                        min_height="36px",
                    ),
                    rx.hstack(
                        locked_control(rx.button(
                            rx.icon("play", size=14),
                            "Start AI Evaluation",
                            on_click=lambda: FacilitatorState.open_candidate_test_status("ai"),
                            disabled=~FacilitatorState.can_evaluate_selected_test,
                            title=FacilitatorState.evaluation_permission_tooltip,
                            size="2",
                            background="#027A48",
                            color="white",
                            font_family=FONT_BODY,
                            border_radius="8px",
                            flex="1",
                            _hover={"background": "#05603A"},
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        rx.button(
                            rx.icon("eye", size=14),
                            "Review Evaluation",
                            on_click=lambda: FacilitatorState.open_review_evaluation("ai"),
                            size="2",
                            variant="outline",
                            border="1px solid #027A48",
                            color="#027A48",
                            font_family=FONT_BODY,
                            border_radius="8px",
                            flex="1",
                            _hover={"background": "#ECFDF3"},
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                ),
                background=COLORS["surface"],
                border=f"1px solid {COLORS['line']}",
                border_radius="12px",
                padding="1.6em 1.2em",
                flex="1",
            ),
            spacing="3",
            width="100%",
        ),
        spacing="0",
        width="100%",
        align_items="stretch",
    )


def evaluation_ai_results_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Header Row
            rx.hstack(
                rx.hstack(
                    rx.box(
                        rx.icon("bar-chart-2", size=18, color="#7C3AED"),
                        background="#F4F3FF",
                        border_radius="6px",
                        padding="0.35em",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.text(
                        "AI Evaluation Results",
                        font_family=FONT_BODY,
                        size="3",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="center",
                ),
                rx.spacer(),
                rx.button(
                    rx.icon("download", size=13),
                    "Download Report",
                    on_click=FacilitatorState.download_ai_eval_report,
                    size="1",
                    variant="outline",
                    color_scheme="indigo",
                    font_family=FONT_BODY,
                ),
                width="100%",
                align_items="center",
                padding_bottom="0.8em",
            ),

            rx.cond(
                FacilitatorState.is_all_candidates_evaluation,
                # ── ALL CANDIDATES (BATCH) EVALUATION VIEW ───────────────────────────
                rx.vstack(
                    # Status Alert Banner
                    rx.cond(
                        FacilitatorState.eval_batch_has_results,
                        rx.box(
                            rx.hstack(
                                rx.icon("circle-check", size=18, color="#027A48"),
                                rx.vstack(
                                    rx.text(
                                        "AI evaluation completed successfully",
                                        font_family=FONT_BODY,
                                        size="2",
                                        color="#027A48",
                                        weight="bold",
                                    ),
                                    rx.text(
                                        "All assigned candidates have been evaluated.",
                                        font_family=FONT_BODY,
                                        size="1",
                                        color="#027A48",
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background="#ECFDF3",
                            border="1px solid #A6F4C5",
                            border_radius="8px",
                            padding="0.7em 1em",
                            width="100%",
                            margin_bottom="0.8em",
                        ),
                    ),

                    # 3 Score Metric Cards for Batch Evaluation
                    rx.hstack(
                        # Card 1: Candidates Evaluated
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.icon("user", size=18, color="#7C3AED"),
                                    background="#F4F3FF",
                                    border_radius="8px",
                                    padding="0.65em",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.vstack(
                                    rx.text("Candidates Evaluated", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    rx.text(
                                        FacilitatorState.eval_batch_candidates_evaluated_count_str,
                                        font_family=FONT_DISPLAY,
                                        size="5",
                                        weight="bold",
                                        color=COLORS["ink"],
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background=COLORS["canvas"],
                            border=f"1px solid {COLORS['line']}",
                            border_radius="10px",
                            padding="0.85em 1em",
                            flex="1",
                        ),
                        # Card 2: Questions Evaluated
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.icon("shield-check", size=18, color="#2563EB"),
                                    background="#EFF8FF",
                                    border_radius="8px",
                                    padding="0.65em",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.vstack(
                                    rx.text("Questions Evaluated", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    rx.text(
                                        FacilitatorState.eval_batch_questions_evaluated_count_str,
                                        font_family=FONT_DISPLAY,
                                        size="5",
                                        weight="bold",
                                        color=COLORS["ink"],
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background=COLORS["canvas"],
                            border=f"1px solid {COLORS['line']}",
                            border_radius="10px",
                            padding="0.85em 1em",
                            flex="1",
                        ),
                        # Card 3: Status
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.icon("circle-check", size=18, color="#027A48"),
                                    background="#ECFDF3",
                                    border_radius="8px",
                                    padding="0.65em",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.vstack(
                                    rx.text("Status", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    rx.text(
                                        FacilitatorState.eval_batch_status_str,
                                        font_family=FONT_DISPLAY,
                                        size="4",
                                        weight="bold",
                                        color="#027A48",
                                    ),
                                    rx.cond(
                                        FacilitatorState.eval_batch_has_results,
                                        rx.text(
                                            FacilitatorState.eval_batch_date_str,
                                            font_family=FONT_BODY,
                                            size="1",
                                            color=COLORS["placeholder"],
                                        ),
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background=COLORS["canvas"],
                            border=f"1px solid {COLORS['line']}",
                            border_radius="10px",
                            padding="0.85em 1em",
                            flex="1",
                        ),
                        spacing="3",
                        width="100%",
                        margin_bottom="1em",
                    ),

                    rx.cond(
                        FacilitatorState.eval_batch_has_results,
                        rx.vstack(
                            # Candidate-wise Results Table
                            rx.text(
                                "Candidate-wise Results",
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color=COLORS["ink"],
                                padding_top="0.4em",
                                padding_bottom="0.5em",
                            ),
                            rx.box(
                                rx.table.root(
                                    rx.table.header(
                                        rx.table.row(
                                            rx.table.column_header_cell(rx.text("#", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="60px"),
                                            rx.table.column_header_cell(rx.text("Candidate Name", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="220px"),
                                            rx.table.column_header_cell(rx.text("Candidate ID", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="160px"),
                                            rx.table.column_header_cell(rx.text("Status", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="150px"),
                                            rx.table.column_header_cell(rx.text("Marks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="130px"),
                                            rx.table.column_header_cell(rx.text("Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="120px"),
                                        ),
                                    ),
                                    rx.table.body(
                                        rx.foreach(
                                            FacilitatorState.eval_batch_candidate_rows,
                                            lambda row: rx.table.row(
                                                rx.table.cell(rx.text(row["index"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                                                rx.table.cell(rx.text(row["name"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"])),
                                                rx.table.cell(rx.text(row["emp_id"], font_family=FONT_BODY, size="1", color="#2563EB", weight="medium")),
                                                rx.table.cell(
                                                    rx.hstack(
                                                        rx.icon("circle-check", size=14, color="#027A48"),
                                                        rx.text(row["status"], font_family=FONT_BODY, size="1", color="#027A48", weight="medium"),
                                                        spacing="1",
                                                        align_items="center",
                                                    )
                                                ),
                                                rx.table.cell(rx.text(row["marks"], font_family=FONT_BODY, size="1", color=COLORS["ink"], weight="medium")),
                                                rx.table.cell(rx.text(row["score"], font_family=FONT_BODY, size="1", color=COLORS["ink"], weight="bold")),
                                            ),
                                        ),
                                    ),
                                    width="100%",
                                ),
                                border=f"1px solid {COLORS['line']}",
                                border_radius="8px",
                                overflow="hidden",
                                width="100%",
                                margin_bottom="1.5em",
                            ),

                            # Question-wise AI Evaluation Section
                            rx.hstack(
                                rx.hstack(
                                    rx.box(
                                        rx.icon("file-text", size=18, color="#7C3AED"),
                                        background="#F4F3FF",
                                        border_radius="6px",
                                        padding="0.35em",
                                        display="flex",
                                        align_items="center",
                                        justify_content="center",
                                    ),
                                    rx.vstack(
                                        rx.text(
                                            "Question-wise AI Evaluation",
                                            font_family=FONT_BODY,
                                            size="2",
                                            weight="bold",
                                            color=COLORS["ink"],
                                        ),
                                        rx.text(
                                            "Select a question to view all candidates' marks, scores and AI justification.",
                                            font_family=FONT_BODY,
                                            size="1",
                                            color=COLORS["slate"],
                                        ),
                                        spacing="0",
                                        align_items="start",
                                    ),
                                    spacing="2",
                                    align_items="center",
                                ),
                                rx.spacer(),
                                rx.hstack(
                                    rx.text("Select Question", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                                    rx.select(
                                        FacilitatorState.eval_batch_question_options,
                                        value=FacilitatorState.eval_batch_selected_question_label,
                                        on_change=FacilitatorState.set_eval_batch_question_by_name,
                                        size="1",
                                    ),
                                    rx.button(
                                        rx.icon("chevron-left", size=13),
                                        "Previous",
                                        on_click=FacilitatorState.eval_batch_prev_question,
                                        size="1",
                                        variant="outline",
                                        color_scheme="gray",
                                        font_family=FONT_BODY,
                                    ),
                                    rx.button(
                                        "Next",
                                        rx.icon("chevron-right", size=13),
                                        on_click=FacilitatorState.eval_batch_next_question,
                                        size="1",
                                        variant="outline",
                                        color_scheme="indigo",
                                        font_family=FONT_BODY,
                                    ),
                                    spacing="2",
                                    align_items="center",
                                ),
                                width="100%",
                                align_items="center",
                                padding_bottom="0.8em",
                            ),

                            # Question Title Banner
                            rx.box(
                                rx.text(
                                    FacilitatorState.eval_batch_selected_question_title,
                                    font_family=FONT_BODY,
                                    size="2",
                                    weight="bold",
                                    color="#4F46E5",
                                ),
                                background="#F5F3FF",
                                border="1px solid #EDE9FE",
                                border_radius="6px",
                                padding="0.7em 1em",
                                width="100%",
                                margin_bottom="0.8em",
                            ),

                            # Table under question
                            rx.box(
                                rx.table.root(
                                    rx.table.header(
                                        rx.table.row(
                                            rx.table.column_header_cell(rx.text("#", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="50px"),
                                            rx.table.column_header_cell(rx.text("Candidate Name", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="180px"),
                                            rx.table.column_header_cell(rx.text("Candidate ID", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="140px"),
                                            rx.table.column_header_cell(rx.text("Marks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="100px"),
                                            rx.table.column_header_cell(rx.text("Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="90px"),
                                            rx.table.column_header_cell(rx.text("AI Justification", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                                        ),
                                    ),
                                    rx.table.body(
                                        rx.foreach(
                                            FacilitatorState.eval_batch_question_candidate_rows,
                                            lambda row: rx.table.row(
                                                rx.table.cell(rx.text(row["index"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), vertical_align="top"),
                                                rx.table.cell(rx.text(row["name"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"]), vertical_align="top"),
                                                rx.table.cell(rx.text(row["emp_id"], font_family=FONT_BODY, size="1", color=COLORS["slate"]), vertical_align="top"),
                                                rx.table.cell(rx.text(row["marks"], font_family=FONT_BODY, size="1", color=COLORS["ink"], weight="bold"), vertical_align="top"),
                                                rx.table.cell(rx.text(row["score"], font_family=FONT_BODY, size="1", color="#2563EB", weight="bold"), vertical_align="top"),
                                                rx.table.cell(
                                                    rx.text(
                                                        row["justification"],
                                                        font_family=FONT_BODY,
                                                        size="1",
                                                        color=COLORS["slate"],
                                                        line_height="1.5",
                                                    ),
                                                    vertical_align="top",
                                                ),
                                            ),
                                        ),
                                    ),
                                    width="100%",
                                ),
                                border=f"1px solid {COLORS['line']}",
                                border_radius="8px",
                                overflow="hidden",
                                width="100%",
                            ),
                            spacing="0",
                            width="100%",
                            align_items="stretch",
                        ),
                        # Empty state for batch when no results yet
                        rx.box(
                            rx.vstack(
                                rx.box(
                                    rx.icon("sparkles", size=22, color="#027A48"),
                                    background="#ECFDF3",
                                    padding="0.65em",
                                    border_radius="50%",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.text(
                                    "All Candidates Selected",
                                    font_family=FONT_BODY,
                                    size="3",
                                    weight="bold",
                                    color=COLORS["ink"],
                                ),
                                rx.text(
                                    "Ready to trigger AI evaluation engine for all assigned candidates.",
                                    font_family=FONT_BODY,
                                    size="2",
                                    color=COLORS["slate"],
                                    text_align="center",
                                ),
                                rx.text(
                                    "Click 'Start AI Evaluation (All Candidates)' above to run real AI evaluation.",
                                    font_family=FONT_BODY,
                                    size="1",
                                    color=COLORS["slate"],
                                    text_align="center",
                                ),
                                spacing="2",
                                align_items="center",
                                justify_content="center",
                                padding="2.5em 1.5em",
                                width="100%",
                            ),
                            border=f"1px dashed {COLORS['line']}",
                            border_radius="8px",
                            width="100%",
                            background="#F8FAFC",
                        ),
                    ),
                    spacing="0",
                    width="100%",
                    align_items="stretch",
                ),

                # ── SINGLE CANDIDATE EVALUATION VIEW ───────────────────────────────
                rx.vstack(
                    # Status Alert Banner
                    rx.cond(
                        FacilitatorState.has_ai_evaluated_current_candidate,
                        rx.box(
                            rx.hstack(
                                rx.icon("circle-check", size=16, color="#027A48"),
                                rx.text(
                                    "AI evaluation completed successfully",
                                    font_family=FONT_BODY,
                                    size="1",
                                    color="#027A48",
                                    weight="medium",
                                ),
                                spacing="2",
                                align_items="center",
                            ),
                            background="#ECFDF3",
                            border="1px solid #A6F4C5",
                            border_radius="8px",
                            padding="0.6em 0.9em",
                            width="100%",
                            margin_bottom="0.8em",
                        ),
                    ),

                    # 3 Score Metric Cards
                    rx.hstack(
                        # Card 1: Marks Obtained
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.icon("file-text", size=18, color="#7C3AED"),
                                    background="#F4F3FF",
                                    border_radius="8px",
                                    padding="0.65em",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.vstack(
                                    rx.text("Marks Obtained", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    rx.text(
                                        FacilitatorState.current_candidate_ai_score_display,
                                        font_family=FONT_DISPLAY,
                                        size="4",
                                        weight="bold",
                                        color=COLORS["ink"],
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background=COLORS["canvas"],
                            border=f"1px solid {COLORS['line']}",
                            border_radius="10px",
                            padding="0.85em 1em",
                            flex="1",
                        ),
                        # Card 2: Normalized Score
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.icon("shield-check", size=18, color="#2563EB"),
                                    background="#EFF8FF",
                                    border_radius="8px",
                                    padding="0.65em",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.vstack(
                                    rx.text("Normalized Score", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    rx.text(
                                        FacilitatorState.current_candidate_ai_percentage_display,
                                        font_family=FONT_DISPLAY,
                                        size="4",
                                        weight="bold",
                                        color=COLORS["ink"],
                                    ),
                                    rx.cond(
                                        FacilitatorState.has_ai_evaluated_current_candidate,
                                        rx.text("(Out of 100)", font_family=FONT_BODY, size="1", color=COLORS["placeholder"]),
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background=COLORS["canvas"],
                            border=f"1px solid {COLORS['line']}",
                            border_radius="10px",
                            padding="0.85em 1em",
                            flex="1",
                        ),
                        # Card 3: Status
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.icon(
                                        rx.cond(
                                            FacilitatorState.has_ai_evaluated_current_candidate,
                                            "circle-check",
                                            "clock",
                                        ),
                                        size=18,
                                        color=rx.cond(
                                            FacilitatorState.has_ai_evaluated_current_candidate,
                                            "#027A48",
                                            COLORS["slate"],
                                        ),
                                    ),
                                    background=rx.cond(
                                        FacilitatorState.has_ai_evaluated_current_candidate,
                                        "#ECFDF3",
                                        "#F2F4F7",
                                    ),
                                    border_radius="8px",
                                    padding="0.65em",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                ),
                                rx.vstack(
                                    rx.text("Status", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    rx.text(
                                        rx.cond(
                                            FacilitatorState.has_ai_evaluated_current_candidate,
                                            rx.cond(
                                                FacilitatorState.current_candidate_ai_score_display == "Incomplete",
                                                "Incomplete",
                                                "Completed",
                                            ),
                                            rx.cond(
                                                FacilitatorState.selected_evaluation_candidate == "",
                                                "Not Completed",
                                                "Pending",
                                            ),
                                        ),
                                        font_family=FONT_DISPLAY,
                                        size="4",
                                        weight="bold",
                                        color=rx.cond(
                                            FacilitatorState.has_ai_evaluated_current_candidate,
                                            "#027A48",
                                            COLORS["slate"],
                                        ),
                                    ),
                                    rx.cond(
                                        FacilitatorState.has_ai_evaluated_current_candidate,
                                        rx.text(
                                            FacilitatorState.current_candidate_ai_eval_date,
                                            font_family=FONT_BODY,
                                            size="1",
                                            color=COLORS["placeholder"],
                                        ),
                                    ),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            background=COLORS["canvas"],
                            border=f"1px solid {COLORS['line']}",
                            border_radius="10px",
                            padding="0.85em 1em",
                            flex="1",
                        ),
                        spacing="3",
                        width="100%",
                        margin_bottom="1em",
                    ),

                    # Question-wise Results Heading
                    rx.text(
                        "Question-wise Results",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                        padding_top="0.4em",
                        padding_bottom="0.5em",
                    ),

                    # Question-wise Breakdown Table
                    rx.cond(
                        FacilitatorState.has_ai_evaluated_current_candidate,
                        rx.box(
                            rx.table.root(
                                rx.table.header(
                                    rx.table.row(
                                        rx.table.column_header_cell(
                                            rx.text("Q No.", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                            width="80px",
                                        ),
                                        rx.table.column_header_cell(
                                            rx.text("Marks Obtained", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                            width="120px",
                                        ),
                                        rx.table.column_header_cell(
                                            rx.text("Max Marks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                            width="90px",
                                        ),
                                        rx.table.column_header_cell(
                                            rx.text("Score (Out of 100)", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                            width="140px",
                                        ),
                                        rx.table.column_header_cell(
                                            rx.text("Remarks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                        ),
                                    ),
                                ),
                                rx.table.body(
                                    rx.foreach(
                                        FacilitatorState.current_candidate_ai_eval_questions,
                                        lambda q: rx.table.row(
                                            rx.table.cell(
                                                rx.text(q["q_no"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"]),
                                                vertical_align="top",
                                            ),
                                            rx.table.cell(
                                                rx.text(q["ai_score"], font_family=FONT_BODY, size="1", color=COLORS["ink"]),
                                                vertical_align="top",
                                            ),
                                            rx.table.cell(
                                                rx.text(q["max_marks"], font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                                                vertical_align="top",
                                            ),
                                            rx.table.cell(
                                                rx.text(q["score_pct"], font_family=FONT_BODY, size="1", weight="medium", color="#2563EB"),
                                                vertical_align="top",
                                            ),
                                            rx.table.cell(
                                                rx.text(q["justification"], font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                                                vertical_align="top",
                                            ),
                                        ),
                                    ),
                                    # Total Summary Row
                                    rx.table.row(
                                        rx.table.cell(rx.text("Total", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"])),
                                        rx.table.cell(rx.text(FacilitatorState.current_candidate_ai_total_score_only, font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"])),
                                        rx.table.cell(rx.text(FacilitatorState.current_candidate_ai_max_val, font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"])),
                                        rx.table.cell(rx.text(FacilitatorState.current_candidate_ai_percentage_display, font_family=FONT_BODY, size="1", weight="bold", color="#2563EB")),
                                        rx.table.cell(rx.text("", font_family=FONT_BODY, size="1")),
                                        background="#F9FAFB",
                                    ),
                                ),
                                width="100%",
                            ),
                            border=f"1px solid {COLORS['line']}",
                            border_radius="8px",
                            overflow="hidden",
                            width="100%",
                        ),
                        rx.box(
                            rx.vstack(
                                rx.icon("sparkles", size=24, color=COLORS["slate"]),
                                rx.text("No AI evaluation results yet", font_family=FONT_BODY, size="2", weight="medium", color=COLORS["ink"]),
                                rx.text(
                                    rx.cond(
                                        FacilitatorState.selected_evaluation_candidate == "",
                                        "Select a candidate to view evaluation results.",
                                        rx.cond(
                                            FacilitatorState.has_submitted_response,
                                            "Click 'Start AI Evaluation' above to run real AI evaluation for this candidate.",
                                            "Candidate has not submitted a response for evaluation.",
                                        ),
                                    ),
                                    font_family=FONT_BODY,
                                    size="1",
                                    color=COLORS["slate"],
                                    text_align="center",
                                ),
                                spacing="1",
                                align_items="center",
                                justify_content="center",
                                padding="2.5em 1em",
                                width="100%",
                            ),
                            border=f"1px dashed {COLORS['line']}",
                            border_radius="8px",
                            width="100%",
                            background=COLORS["canvas"],
                        ),
                    ),
                    spacing="0",
                    width="100%",
                    align_items="stretch",
                ),
            ),

            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.5em",
        width="100%",
        margin_top="1.2em",
    )


def evaluation_right_column() -> rx.Component:
    return rx.vstack(
        evaluation_methods_card(),
        evaluation_ai_results_card(),
        spacing="0",
        flex="1",
        width="50%",
        align_items="stretch",
    )


# ──────────────────────────────────────────────────────────────────────────────
# Evaluation Tab Modals (Candidate Response, Manual Eval, Answer Key, AI Eval)
# ──────────────────────────────────────────────────────────────────────────────

def candidate_response_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.text(
                        "Candidate Response - " + FacilitatorState.active_response_candidate_label,
                        font_family=FONT_BODY,
                        size="4",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=16),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                        ),
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                    border_bottom=f"1px solid {COLORS['line']}",
                ),

                # Content: Table if submitted, else Empty State
                rx.cond(
                    FacilitatorState.active_response_has_submitted,
                    rx.box(
                        rx.table.root(
                            rx.table.header(
                                rx.table.row(
                                    rx.table.column_header_cell(
                                        rx.text("Question No.", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["slate"]),
                                        width="110px",
                                        min_width="110px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Question", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["slate"]),
                                        width="280px",
                                        min_width="240px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Candidate Response", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["slate"]),
                                    ),
                                ),
                            ),
                            rx.table.body(
                                rx.foreach(
                                    FacilitatorState.active_candidate_responses_list,
                                    lambda item: rx.table.row(
                                        rx.table.cell(
                                            rx.text(item["q_no"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                                            vertical_align="top",
                                        ),
                                        rx.table.cell(
                                            rx.text(item["question"], font_family=FONT_BODY, size="2", color=COLORS["ink"]),
                                            vertical_align="top",
                                        ),
                                        rx.table.cell(
                                            rx.text(item["response"], font_family=FONT_BODY, size="2", color=COLORS["slate"], line_height="1.5"),
                                            vertical_align="top",
                                        ),
                                    ),
                                ),
                            ),
                            width="100%",
                        ),
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        overflow="auto",
                        max_height="420px",
                        width="100%",
                        margin_y="1em",
                    ),
                    rx.box(
                        rx.vstack(
                            rx.icon("file-x", size=36, color=COLORS["slate"]),
                            rx.text(
                                "No Response Available",
                                font_family=FONT_BODY,
                                size="3",
                                weight="bold",
                                color=COLORS["ink"],
                            ),
                            rx.text(
                                "This candidate has not submitted any response for this test.",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["slate"],
                            ),
                            spacing="2",
                            align_items="center",
                            justify_content="center",
                            padding="3.5em 1.5em",
                            width="100%",
                        ),
                        border=f"1px dashed {COLORS['line']}",
                        border_radius="10px",
                        margin_y="1em",
                        width="100%",
                        background=COLORS["canvas"],
                    ),
                ),

                # Footer Action Buttons
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Close",
                            variant="outline",
                            color_scheme="gray",
                            font_family=FONT_BODY,
                            size="2",
                        ),
                    ),
                    rx.cond(
                        FacilitatorState.active_response_has_submitted,
                        rx.button(
                            rx.icon("download", size=14),
                            "Download Excel",
                            on_click=FacilitatorState.download_candidate_response,
                            variant="outline",
                            color_scheme="indigo",
                            font_family=FONT_BODY,
                            size="2",
                        ),
                        rx.fragment(),
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                ),

                spacing="0",
                width="100%",
            ),
            style={"maxWidth": "860px", "width": "90vw"},
            padding="1.8em",
            border_radius="14px",
        ),
        open=FacilitatorState.show_candidate_response_modal,
        on_open_change=FacilitatorState.set_show_candidate_response_modal,
    )


def manual_evaluation_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.box(
                        rx.icon("pencil", size=20, color=COLORS["primary"]),
                        background=COLORS["primary_soft"],
                        padding="0.5em",
                        border_radius="8px",
                    ),
                    rx.vstack(
                        rx.dialog.title("Manual Evaluation — " + FacilitatorState.selected_evaluation_candidate),
                        rx.text(
                            "Question " + (FacilitatorState.manual_eval_q_index + 1).to_string() + " of " + FacilitatorState.current_candidate_responses.length().to_string(),
                            font_family=FONT_BODY,
                            size="1",
                            color=COLORS["slate"],
                            weight="bold",
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=16),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                        ),
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                    border_bottom=f"1px solid {COLORS['line']}",
                ),

                # Question & Response Section
                rx.box(
                    rx.vstack(
                        rx.text("Question:", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                        rx.text(
                            FacilitatorState.current_manual_question_text,
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text("Candidate Response:", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"], padding_top="0.6em"),
                        rx.box(
                            rx.text(
                                FacilitatorState.current_manual_response_text,
                                font_family=FONT_BODY,
                                size="2",
                                color="#374151",
                                line_height="1.5",
                            ),
                            background="#F9FAFB",
                            border=f"1px solid {COLORS['line']}",
                            border_radius="8px",
                            padding="0.8em 1em",
                            width="100%",
                        ),
                        spacing="1",
                        align_items="start",
                        width="100%",
                    ),
                    padding_y="0.8em",
                    width="100%",
                ),

                # Marks Input
                rx.hstack(
                    rx.vstack(
                        rx.text("Award Marks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"]),
                        locked_control(rx.input(
                            value=FacilitatorState.current_manual_mark_val,
                            on_change=FacilitatorState.set_current_manual_mark,
                            disabled=~FacilitatorState.can_evaluate_selected_test,
                            title=FacilitatorState.evaluation_permission_tooltip,
                            placeholder="Enter marks",
                            type="number",
                            size="2",
                            width="140px",
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        spacing="1",
                        align_items="start",
                    ),
                    rx.spacer(),
                    spacing="3",
                    width="100%",
                ),

                # Justification Area
                rx.vstack(
                    rx.text("Evaluation Justification / Remarks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"], padding_top="0.5em"),
                    locked_control(rx.text_area(
                        value=FacilitatorState.current_manual_justification_val,
                        on_change=FacilitatorState.set_current_manual_justification,
                        disabled=~FacilitatorState.can_evaluate_selected_test,
                        title=FacilitatorState.evaluation_permission_tooltip,
                        placeholder="Enter evaluation remarks explaining the marks awarded...",
                        size="2",
                        width="100%",
                        min_height="80px",
                    ), FacilitatorState.is_selected_evaluation_test_locked),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),

                # Navigation & Save Buttons
                rx.hstack(
                    rx.button(
                        rx.icon("arrow-left", size=13),
                        "Previous Question",
                        on_click=FacilitatorState.prev_manual_question,
                        disabled=FacilitatorState.manual_eval_q_index == 0,
                        variant="outline",
                        color_scheme="gray",
                        size="2",
                        font_family=FONT_BODY,
                    ),
                    rx.button(
                        "Next Question",
                        rx.icon("arrow-right", size=13),
                        on_click=FacilitatorState.next_manual_question,
                        disabled=FacilitatorState.manual_eval_q_index == FacilitatorState.current_candidate_responses.length() - 1,
                        variant="outline",
                        color_scheme="gray",
                        size="2",
                        font_family=FONT_BODY,
                    ),
                    rx.spacer(),
                    locked_control(rx.button(
                        rx.icon("check", size=14),
                        "Save Evaluation",
                        on_click=FacilitatorState.save_manual_evaluation,
                        disabled=~FacilitatorState.can_evaluate_selected_test,
                        title=FacilitatorState.evaluation_permission_tooltip,
                        background=COLORS["primary"],
                        color="white",
                        size="2",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                    ), FacilitatorState.is_selected_evaluation_test_locked),
                    spacing="2",
                    align_items="center",
                    width="100%",
                    padding_top="1.2em",
                ),

                spacing="2",
                width="100%",
            ),
            style={"maxWidth": "620px", "width": "90vw"},
            padding="1.8em",
            border_radius="14px",
        ),
        open=FacilitatorState.show_manual_eval_modal,
        on_open_change=FacilitatorState.set_show_manual_eval_modal,
    )


def answer_key_upload_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                rx.hstack(
                    rx.box(
                        rx.icon("award", size=20, color="#B54708"),
                        background="#FFFAEB",
                        padding="0.5em",
                        border_radius="8px",
                    ),
                    rx.dialog.title("Upload Model Answer Key"),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=16),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                        ),
                    ),
                    width="100%",
                    align_items="center",
                ),
                rx.dialog.description(
                    "Upload the official model answer key Excel or PDF file for benchmarking candidate responses.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                locked_control(rx.upload(
                    rx.vstack(
                        rx.icon("file-spreadsheet", size=32, color="#B54708"),
                        rx.text("Click to select answer key (.xlsx, .xls)", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
                        rx.button(
                            "Browse File",
                            size="2",
                            background="#B54708",
                            color="white",
                            font_family=FONT_BODY,
                            type="button",
                        ),
                        spacing="2",
                        align_items="center",
                        padding="2em",
                        width="100%",
                    ),
                    id="answer_key_upload_zone",
                    disabled=FacilitatorState.is_selected_evaluation_test_locked,
                    accept={
                        "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet": [".xlsx"],
                        "application/vnd.ms-excel": [".xls"],
                    },
                    max_files=1,
                    border=f"2px dashed {COLORS['line']}",
                    border_radius="10px",
                    background=COLORS["canvas"],
                    width="100%",
                    margin_y="1em",
                    cursor="pointer",
                ), FacilitatorState.is_selected_evaluation_test_locked),
                rx.cond(
                    rx.selected_files("answer_key_upload_zone").length() > 0,
                    rx.hstack(
                        rx.icon("file-check-2", size=16, color="#027A48"),
                        rx.text(
                            rx.selected_files("answer_key_upload_zone")[0],
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.spacer(),
                        locked_control(rx.button(
                            rx.icon("upload", size=14),
                            "Upload",
                            on_click=FacilitatorState.handle_answer_key_upload(rx.upload_files(upload_id="answer_key_upload_zone")),
                            disabled=FacilitatorState.is_selected_evaluation_test_locked,
                            size="2",
                            background="#027A48",
                            color="white",
                            font_family=FONT_BODY,
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        spacing="2",
                        align_items="center",
                        background="#ECFDF3",
                        border="1px solid #A6F4C5",
                        border_radius="8px",
                        padding="0.6em 1em",
                        width="100%",
                        margin_bottom="0.5em",
                    ),
                ),
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Close",
                            variant="outline",
                            color_scheme="gray",
                            font_family=FONT_BODY,
                            size="2",
                        ),
                    ),
                    locked_control(rx.button(
                        "Set Default Key (Mock)",
                        on_click=FacilitatorState.simulate_upload_answer_key,
                        disabled=FacilitatorState.is_selected_evaluation_test_locked,
                        background="#027A48",
                        color="white",
                        font_family=FONT_BODY,
                        size="2",
                    ), FacilitatorState.is_selected_evaluation_test_locked),
                    spacing="2",
                    width="100%",
                ),
                spacing="2",
                width="100%",
            ),
            max_width="480px",
            padding="1.8em",
            border_radius="14px",
        ),
        open=FacilitatorState.show_answer_key_upload_modal,
        on_open_change=FacilitatorState.set_show_answer_key_upload_modal,
    )


def ai_evaluation_trigger_modal() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                rx.hstack(
                    rx.box(
                        rx.icon("sparkles", size=20, color="#027A48"),
                        background="#ECFDF3",
                        padding="0.5em",
                        border_radius="8px",
                    ),
                    rx.dialog.title("Start AI Hybrid Evaluation"),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=16),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                        ),
                    ),
                    width="100%",
                    align_items="center",
                ),
                rx.dialog.description(
                    "AI evaluation verifies candidate answers against model criteria and generates score justifications.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),

                # Readiness checklist
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.icon("circle-check", size=16, color="#027A48"),
                            rx.text("Question Paper: ", FacilitatorState.eval_qp_filename, font_family=FONT_BODY, size="2", color=COLORS["ink"]),
                            spacing="2",
                            align_items="center",
                        ),
                        rx.hstack(
                            rx.icon("circle-check", size=16, color="#027A48"),
                            rx.text("Answer Key: Verified Benchmarks", font_family=FONT_BODY, size="2", color=COLORS["ink"]),
                            spacing="2",
                            align_items="center",
                        ),
                        rx.hstack(
                            rx.icon("circle-check", size=16, color="#027A48"),
                            rx.text("Candidate Response: " + FacilitatorState.selected_evaluation_candidate, font_family=FONT_BODY, size="2", color=COLORS["ink"]),
                            spacing="2",
                            align_items="center",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    background="#F0FDF4",
                    border="1px solid #BBF7D0",
                    border_radius="8px",
                    padding="1em",
                    margin_y="1em",
                    width="100%",
                ),

                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button("Cancel", variant="outline", color_scheme="gray", size="2"),
                    ),
                    locked_control(rx.button(
                        rx.icon("sparkles", size=14),
                        "Run AI Evaluation",
                        on_click=FacilitatorState.trigger_evaluation_tab_ai_eval,
                        disabled=FacilitatorState.is_selected_evaluation_test_locked,
                        background="#027A48",
                        color="white",
                        size="2",
                        _hover={"background": "#05603A"},
                    ), FacilitatorState.is_selected_evaluation_test_locked),
                    spacing="2",
                    width="100%",
                ),
                spacing="2",
                width="100%",
            ),
            max_width="500px",
            padding="1.8em",
            border_radius="14px",
        ),
        open=FacilitatorState.show_ai_eval_modal,
        on_open_change=FacilitatorState.set_show_ai_eval_modal,
    )


def ai_eval_progress_modal() -> rx.Component:
    """Fullscreen overlay showing per-question AI evaluation progress."""
    total = FacilitatorState.eval_progress_questions.length()
    completed = FacilitatorState.eval_progress_current
    pct = rx.cond(
        total > 0,
        (completed * 100 // total),
        0,
    )

    def question_row(q: dict) -> rx.Component:
        is_completed = q["status"] == "completed"
        is_evaluating = q["status"] == "evaluating"
        return rx.hstack(
            # Number badge
            rx.box(
                rx.cond(
                    is_completed,
                    rx.icon("check", size=12, color="white"),
                    rx.cond(
                        is_evaluating,
                        rx.icon("loader", size=12, color="white"),
                        rx.text("·", color="#94A3B8", size="2", font_weight="700"),
                    ),
                ),
                width="24px",
                height="24px",
                border_radius="50%",
                display="flex",
                align_items="center",
                justify_content="center",
                background=rx.cond(
                    is_completed,
                    "#027A48",
                    rx.cond(is_evaluating, "#6C3FF4", "#E2E8F0"),
                ),
                flex_shrink="0",
            ),
            rx.text(
                q["label"],
                font_family=FONT_BODY,
                size="2",
                font_weight=rx.cond(is_evaluating, "600", "400"),
                color=rx.cond(
                    is_completed,
                    "#027A48",
                    rx.cond(is_evaluating, "#6C3FF4", "#64748B"),
                ),
            ),
            rx.spacer(),
            rx.cond(
                is_completed,
                rx.hstack(
                    rx.icon("circle-check", size=14, color="#027A48"),
                    rx.text("Completed", size="2", color="#027A48", font_family=FONT_BODY, font_weight="500"),
                    spacing="1",
                    align_items="center",
                ),
                rx.cond(
                    is_evaluating,
                    rx.hstack(
                        rx.spinner(size="1", color="#6C3FF4"),
                        rx.text("Evaluating...", size="2", color="#6C3FF4", font_family=FONT_BODY, font_weight="500"),
                        spacing="1",
                        align_items="center",
                    ),
                    rx.hstack(
                        rx.icon("clock", size=14, color="#94A3B8"),
                        rx.text("Pending", size="2", color="#94A3B8", font_family=FONT_BODY),
                        spacing="1",
                        align_items="center",
                    ),
                ),
            ),
            width="100%",
            padding="0.65em 0.9em",
            border_radius="8px",
            background=rx.cond(
                is_evaluating,
                "rgba(108,63,244,0.07)",
                rx.cond(is_completed, "rgba(2,122,72,0.05)", "transparent"),
            ),
            border=rx.cond(
                is_evaluating,
                "1px solid rgba(108,63,244,0.2)",
                rx.cond(is_completed, "1px solid rgba(2,122,72,0.15)", "1px solid #F1F5F9"),
            ),
            align_items="center",
            spacing="3",
        )

    return rx.cond(
        FacilitatorState.show_eval_progress_modal,
        rx.box(
            rx.box(
                rx.vstack(
                    # Header
                    rx.hstack(
                        rx.box(
                            rx.icon("sparkles", size=18, color="#6C3FF4"),
                            background="#EDE9FE",
                            padding="0.5em",
                            border_radius="8px",
                            flex_shrink="0",
                        ),
                        rx.text(
                            "AI Evaluation in Progress",
                            font_family=FONT_DISPLAY,
                            size="4",
                            font_weight="700",
                            color="#1E293B",
                        ),
                        rx.spacer(),
                        rx.button(
                            rx.icon("minus", size=14, color="#6C3FF4"),
                            rx.text("Minimize", font_family=FONT_BODY, font_size="13px", font_weight="500", color="#6C3FF4"),
                            on_click=FacilitatorState.minimize_eval_progress_modal,
                            variant="outline",
                            border="1px solid #DDD6FE",
                            background="white",
                            border_radius="8px",
                            padding="0.35em 0.85em",
                            cursor="pointer",
                            _hover={"background": "#F5F3FF", "border_color": "#C4B5FD"},
                        ),
                        spacing="3",
                        align_items="center",
                        width="100%",
                    ),
                    # Description
                    rx.vstack(
                        rx.text(
                            "AI is evaluating the candidate response question by question.",
                            font_family=FONT_BODY,
                            size="2",
                            color="#475569",
                        ),
                        rx.text(
                            "Please do not close this window. This may take a few minutes.",
                            font_family=FONT_BODY,
                            size="2",
                            color="#94A3B8",
                        ),
                        spacing="1",
                        width="100%",
                    ),
                    # Progress bar + text
                    rx.vstack(
                        rx.hstack(
                            rx.box(
                                rx.box(
                                    height="8px",
                                    border_radius="99px",
                                    background="linear-gradient(90deg, #6C3FF4, #9B6DFA)",
                                    width=pct.to_string() + "%",
                                    transition="width 0.5s ease",
                                ),
                                background="#EDE9FE",
                                border_radius="99px",
                                height="8px",
                                flex="1",
                                overflow="hidden",
                            ),
                            rx.text(
                                completed.to_string() + " of " + total.to_string() + " questions evaluated",
                                font_family=FONT_BODY,
                                size="1",
                                color="#64748B",
                                white_space="nowrap",
                            ),
                            rx.text(
                                pct.to_string() + "%",
                                font_family=FONT_BODY,
                                size="1",
                                font_weight="600",
                                color="#6C3FF4",
                                white_space="nowrap",
                            ),
                            spacing="3",
                            align_items="center",
                            width="100%",
                        ),
                        spacing="2",
                        width="100%",
                    ),
                    # Question list
                    rx.vstack(
                        rx.foreach(
                            FacilitatorState.eval_progress_questions,
                            question_row,
                        ),
                        spacing="2",
                        width="100%",
                        max_height="320px",
                        overflow_y="auto",
                    ),
                    # Info box explaining Minimize and Stop
                    rx.hstack(
                        rx.icon("info", size=20, color="#0284C7", flex_shrink="0"),
                        rx.vstack(
                            rx.text(
                                "• You can ",
                                rx.text.strong("minimize"),
                                " this window while evaluation continues in the background.",
                                font_family=FONT_BODY,
                                font_size="12px",
                                color="#0369A1",
                                line_height="1.4",
                            ),
                            rx.text(
                                "• Use ",
                                rx.text.strong("Stop"),
                                " to pause the evaluation and save completed results.",
                                font_family=FONT_BODY,
                                font_size="12px",
                                color="#0369A1",
                                line_height="1.4",
                            ),
                            spacing="1",
                            width="100%",
                        ),
                        background="#F0F9FF",
                        border="1px solid #BAE6FD",
                        border_radius="10px",
                        padding="0.75em 1em",
                        spacing="3",
                        align_items="flex-start",
                        width="100%",
                    ),
                    # Action buttons (Stop, Resume, Restart)
                    rx.hstack(
                        locked_control(rx.button(
                            rx.icon("pause", size=14, color="#EF4444"),
                            rx.text("Stop", font_family=FONT_BODY, font_weight="500", size="2", color="#EF4444"),
                            on_click=FacilitatorState.stop_ai_evaluation,
                            disabled=FacilitatorState.is_selected_evaluation_test_locked,
                            variant="outline",
                            border="1px solid #FCA5A5",
                            background="white",
                            border_radius="8px",
                            padding="0.5em 1.75em",
                            cursor="pointer",
                            _hover={"background": "#FEF2F2", "border_color": "#F87171"},
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        locked_control(rx.button(
                            rx.icon("play", size=14, color="#6C3FF4"),
                            rx.text("Resume", font_family=FONT_BODY, font_weight="500", size="2", color="#6C3FF4"),
                            on_click=FacilitatorState.resume_ai_evaluation,
                            disabled=FacilitatorState.is_selected_evaluation_test_locked,
                            variant="outline",
                            border="1px solid #DDD6FE",
                            background="white",
                            border_radius="8px",
                            padding="0.5em 1.75em",
                            cursor="pointer",
                            _hover={"background": "#F5F3FF", "border_color": "#C4B5FD"},
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        locked_control(rx.button(
                            rx.icon("rotate-ccw", size=14, color="#475569"),
                            rx.text("Restart", font_family=FONT_BODY, font_weight="500", size="2", color="#475569"),
                            on_click=FacilitatorState.open_restart_confirm_modal,
                            disabled=FacilitatorState.is_selected_evaluation_test_locked,
                            variant="outline",
                            border="1px solid #CBD5E1",
                            background="white",
                            border_radius="8px",
                            padding="0.5em 1.75em",
                            cursor="pointer",
                            _hover={"background": "#F8FAFC", "border_color": "#94A3B8"},
                        ), FacilitatorState.is_selected_evaluation_test_locked),
                        spacing="3",
                        justify="center",
                        align_items="center",
                        width="100%",
                        padding_top="0.25em",
                    ),
                    spacing="4",
                    width="100%",
                    padding="1.8em",
                ),
                # Restart Confirmation Dialog Overlay (if open)
                rx.cond(
                    FacilitatorState.show_restart_confirm_modal,
                    rx.box(
                        rx.box(
                            rx.vstack(
                                rx.text(
                                    "Restart Evaluation?",
                                    font_family=FONT_DISPLAY,
                                    size="3",
                                    font_weight="700",
                                    color="#1E293B",
                                ),
                                rx.text(
                                    "Are you sure you want to restart the evaluation? This will restart the evaluation process.",
                                    font_family=FONT_BODY,
                                    size="2",
                                    color="#64748B",
                                ),
                                rx.hstack(
                                    rx.button(
                                        "Cancel",
                                        on_click=FacilitatorState.close_restart_confirm_modal,
                                        variant="outline",
                                        border="1px solid #CBD5E1",
                                        color="#64748B",
                                        font_family=FONT_BODY,
                                        size="2",
                                        border_radius="6px",
                                        cursor="pointer",
                                    ),
                                    locked_control(rx.button(
                                        "Restart",
                                        on_click=FacilitatorState.restart_ai_evaluation,
                                        disabled=FacilitatorState.is_selected_evaluation_test_locked,
                                        background="#6C3FF4",
                                        color="white",
                                        font_family=FONT_BODY,
                                        size="2",
                                        border_radius="6px",
                                        cursor="pointer",
                                        _hover={"background": "#5B32DB"},
                                    ), FacilitatorState.is_selected_evaluation_test_locked),
                                    spacing="2",
                                    justify="end",
                                    width="100%",
                                    padding_top="0.8em",
                                ),
                                spacing="2",
                                width="100%",
                            ),
                            background="white",
                            border_radius="12px",
                            padding="1.5em",
                            box_shadow="0 10px 25px rgba(0,0,0,0.2)",
                            max_width="380px",
                            width="90%",
                        ),
                        position="absolute",
                        top="0",
                        left="0",
                        width="100%",
                        height="100%",
                        background="rgba(15,23,42,0.45)",
                        border_radius="16px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                        z_index="10",
                        backdrop_filter="blur(1px)",
                    ),
                    rx.fragment(),
                ),
                position="relative",
                background="white",
                border_radius="16px",
                box_shadow="0 24px 64px rgba(0,0,0,0.22)",
                max_width="520px",
                width="92vw",
            ),
            position="fixed",
            top="0",
            left="0",
            width="100vw",
            height="100vh",
            background="rgba(15,23,42,0.55)",
            display="flex",
            align_items="center",
            justify_content="center",
            z_index="9999",
            backdrop_filter="blur(2px)",
        ),
        rx.fragment(),
    )


def candidate_test_status_modal() -> rx.Component:
    """Candidate Test Status popup displayed before proceeding to Manual or AI evaluation."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.box(
                        rx.icon("users", size=20, color="#7C3AED"),
                        background="#F4F3FF",
                        padding="0.5em",
                        border_radius="8px",
                    ),
                    rx.vstack(
                        rx.dialog.title("Candidate Test Status", font_family=FONT_BODY, size="4", weight="bold", color=COLORS["ink"]),
                        rx.dialog.description(
                            "Review candidate completion status before proceeding with evaluation.",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=16),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                            on_click=FacilitatorState.close_candidate_test_status,
                        ),
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                    border_bottom=f"1px solid {COLORS['line']}",
                ),

                # Stat Summary Cards (4 columns)
                rx.grid(
                    # 1. Total Candidates
                    rx.box(
                        rx.vstack(
                            rx.text("Total Candidates", font_family=FONT_BODY, size="1", color="#6941C6", weight="medium"),
                            rx.text(FacilitatorState.candidate_test_status_total_str, font_family=FONT_DISPLAY, size="6", weight="bold", color="#53389E"),
                            spacing="1",
                            align_items="center",
                        ),
                        background="#F4F3FF",
                        border="1px solid #EDE9FE",
                        border_radius="8px",
                        padding="0.75em 1em",
                        text_align="center",
                    ),
                    # 2. Completed
                    rx.box(
                        rx.vstack(
                            rx.text("Completed", font_family=FONT_BODY, size="1", color="#027A48", weight="medium"),
                            rx.text(FacilitatorState.candidate_test_status_completed_str, font_family=FONT_DISPLAY, size="6", weight="bold", color="#027A48"),
                            spacing="1",
                            align_items="center",
                        ),
                        background="#ECFDF3",
                        border="1px solid #D1FADF",
                        border_radius="8px",
                        padding="0.75em 1em",
                        text_align="center",
                    ),
                    # 3. Not Completed
                    rx.box(
                        rx.vstack(
                            rx.text("Not Completed", font_family=FONT_BODY, size="1", color="#B54708", weight="medium"),
                            rx.text(FacilitatorState.candidate_test_status_not_completed_str, font_family=FONT_DISPLAY, size="6", weight="bold", color="#B54708"),
                            spacing="1",
                            align_items="center",
                        ),
                        background="#FFFAEB",
                        border="1px solid #FEDF89",
                        border_radius="8px",
                        padding="0.75em 1em",
                        text_align="center",
                    ),
                    # 4. Absent
                    rx.box(
                        rx.vstack(
                            rx.text("Absent", font_family=FONT_BODY, size="1", color="#B42318", weight="medium"),
                            rx.text(FacilitatorState.candidate_test_status_absent_str, font_family=FONT_DISPLAY, size="6", weight="bold", color="#B42318"),
                            spacing="1",
                            align_items="center",
                        ),
                        background="#FEF3F2",
                        border="1px solid #FECDCA",
                        border_radius="8px",
                        padding="0.75em 1em",
                        text_align="center",
                    ),
                    columns=rx.breakpoints(initial="1", sm="2", md="2", lg="4"),
                    spacing="3",
                    width="100%",
                    margin_y="0.8em",
                ),

                # Candidates Table (Columns: #, Candidate Name, Test Status) - NO Candidate ID
                rx.box(
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell(rx.text("#", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="50px"),
                                rx.table.column_header_cell(rx.text("Candidate Name", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                                rx.table.column_header_cell(rx.text("Test Status", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="140px"),
                            ),
                        ),
                        rx.table.body(
                            rx.foreach(
                                FacilitatorState.candidate_test_status_rows,
                                lambda row: rx.table.row(
                                    rx.table.cell(rx.text(row["index"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                                    rx.table.cell(rx.text(row["name"], font_family=FONT_BODY, size="1", weight="medium", color=COLORS["ink"])),
                                    rx.table.cell(
                                        rx.cond(
                                            row["status"] == "Completed",
                                            rx.badge("Completed", color_scheme="green", variant="soft", size="2"),
                                            rx.cond(
                                                row["status"] == "Not Completed",
                                                rx.badge("Not Completed", color_scheme="amber", variant="soft", size="2"),
                                                rx.badge("Absent", color_scheme="red", variant="soft", size="2"),
                                            ),
                                        ),
                                    ),
                                ),
                            ),
                        ),
                        width="100%",
                    ),
                    border=f"1px solid {COLORS['line']}",
                    border_radius="8px",
                    overflow="hidden",
                    width="100%",
                    max_height="280px",
                    overflow_y="auto",
                ),

                # Info banner if incomplete or absent exist
                rx.cond(
                    FacilitatorState.candidate_test_status_has_incomplete,
                    rx.box(
                        rx.hstack(
                            rx.icon("circle-alert", size=18, color="#7C3AED"),
                            rx.vstack(
                                rx.text(
                                    "There are " + FacilitatorState.candidate_test_status_incomplete_count_str + " candidates who have not completed the test.",
                                    font_family=FONT_BODY,
                                    size="1",
                                    color="#53389E",
                                    weight="bold",
                                ),
                                rx.text(
                                    "Click \"Mark Incomplete/Absent as 0 and Proceed\" to assign zero marks to not completed/absent candidates and continue the evaluation.",
                                    font_family=FONT_BODY,
                                    size="1",
                                    color="#6941C6",
                                ),
                                spacing="0",
                                align_items="start",
                            ),
                            spacing="3",
                            align_items="start",
                        ),
                        background="#F9F5FF",
                        border="1px solid #D6BBFB",
                        border_radius="8px",
                        padding="0.75em 1em",
                        width="100%",
                        margin_top="0.8em",
                    ),
                ),

                # Footer Buttons
                rx.hstack(
                    rx.spacer(),
                    rx.button(
                        "Cancel",
                        on_click=FacilitatorState.close_candidate_test_status,
                        size="2",
                        variant="outline",
                        color_scheme="gray",
                        font_family=FONT_BODY,
                        border_radius="8px",
                    ),
                    rx.button(
                        "Mark Incomplete/Absent as 0 and Proceed",
                        on_click=FacilitatorState.proceed_from_candidate_test_status,
                        size="2",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        border_radius="8px",
                        _hover={"background": COLORS["primary_hover"]},
                    ),
                    spacing="3",
                    width="100%",
                    align_items="center",
                    padding_top="1em",
                ),
                spacing="3",
                width="100%",
                align_items="stretch",
            ),
            max_width="620px",
            width="90vw",
            padding="1.5em",
            border_radius="12px",
            background=COLORS["surface"],
        ),
        open=FacilitatorState.show_candidate_test_status_modal,
        on_open_change=FacilitatorState.close_candidate_test_status,
    )


def review_evaluation_modal() -> rx.Component:
    """Question-wise Review Evaluation interface supporting both Manual and AI evaluations."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.cond(
                        FacilitatorState.review_eval_method == "ai",
                        rx.box(
                            rx.icon("sparkles", size=20, color="#027A48"),
                            background="#ECFDF3",
                            padding="0.5em",
                            border_radius="8px",
                        ),
                        rx.box(
                            rx.icon("pencil", size=20, color=COLORS["primary"]),
                            background=COLORS["primary_soft"],
                            padding="0.5em",
                            border_radius="8px",
                        ),
                    ),
                    rx.vstack(
                        rx.dialog.title(
                            FacilitatorState.review_eval_modal_title,
                            font_family=FONT_BODY,
                            size="4",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.dialog.description(
                            "Review and update candidate marks, evaluation justifications, and facilitator remarks.",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=16),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                            on_click=FacilitatorState.close_review_evaluation,
                        ),
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                    border_bottom=f"1px solid {COLORS['line']}",
                ),

                # Controls Row: Select Candidate, Select Question, Previous/Next, Evaluation Method pill
                rx.hstack(
                    rx.hstack(
                        rx.text("Select Candidate", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                        rx.select(
                            FacilitatorState.review_eval_candidate_options,
                            value=FacilitatorState.review_eval_selected_candidate,
                            on_change=FacilitatorState.set_review_eval_selected_candidate,
                            size="1",
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    rx.hstack(
                        rx.text("Select Question", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                        rx.select(
                            FacilitatorState.review_eval_question_options,
                            value=FacilitatorState.review_eval_selected_question_label,
                            on_change=FacilitatorState.set_review_eval_selected_question,
                            size="1",
                        ),
                        spacing="2",
                        align_items="center",
                        margin_left="1em",
                    ),
                    rx.spacer(),
                    rx.cond(
                        FacilitatorState.review_eval_method == "ai",
                        rx.badge(
                            rx.icon("sparkles", size=12),
                            "AI Evaluation",
                            color_scheme="green",
                            variant="soft",
                            size="2",
                        ),
                        rx.badge(
                            rx.icon("pencil", size=12),
                            "Manual Evaluation",
                            color_scheme="purple",
                            variant="soft",
                            size="2",
                        ),
                    ),
                    rx.button(
                        rx.icon("arrow-left", size=13),
                        "Previous",
                        on_click=FacilitatorState.review_eval_prev_question,
                        size="1",
                        variant="outline",
                        color_scheme="gray",
                        font_family=FONT_BODY,
                    ),
                    rx.button(
                        "Next",
                        rx.icon("arrow-right", size=13),
                        on_click=FacilitatorState.review_eval_next_question,
                        size="1",
                        variant="outline",
                        color_scheme="indigo",
                        font_family=FONT_BODY,
                    ),
                    spacing="2",
                    width="100%",
                    align_items="center",
                    padding_y="0.6em",
                ),

                # Highlighted Question Box
                rx.box(
                    rx.text(
                        FacilitatorState.review_eval_question_text,
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color="#4F46E5",
                        line_height="1.5",
                    ),
                    background="#F5F3FF",
                    border="1px solid #EDE9FE",
                    border_radius="8px",
                    padding="0.85em 1.2em",
                    width="100%",
                    margin_bottom="0.8em",
                ),

                # Results Table or Empty State
                rx.cond(
                    FacilitatorState.review_eval_has_results,
                    rx.box(
                        rx.table.root(
                            rx.table.header(
                                rx.table.row(
                                    rx.table.column_header_cell(rx.text("#", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="45px"),
                                    rx.table.column_header_cell(rx.text("Candidate Name", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="160px"),
                                    rx.table.column_header_cell(rx.text("Candidate Response", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="150px"),
                                    rx.table.column_header_cell(rx.text(FacilitatorState.review_eval_max_marks_label, font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="110px"),
                                    rx.table.column_header_cell(rx.text("Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="80px"),
                                    rx.table.column_header_cell(rx.text("Evaluation Justification", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), min_width="220px"),
                                    rx.table.column_header_cell(rx.text("Facilitator Remarks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), min_width="180px"),
                                    rx.table.column_header_cell(rx.text("Action", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="85px"),
                                ),
                            ),
                            rx.table.body(
                                rx.foreach(
                                    FacilitatorState.review_eval_candidate_rows,
                                    lambda row: rx.table.row(
                                        rx.table.cell(rx.text(row["index"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), vertical_align="middle"),
                                        rx.table.cell(rx.text(row["name"], font_family=FONT_BODY, size="1", weight="bold", color=COLORS["ink"]), vertical_align="middle"),
                                        rx.table.cell(
                                            rx.text(row["response"], font_family=FONT_BODY, size="1", color="#374151", weight="medium", overflow_wrap="break-word"),
                                            vertical_align="middle",
                                        ),
                                        rx.table.cell(
                                            locked_control(rx.input(
                                                value=row["marks"],
                                                on_change=lambda val: FacilitatorState.set_review_row_mark(row["key"], val),
                                                disabled=~FacilitatorState.can_evaluate_selected_test,
                                                title=FacilitatorState.evaluation_permission_tooltip,
                                                size="1",
                                                width="75px",
                                                font_family=FONT_BODY,
                                            ), FacilitatorState.is_selected_evaluation_test_locked),
                                            vertical_align="middle",
                                        ),
                                        rx.table.cell(
                                            rx.text(
                                                row["score"],
                                                font_family=FONT_BODY,
                                                size="1",
                                                weight="bold",
                                                color=rx.cond(row["score"] == "0%", "#D92D20", "#027A48"),
                                            ),
                                            vertical_align="middle",
                                        ),
                                        rx.table.cell(
                                            locked_control(rx.input(
                                                value=row["justification"],
                                                on_change=lambda val: FacilitatorState.set_review_row_justification(row["key"], val),
                                                disabled=~FacilitatorState.can_evaluate_selected_test,
                                                title=FacilitatorState.evaluation_permission_tooltip,
                                                size="1",
                                                font_family=FONT_BODY,
                                                width="100%",
                                            ), FacilitatorState.is_selected_evaluation_test_locked),
                                            vertical_align="middle",
                                        ),
                                        rx.table.cell(
                                            locked_control(rx.input(
                                                value=row["remarks"],
                                                placeholder="Facilitator remarks...",
                                                on_change=lambda val: FacilitatorState.set_review_row_remarks(row["key"], val),
                                                disabled=~FacilitatorState.can_evaluate_selected_test,
                                                title=FacilitatorState.evaluation_permission_tooltip,
                                                size="1",
                                                font_family=FONT_BODY,
                                                width="100%",
                                            ), FacilitatorState.is_selected_evaluation_test_locked),
                                            vertical_align="middle",
                                        ),
                                        rx.table.cell(
                                            locked_control(rx.button(
                                                "Save",
                                                on_click=lambda: FacilitatorState.save_review_row(row["key"], row["name"], row["max_marks"]),
                                                disabled=~FacilitatorState.can_evaluate_selected_test,
                                                title=FacilitatorState.evaluation_permission_tooltip,
                                                size="1",
                                                background=COLORS["primary"],
                                                color="white",
                                                font_family=FONT_BODY,
                                                border_radius="6px",
                                                _hover={"background": COLORS["primary_hover"]},
                                            ), FacilitatorState.is_selected_evaluation_test_locked),
                                            vertical_align="middle",
                                        ),
                                    ),
                                ),
                            ),
                            width="100%",
                        ),
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        overflow_x="auto",
                        max_height="420px",
                        overflow_y="auto",
                        width="100%",
                    ),
                    # Empty state when results are unavailable
                    rx.box(
                        rx.vstack(
                            rx.icon("circle-alert", size=24, color=COLORS["slate"]),
                            rx.text(
                                "No evaluation results available for this candidate and question.",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["slate"],
                                weight="medium",
                            ),
                            spacing="2",
                            align_items="center",
                            justify_content="center",
                            padding="3.5em 1em",
                            width="100%",
                        ),
                        background=COLORS["canvas"],
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        width="100%",
                    ),
                ),
                spacing="3",
                width="100%",
                align_items="stretch",
            ),
            max_width="1180px",
            width="95vw",
            max_height="90vh",
            overflow_y="auto",
            padding="1.8em",
            border_radius="12px",
            background=COLORS["surface"],
        ),
        open=FacilitatorState.show_review_evaluation_modal,
        on_open_change=FacilitatorState.close_review_evaluation,
    )


def evaluation_tab() -> rx.Component:
    """Evaluation tab interface matching reference screenshot exactly."""
    return rx.vstack(
        evaluation_test_header(),
        evaluation_candidate_selection_card(),
        evaluation_files_card(),
        evaluation_methods_card(),
        candidate_response_modal(),
        manual_evaluation_modal(),
        answer_key_upload_modal(),
        ai_evaluation_trigger_modal(),
        ai_eval_progress_modal(),
        candidate_test_status_modal(),
        review_evaluation_modal(),
        candidate_submission_popup(),
        spacing="4",
        width="100%",
        align_items="stretch",
    )



# ──────────────────────────────────────────────────────────────────────────────
# Results Tab — Performance Summary & AI Analytics
# ──────────────────────────────────────────────────────────────────────────────

def results_summary_card(
    icon_name: str,
    label: str,
    value: str,
    subtext: str,
    bg_color: str,
    icon_color: str,
    text_color: str,
) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon(icon_name, size=24, color=icon_color),
                background=bg_color,
                padding="0.75em",
                border_radius="10px",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.vstack(
                rx.text(
                    label,
                    font_family=FONT_BODY,
                    size="1",
                    weight="bold",
                    color=COLORS["slate"],
                    letter_spacing="0.04em",
                ),
                rx.text(
                    value,
                    font_family=FONT_DISPLAY,
                    size="7",
                    weight="bold",
                    color=text_color,
                ),
                rx.text(
                    subtext,
                    font_family=FONT_BODY,
                    size="1",
                    color=COLORS["slate"],
                ),
                spacing="0",
                align_items="start",
            ),
            spacing="3",
            align_items="center",
            width="100%",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.2em 1.5em",
        flex="1",
        min_width="220px",
    )


def results_dimension_tab_pill(tab_key: str, label: str) -> rx.Component:
    is_active = FacilitatorState.results_active_dimension_tab == tab_key
    return rx.box(
        rx.text(
            label,
            font_family=FONT_BODY,
            size="2",
            weight=rx.cond(is_active, "bold", "medium"),
            color=rx.cond(is_active, "white", "#475467"),
        ),
        background=rx.cond(is_active, "#4F46E5", "#F1F5F9"),
        padding="0.45em 1.1em",
        border_radius="8px",
        cursor="pointer",
        on_click=FacilitatorState.set_results_dimension_tab(tab_key),
        _hover={"background": rx.cond(is_active, "#4338CA", "#E2E8F0")},
        transition="all 0.15s ease",
    )


def results_vertical_dimension_bar_item(item: dict) -> rx.Component:
    """Renders a single vertical bar for any dimension (CO, LO, KT, Domain, RBT, Tests)."""
    return rx.box(
        # Score percentage above bar
        rx.text(
            item["score"].to_string(), "%",
            font_family=FONT_BODY,
            size="1",
            weight="bold",
            color=COLORS["ink"],
            position="absolute",
            bottom=f"calc({item['score']}% + 4px)",
            left="50%",
            transform="translateX(-50%)",
            text_align="center",
            white_space="nowrap",
            z_index="4",
        ),
        # The vertical bar itself - anchored to bottom 0 of canvas
        rx.box(
            position="absolute",
            bottom="0",
            left="50%",
            transform="translateX(-50%)",
            width="60%",
            max_width="48px",
            min_width="14px",
            style={"height": item["score"].to_string() + "%"},
            background="#5B5BD6",
            border_radius="6px 6px 0 0",
            transition="height 0.3s ease",
            z_index="2",
        ),
        # Label (e.g. LO-1.1, CO-1.0) positioned directly beneath baseline
        rx.text(
            item["name"],
            font_family=FONT_BODY,
            size="1",
            weight="medium",
            color=COLORS["slate"],
            position="absolute",
            top="100%",
            left="50%",
            transform="translateX(-50%)",
            padding_top="6px",
            text_align="center",
            white_space="nowrap",
        ),
        position="relative",
        flex="1",
        min_width="0",
        max_width="72px",
        height="180px",
    )


def results_vertical_bar_chart() -> rx.Component:
    return rx.vstack(
        rx.hstack(
            # Y-Axis Label — explicit height matches the chart canvas height
            rx.box(
                rx.text(
                    "Score (%)",
                    font_family=FONT_BODY,
                    size="1",
                    weight="medium",
                    color=COLORS["slate"],
                    transform="rotate(-90deg)",
                    white_space="nowrap",
                ),
                display="flex",
                align_items="center",
                justify_content="center",
                width="28px",
                height="180px",
            ),
            # Y-Axis Ticks
            rx.vstack(
                rx.text("100%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                rx.text("75%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                rx.text("50%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                rx.text("25%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                rx.text("0%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                style={"justify_content": "space-between"},
                height="180px",
                align_items="end",
                padding_right="0.5em",
                flex_direction="column",
                display="flex",
            ),
            # Chart Canvas
            rx.box(
                # Horizontal Gridlines
                rx.box(position="absolute", left="0", right="0", top="0%", border_top="1px dashed #E2E8F0", z_index="1"),
                rx.box(position="absolute", left="0", right="0", top="25%", border_top="1px dashed #E2E8F0", z_index="1"),
                rx.box(position="absolute", left="0", right="0", top="50%", border_top="1px dashed #E2E8F0", z_index="1"),
                rx.box(position="absolute", left="0", right="0", top="75%", border_top="1px dashed #E2E8F0", z_index="1"),
                rx.box(position="absolute", left="0", right="0", bottom="0", border_top="1px solid #CBD5E1", z_index="1"),

                # Dynamic Pass Mark Dotted Line
                rx.box(position="absolute", left="0", right="0", top=FacilitatorState.results_pass_line_top, border_top="1.5px dashed #EF4444", z_index="2"),
                rx.box(
                    rx.text("Pass Mark", font_family=FONT_BODY, size="1", weight="bold", color="#DC2626", text_align="center"),
                    rx.text(FacilitatorState.results_pass_percentage_str, font_family=FONT_BODY, size="1", weight="bold", color="#DC2626", text_align="center"),
                    background="#FEF2F2",
                    border="1px solid #FECACA",
                    border_radius="4px",
                    padding="0.15em 0.45em",
                    position="absolute",
                    right="-74px",
                    top=FacilitatorState.results_pass_badge_top,
                    z_index="3",
                ),
              
                # Bars row
                rx.cond(
                    FacilitatorState.results_bar_chart_items.length() > 0,
                    rx.hstack(
                        rx.foreach(
                            FacilitatorState.results_bar_chart_items,
                            lambda item: results_vertical_dimension_bar_item(item),
                        ),
                        style={"justify_content": "space-evenly"},
                        align_items="end",
                        height="180px",
                        width="100%",
                        z_index="4",
                        position="relative",
                        padding_x="0.8em",
                    ),
                    rx.center(
                        rx.text(
                            "No mapped data available for this dimension in the selected test.",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["placeholder"],
                        ),
                        height="180px",
                        width="100%",
                    ),
                ),
                position="relative",
                height="180px",
                flex="1",
                min_width="0",
                border_left="1px solid #CBD5E1",
                border_bottom="1px solid #CBD5E1",
                margin_right="85px",
                margin_bottom="28px",
            ),
            spacing="1",
            align_items="end",
            width="100%",
        ),
        spacing="1",
        width="100%",
    )


def results_horizontal_dimension_row(item: dict) -> rx.Component:
    return rx.vstack(
        rx.hstack(
            rx.text(item["name"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
            rx.spacer(),
            rx.text(
                item["score"].to_string(), "%",
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=rx.cond(item["score"].to(int) >= 80, "#059669", "#4F46E5"),
            ),
            spacing="2",
            width="100%",
        ),
        rx.box(
            # Filled bar
            rx.box(
                width=f"{item['score']}%",
                height="100%",
                background=rx.cond(
                    item["score"].to(int) >= 80,
                    "linear-gradient(90deg, #6366F1, #059669)",
                    "linear-gradient(90deg, #818CF8, #4F46E5)",
                ),
                border_radius="6px",
                transition="width 0.3s ease",
            ),
            # 50% Pass threshold line
            rx.box(
                position="absolute",
                left="50%",
                top="0",
                bottom="0",
                width="2px",
                border_left="2px dashed #EF4444",
                z_index="2",
            ),
            height="14px",
            background="#F1F5F9",
            border="1px solid #E2E8F0",
            border_radius="6px",
            overflow="hidden",
            position="relative",
            width="100%",
        ),
        spacing="1",
        width="100%",
        padding_y="0.3em",
    )


def results_horizontal_bar_chart() -> rx.Component:
    return rx.vstack(
        # Guide Header
        rx.hstack(
            rx.text("Dimension / Competency", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
            rx.spacer(),
            rx.box(
                rx.text("50% Pass Mark", font_family=FONT_BODY, size="1", color="#DC2626", weight="bold"),
                padding_right="80px",
            ),
            rx.text("Score (%)", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
            width="100%",
            padding_bottom="0.4em",
            border_bottom="1px solid #F1F5F9",
        ),
        rx.vstack(
            rx.foreach(
                FacilitatorState.results_current_dimension_items,
                lambda item: results_horizontal_dimension_row(item),
            ),
            spacing="2",
            width="100%",
            padding_top="0.4em",
        ),
        spacing="1",
        width="100%",
    )


def results_key_insight_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon("trending-up", size=16, color="#4F46E5"),
                rx.text(
                    "KEY INSIGHT",
                    font_family=FONT_BODY,
                    size="1",
                    weight="bold",
                    color="#64748B",
                    letter_spacing="0.05em",
                ),
                spacing="2",
                align_items="center",
                padding_bottom="1.2em",
            ),
            rx.cond(
                FacilitatorState.results_insight_start_val != "",
                rx.vstack(
                    rx.text(
                        "Performance improved by",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.text(
                            FacilitatorState.results_insight_diff_val.to_string(),
                            font_family=FONT_DISPLAY,
                            size="9",
                            weight="bold",
                            color="#059669",
                            line_height="1",
                        ),
                        rx.text(
                            "percentage points",
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        spacing="2",
                        align_items="baseline",
                        margin_y="0.3em",
                    ),
                    rx.text(
                        "from ",
                        FacilitatorState.results_insight_start_val,
                        " to ",
                        FacilitatorState.results_insight_end_val,
                        ".",
                        font_family=FONT_BODY,
                        size="2",
                        color=COLORS["ink"],
                        weight="bold",
                    ),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),
                rx.vstack(
                    rx.text(
                        "Overall Score Attainment",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.text(
                            FacilitatorState.results_overall_score_val,
                            font_family=FONT_DISPLAY,
                            size="9",
                            weight="bold",
                            color=rx.cond(FacilitatorState.results_is_passing, "#059669", "#DC2626"),
                            line_height="1",
                        ),
                        rx.text(
                            "%",
                            font_family=FONT_DISPLAY,
                            size="6",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        spacing="1",
                        align_items="baseline",
                        margin_y="0.3em",
                    ),
                    rx.text(
                        rx.cond(
                            FacilitatorState.results_selected_candidate == "All Candidates",
                            "Average across all evaluated candidates in this cohort.",
                            "Evaluated score for " + FacilitatorState.results_selected_candidate + ".",
                        ),
                        font_family=FONT_BODY,
                        size="2",
                        color=COLORS["slate"],
                    ),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),
            ),
            spacing="1",
            align_items="start",
            width="100%",
        ),
        background="#F8FAFC",
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.6em 1.4em",
        width="32%",
        min_width="240px",
    )


def results_dimension_summary_card() -> rx.Component:
    summary = FacilitatorState.results_active_dimension_summary
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.box(
                    rx.icon("layout-grid", size=14, color="white"),
                    background="#6366F1",
                    padding="0.35em",
                    border_radius="6px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.text(
                    "Summary",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
                padding_bottom="0.8em",
            ),
            # 4-card horizontal stat row
            rx.grid(
                # Stat 1: Total items
                rx.vstack(
                    rx.text(summary["total_label"], font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(summary["total_val"], font_family=FONT_DISPLAY, size="7", weight="bold", color=COLORS["ink"]),
                    spacing="1",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                # Stat 2: Above pass mark
                rx.vstack(
                    rx.text(summary["passing_label"], font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(summary["passing_val"], font_family=FONT_DISPLAY, size="7", weight="bold", color=COLORS["ink"]),
                    spacing="1",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                # Stat 3: Average attainment
                rx.vstack(
                    rx.text(summary["avg_label"], font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(summary["avg_val"], font_family=FONT_DISPLAY, size="7", weight="bold", color="#059669"),
                    spacing="1",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                # Stat 4: Status badge
                rx.vstack(
                    rx.text("Status", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.badge(
                        summary["status"],
                        color_scheme=rx.cond(summary["is_passed"], "green", "red"),
                        variant="soft",
                        size="3",
                        padding="0.4em 1.2em",
                        border_radius="8px",
                    ),
                    spacing="2",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                columns=rx.breakpoints(initial="1", sm="2", md="2", lg="4"),
                spacing="3",
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.4em",
        width="100%",
        margin_top="1.4em",
    )


def results_dimension_info_banner() -> rx.Component:
    summary = FacilitatorState.results_active_dimension_summary
    return rx.box(
        rx.hstack(
            rx.icon("info", size=16, color="#2563EB"),
            rx.text(
                summary["info_text"],
                font_family=FONT_BODY,
                size="2",
                color="#1E40AF",
            ),
            spacing="2",
            align_items="center",
        ),
        background="#EFF6FF",
        border="1px solid #BFDBFE",
        border_radius="8px",
        padding="0.75em 1em",
        width="100%",
        margin_top="1em",
    )




def _results_analysis_test_selector() -> rx.Component:
    """Shared test selector card placed immediately before Performance Analysis.

    Applies to both Individual Candidate and All Candidates views.
    Drives results_selected_analysis_test which the Performance Analysis tabs read.
    """
    return rx.box(
        rx.hstack(
            rx.hstack(
                rx.icon("flask-conical", size=16, color=COLORS["primary"]),
                rx.text(
                    "Test",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
            ),
            rx.text(
                "Select a test to analyse",
                font_family=FONT_BODY,
                size="2",
                color=COLORS["slate"],
            ),
            rx.select(
                FacilitatorState.results_all_tests_headers,
                value=FacilitatorState.results_selected_analysis_test,
                on_change=FacilitatorState.set_results_selected_analysis_test,
                placeholder="Select a test…",
                size="2",
                variant="surface",
                min_width="220px",
            ),
            rx.spacer(),
            spacing="3",
            align_items="center",
            width="100%",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="0.85em 1.2em",
        width="100%",
    )


def results_performance_analysis_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            # Top Header Row
            rx.hstack(
                rx.hstack(
                    rx.icon("bar-chart-2", size=20, color=COLORS["primary"]),
                    rx.text(
                        "Performance Analysis",
                        font_family=FONT_BODY,
                        size="4",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="center",
                ),
                rx.spacer(),
                rx.hstack(
                    rx.icon("circle-help", size=14, color=COLORS["slate"]),
                    rx.text(
                        "All scores are in percentage (%)",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                    ),
                    spacing="1",
                    align_items="center",
                ),
                width="100%",
                align_items="center",
                padding_bottom="1em",
            ),

            # Dimension Tab Pills (no Test-wise; moved to shared selector above)
            rx.hstack(
                results_dimension_tab_pill("co", "CO"),
                results_dimension_tab_pill("lo", "LO"),
                results_dimension_tab_pill("knowledge_type", "Knowledge Type"),
                results_dimension_tab_pill("domain", "Domain"),
                results_dimension_tab_pill("rbt_level", "RBT Level"),
                results_dimension_tab_pill("question_wise", "Question-wise"),
                spacing="2",
                width="100%",
                padding_bottom="1.4em",
                wrap="wrap",
            ),

            # Tab Content: switches according to selected tab
            rx.cond(
                FacilitatorState.results_active_dimension_tab == "question_wise",
                _results_question_analysis_section(),
                rx.vstack(
                    rx.text(
                        FacilitatorState.results_chart_main_title,
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                        letter_spacing="0.02em",
                        padding_bottom="1.2em",
                    ),
                    results_vertical_bar_chart(),
                    results_dimension_info_banner(),
                    spacing="0",
                    width="100%",
                    align_items="stretch",
                ),
            ),

            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.6em",
        width="100%",
    )


def results_candidate_summary_table_row(cand: dict) -> rx.Component:
    return rx.table.row(
        rx.table.cell(
            rx.badge(
                f"#{cand['rank']}",
                color_scheme="indigo",
                variant="solid",
                size="1",
            ),
        ),
        rx.table.cell(
            rx.vstack(
                rx.text(cand["name"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                rx.text(cand["emp_id"], font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                spacing="0",
                align_items="start",
            ),
        ),
        rx.table.cell(
            rx.hstack(
                rx.text(
                    cand["overall_score"].to_string(), "%",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                    min_width="42px",
                ),
                rx.box(
                    rx.box(
                        width=f"{cand['overall_score']}%",
                        height="100%",
                        background="#4F46E5",
                        border_radius="4px",
                    ),
                    width="96px",
                    height="8px",
                    background="#EEF2FF",
                    border_radius="4px",
                    overflow="hidden",
                ),
                spacing="2",
                align_items="center",
            ),
        ),
        rx.table.cell(
            rx.hstack(
                rx.text(
                    cand["final_test_score"].to_string(), "%",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                    min_width="42px",
                ),
                rx.box(
                    rx.box(
                        width=f"{cand['final_test_score']}%",
                        height="100%",
                        background="#059669",
                        border_radius="4px",
                    ),
                    width="96px",
                    height="8px",
                    background="#ECFDF3",
                    border_radius="4px",
                    overflow="hidden",
                ),
                spacing="2",
                align_items="center",
            ),
        ),
        rx.table.cell(
            rx.badge(cand["result"], color_scheme="green", variant="soft", size="1"),
        ),
    )


def results_candidate_summary_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon("user", size=18, color=COLORS["primary"]),
                rx.text(
                    "Candidate Summary",
                    font_family=FONT_BODY,
                    size="3",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
                padding_bottom="0.8em",
            ),
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell(
                            rx.text("Rank", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                            width="65px",
                        ),
                        rx.table.column_header_cell(
                            rx.text("Candidate", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Overall Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Final Test Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                        ),
                        rx.table.column_header_cell(
                            rx.text("Result", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                            width="90px",
                        ),
                    ),
                ),
                rx.table.body(
                    rx.foreach(
                        FacilitatorState.results_candidate_summary_rows,
                        lambda cand: results_candidate_summary_table_row(cand),
                    ),
                ),
                width="100%",
            ),
            rx.center(
                rx.text(
                    "View All Candidates →",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["primary"],
                    cursor="pointer",
                    padding_top="1em",
                    _hover={"text_decoration": "underline"},
                ),
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.5em",
        width="65%",
    )


def results_candidate_test_breakdown_card() -> rx.Component:
    """Card displaying individual candidate test score breakdown with weightages."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon("layers", size=18, color=COLORS["primary"]),
                rx.text(
                    "Test Score Breakdown & Weightage",
                    font_family=FONT_BODY,
                    size="3",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.spacer(),
                rx.badge(
                    FacilitatorState.results_selected_candidate,
                    color_scheme="indigo",
                    variant="soft",
                    size="1",
                ),
                spacing="2",
                align_items="center",
                width="100%",
                padding_bottom="0.8em",
            ),
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell(rx.text("Test Name", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                        rx.table.column_header_cell(rx.text("Type", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                        rx.table.column_header_cell(rx.text("Marks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                        rx.table.column_header_cell(rx.text("Normalized Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                        rx.table.column_header_cell(rx.text("Weightage", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                        rx.table.column_header_cell(rx.text("Weighted Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"])),
                    ),
                ),
                rx.table.body(
                    rx.foreach(
                        FacilitatorState.results_test_breakdown,
                        lambda row: rx.table.row(
                            rx.table.cell(rx.text(row["name"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"])),
                            rx.table.cell(
                                rx.badge(
                                    rx.cond(row["is_final"], "Summative", "Formative"),
                                    color_scheme=rx.cond(row["is_final"], "purple", "blue"),
                                    variant="soft",
                                    size="1",
                                )
                            ),
                            rx.table.cell(rx.text(row["marks_str"], font_family=FONT_BODY, size="2", color=COLORS["slate"])),
                            rx.table.cell(
                                rx.box(
                                    rx.text(row["norm_score_str"], font_family=FONT_BODY, size="2", weight="bold", color="#059669"),
                                    background="#ECFDF3",
                                    border_radius="6px",
                                    padding="0.2em 0.6em",
                                    display="inline-flex",
                                )
                            ),
                            rx.table.cell(rx.text(row["weightage_str"], font_family=FONT_BODY, size="2", color=COLORS["ink"])),
                            rx.table.cell(
                                rx.box(
                                    rx.text(row["weighted_score_str"], font_family=FONT_BODY, size="2", weight="bold", color="#6C3FF4"),
                                    background="#F4F3FF",
                                    border_radius="6px",
                                    padding="0.2em 0.6em",
                                    display="inline-flex",
                                )
                            ),
                        ),
                    ),
                    # Overall total row
                    rx.table.row(
                        rx.table.cell(
                            rx.text("Overall Assessment Score", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                            col_span=3,
                        ),
                        rx.table.cell(
                            rx.text(FacilitatorState.results_overall_score_pct_str, font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        ),
                        rx.table.cell(
                            rx.text(FacilitatorState.current_assessment_total_weightage_str, font_family=FONT_BODY, size="2", weight="bold", color="#6C3FF4"),
                        ),
                        rx.table.cell(
                            rx.text(FacilitatorState.results_overall_score_val, font_family=FONT_BODY, size="2", weight="bold", color="#6C3FF4"),
                        ),
                        background="#F9FAFB",
                    ),
                ),
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.5em",
        width="65%",
    )


def results_how_to_read_card() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.text(
                "How to Read This Dashboard",
                font_family=FONT_BODY,
                size="3",
                weight="bold",
                color=COLORS["ink"],
                padding_bottom="0.8em",
            ),
            # 6 Guidelines with distinct colored icons matching reference image
            rx.vstack(
                rx.hstack(
                    rx.box(
                        rx.icon("bar-chart-2", size=15, color="#4F46E5"),
                        background="#EEF2FF",
                        padding="0.4em",
                        border_radius="6px",
                    ),
                    rx.text(
                        rx.text.strong("Overall: "),
                        "Shows performance across all assessments/tests.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="start",
                ),
                rx.hstack(
                    rx.box(
                        rx.icon("target", size=15, color="#059669"),
                        background="#ECFDF3",
                        padding="0.4em",
                        border_radius="6px",
                    ),
                    rx.text(
                        rx.text.strong("CO: "),
                        "Performance against Course Outcomes.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="start",
                ),
                rx.hstack(
                    rx.box(
                        rx.icon("graduation-cap", size=15, color="#D97706"),
                        background="#FFFAEB",
                        padding="0.4em",
                        border_radius="6px",
                    ),
                    rx.text(
                        rx.text.strong("LO: "),
                        "Performance against Learning Outcomes.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="start",
                ),
                rx.hstack(
                    rx.box(
                        rx.icon("book-open", size=15, color="#2563EB"),
                        background="#EFF8FF",
                        padding="0.4em",
                        border_radius="6px",
                    ),
                    rx.text(
                        rx.text.strong("Knowledge Type: "),
                        "Conceptual, Procedural and Application based performance.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="start",
                ),
                rx.hstack(
                    rx.box(
                        rx.icon("building-2", size=15, color="#0D9488"),
                        background="#F0FDFA",
                        padding="0.4em",
                        border_radius="6px",
                    ),
                    rx.text(
                        rx.text.strong("Domain: "),
                        "Performance across knowledge domains.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="start",
                ),
                rx.hstack(
                    rx.box(
                        rx.icon("brain", size=15, color="#6366F1"),
                        background="#EEF2FF",
                        padding="0.4em",
                        border_radius="6px",
                    ),
                    rx.text(
                        rx.text.strong("RBT Level: "),
                        "Performance based on Revised Bloom's Taxonomy.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="start",
                ),
                spacing="3",
                width="100%",
            ),
            rx.text(
                "Pass Mark is 50%. Scores at or above 50% are considered Passed.",
                font_family=FONT_BODY,
                size="1",
                color=COLORS["slate"],
                padding_top="1em",
                border_top=f"1px solid {COLORS['line']}",
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.5em",
        width="35%",
    )


# ──────────────────────────────────────────────────────────────────────────────
# Weightage Tab Components
# ──────────────────────────────────────────────────────────────────────────────

def _weightage_row(test: dict) -> rx.Component:
    """A single test row in the weightage table."""
    return rx.table.row(
        # 1. Test Name
        rx.table.cell(
            rx.text(test["name"], font_family=FONT_BODY, size="2", color=COLORS["ink"], font_weight="500"),
        ),
        # 2. Test Type
        rx.table.cell(
            rx.badge(
                rx.cond(test["is_final"], "Summative", "Formative"),
                color_scheme=rx.cond(test["is_final"], "purple", "blue"),
                variant="soft",
                size="1",
            ),
        ),
        # 3. Test Date
        rx.table.cell(
            rx.text(
                rx.cond(test["date"] != "", test["date"], "—"),
                font_family=FONT_BODY,
                size="2",
                color=COLORS["slate"],
            ),
        ),
        # 4. Weightage (%)
        rx.table.cell(
            rx.hstack(
                locked_control(rx.input(
                    placeholder="0",
                    value=test["weightage"],
                    on_change=lambda v: FacilitatorState.set_weightage_input(test["name"], v),
                    disabled=test["is_locked"],
                    type="number",
                    min="0",
                    max="100",
                    width="72px",
                    font_family=FONT_BODY,
                    size="2",
                    text_align="right",
                    background="white",
                    border=f"1px solid {COLORS['line']}",
                    border_radius="6px",
                ), test['is_locked']),
                rx.text("%", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
                spacing="1",
                align_items="center",
            ),
        ),
        # 5. Pass Percentage (%)
        rx.table.cell(
            rx.hstack(
                locked_control(rx.input(
                    placeholder="50",
                    value=test["pass_percentage"],
                    on_change=lambda v: FacilitatorState.set_pass_percentage_input(test["name"], v),
                    disabled=test["is_locked"],
                    type="number",
                    min="0",
                    max="100",
                    width="72px",
                    font_family=FONT_BODY,
                    size="2",
                    text_align="right",
                    background="white",
                    border=f"1px solid {COLORS['line']}",
                    border_radius="6px",
                ), test['is_locked']),
                rx.text("%", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
                spacing="1",
                align_items="center",
            ),
        ),
        _hover={"background": "#F8F9FF"},
    )


def weightage_tab() -> rx.Component:
    """Test Weightage Configuration tab matching reference UI."""
    return rx.vstack(
        rx.box(
            rx.vstack(
                # ── Card header ─────────────────────────────────────────
                rx.hstack(
                    rx.box(
                        rx.icon("sliders-horizontal", size=18, color="#6C3FF4"),
                        background="#EDE9FE",
                        padding="0.5em",
                        border_radius="8px",
                        flex_shrink="0",
                    ),
                    rx.vstack(
                        rx.text(
                            "Test Weightage & Pass Percentage Configuration",
                            font_family=FONT_DISPLAY,
                            size="4",
                            font_weight="700",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            "Set the weightage and pass percentage for each test in this assessment. Total weightage must equal 100%.",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                ),
                # ── Tests table ─────────────────────────────────────────
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell(
                                rx.text("Test Name", size="1", font_family=FONT_BODY, color=COLORS["slate"], font_weight="600"),
                            ),
                            rx.table.column_header_cell(
                                rx.text("Test Type", size="1", font_family=FONT_BODY, color=COLORS["slate"], font_weight="600"),
                            ),
                            rx.table.column_header_cell(
                                rx.text("Test Date", size="1", font_family=FONT_BODY, color=COLORS["slate"], font_weight="600"),
                            ),
                            rx.table.column_header_cell(
                                rx.text("Weightage (%)", size="1", font_family=FONT_BODY, color=COLORS["slate"], font_weight="600"),
                            ),
                            rx.table.column_header_cell(
                                rx.text("Pass Percentage (%)", size="1", font_family=FONT_BODY, color=COLORS["slate"], font_weight="600"),
                            ),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(FacilitatorState.current_assessment_weightage_items, _weightage_row),
                        # Total row
                        rx.table.row(
                            rx.table.cell(
                                rx.text("Total Weightage", font_family=FONT_BODY, size="2", font_weight="700", color=COLORS["ink"]),
                                col_span=3,
                            ),
                            rx.table.cell(
                                rx.text(
                                    FacilitatorState.current_assessment_total_weightage_str,
                                    font_family=FONT_BODY,
                                    size="2",
                                    font_weight="800",
                                    color="#6C3FF4",
                                ),
                            ),
                            rx.table.cell(
                                rx.text("—", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
                            ),
                            background="#F9FAFB",
                        ),
                    ),
                    width="100%",
                    variant="surface",
                    size="2",
                ),
                # ── Info banner ─────────────────────────────────────────
                rx.hstack(
                    rx.icon("info", size=16, color="#6C3FF4"),
                    rx.vstack(
                        rx.text(
                            "Total weightage must be exactly 100% to proceed.",
                            font_family=FONT_BODY,
                            size="2",
                            color="#344054",
                            weight="medium",
                        ),
                        rx.text(
                            "Tests that are not yet evaluated will be included in the calculation once evaluation is completed.",
                            font_family=FONT_BODY,
                            size="1",
                            color="#667085",
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    spacing="2",
                    align_items="start",
                    padding="0.8em 1em",
                    background="#F8F9FC",
                    border="1px solid #E4E7EC",
                    border_radius="8px",
                    width="100%",
                ),
                # ── Save button ─────────────────────────────────────────
                rx.hstack(
                    rx.spacer(),
                    locked_control(rx.button(
                        rx.icon("bookmark", size=14),
                        "Save Weightage & Pass %",
                        on_click=FacilitatorState.save_weightage,
                        disabled=FacilitatorState.all_current_tests_locked,
                        background="#6C3FF4",
                        color="white",
                        size="2",
                        font_family=FONT_BODY,
                        border_radius="8px",
                        _hover={"background": "#5B35CC"},
                        cursor="pointer",
                    ), FacilitatorState.all_current_tests_locked),
                    width="100%",
                ),
                spacing="4",
                width="100%",
            ),
            background="white",
            border=f"1px solid {COLORS['line']}",
            border_radius="12px",
            padding="1.5em",
            width="100%",
        ),
        spacing="4",
        width="100%",
        align_items="stretch",
    )



# ── Results Tab: Mini Category Bar Chart ──────────────────────────────────────

def _mini_bar_item(item: dict) -> rx.Component:
    """One bar in a mini category vertical bar chart."""
    return rx.vstack(
        # Score label above bar
        rx.text(
            item["score"].to_string(), "%",
            font_family=FONT_BODY,
            size="1",
            weight="bold",
            color=rx.cond(item["score"].to(float) >= 50, "#059669", "#DC2626"),
            text_align="center",
        ),
        # Bar
        rx.box(
            rx.box(
                position="absolute",
                bottom="0",
                left="0",
                right="0",
                style={"height": item["score"].to_string() + "%"},
                background=rx.cond(
                    item["score"].to(float) >= 80,
                    "linear-gradient(180deg, #6366F1 0%, #818CF8 100%)",
                    rx.cond(
                        item["score"].to(float) >= 50,
                        "linear-gradient(180deg, #3B82F6 0%, #60A5FA 100%)",
                        "linear-gradient(180deg, #EF4444 0%, #F87171 100%)",
                    ),
                ),
                border_radius="4px 4px 0 0",
                transition="height 0.4s ease",
            ),
            # 50% pass line
            rx.box(
                position="absolute",
                left="0",
                right="0",
                bottom="50%",
                border_top="1.5px dashed #EF4444",
                z_index="3",
            ),
            position="relative",
            width="28px",
            height="80px",
            background="#F1F5F9",
            border_radius="4px 4px 0 0",
            overflow="visible",
        ),
        # X label
        rx.text(
            item["name"],
            font_family=FONT_BODY,
            size="1",
            color=COLORS["slate"],
            text_align="center",
            max_width="48px",
            overflow="hidden",
            text_overflow="ellipsis",
            white_space="nowrap",
        ),
        spacing="1",
        align_items="center",
    )


def _mini_category_chart(title: str, items, icon_name: str, icon_color: str, icon_bg: str) -> rx.Component:
    """Mini vertical bar chart card for CO / LO / Knowledge Type / Domain / RBT Level."""
    return rx.box(
        rx.vstack(
            # Header
            rx.hstack(
                rx.box(
                    rx.icon(icon_name, size=14, color=icon_color),
                    background=icon_bg,
                    padding="0.35em",
                    border_radius="6px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.text(
                    title,
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
                padding_bottom="0.8em",
            ),
            # Bars — always rendered via foreach; shows empty state when list is empty
            rx.hstack(
                rx.foreach(items, _mini_bar_item),
                spacing="3",
                align_items="end",
                justify_content="center",
                padding_top="0.4em",
                min_height="100px",
                width="100%",
                overflow_x="auto",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.2em",
        flex="1",
        min_width="0",
    )


def _results_perf_summary_card() -> rx.Component:
    """Performance Summary card: Total Questions / Marks Obtained / Normalized Score / Status."""
    data = FacilitatorState.results_performance_summary
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.box(
                    rx.icon("clipboard-check", size=14, color="#4F46E5"),
                    background="#EEF2FF",
                    padding="0.35em",
                    border_radius="6px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.text(
                    "Performance Summary",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
                padding_bottom="0.8em",
            ),
            # Stat grid
            rx.grid(
                # Stat 1
                rx.vstack(
                    rx.text("Total Questions", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(data["total_questions"], font_family=FONT_DISPLAY, size="6", weight="bold", color=COLORS["ink"]),
                    spacing="0",
                    align_items="center",
                    padding="0.8em",
                    background="#F8FAFC",
                    border_radius="8px",
                ),
                # Stat 2
                rx.vstack(
                    rx.text("Marks Obtained", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(data["marks_str"], font_family=FONT_DISPLAY, size="5", weight="bold", color="#4F46E5"),
                    spacing="0",
                    align_items="center",
                    padding="0.8em",
                    background="#F8FAFC",
                    border_radius="8px",
                ),
                # Stat 3
                rx.vstack(
                    rx.text("Normalized Score", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(data["normalized_str"], font_family=FONT_DISPLAY, size="6", weight="bold", color="#059669"),
                    spacing="0",
                    align_items="center",
                    padding="0.8em",
                    background="#ECFDF5",
                    border_radius="8px",
                ),
                # Stat 4
                rx.vstack(
                    rx.text("Status", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.badge(
                        data["status"],
                        color_scheme=rx.cond(data["status"] == "Passed", "green", "red"),
                        variant="soft",
                        size="2",
                    ),
                    spacing="1",
                    align_items="center",
                    padding="0.8em",
                    background="#F8FAFC",
                    border_radius="8px",
                ),
                columns=rx.breakpoints(initial="1", sm="1", md="2", lg="2"),
                spacing="2",
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.2em",
        flex="1",
        min_width="0",
    )


def _results_individual_question_eval_row(q: dict) -> rx.Component:
    """One row in the Individual Question-wise Evaluation table with actual Evaluation Justification."""
    return rx.table.row(
        rx.table.cell(
            rx.text(
                q["q_display"],
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
                text_align="center",
            ),
            text_align="center",
            width="70px",
        ),
        rx.table.cell(
            rx.text(
                q["question"],
                font_family=FONT_BODY,
                size="2",
                color=COLORS["ink"],
                white_space="normal",
                word_break="break-word",
            ),
            min_width="200px",
        ),
        rx.table.cell(
            rx.text(
                q["marks_obtained"],
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
                text_align="center",
            ),
            text_align="center",
            width="120px",
        ),
        rx.table.cell(
            rx.text(
                q["max_marks"],
                font_family=FONT_BODY,
                size="2",
                color=COLORS["slate"],
                text_align="center",
            ),
            text_align="center",
            width="90px",
        ),
        rx.table.cell(
            rx.text(
                q["score_pct"],
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=rx.cond(
                    q["score_pct_num"].to(float) >= FacilitatorState.results_pass_percentage,
                    "#059669",
                    "#DC2626",
                ),
                text_align="center",
            ),
            text_align="center",
            width="95px",
        ),
        rx.table.cell(
            rx.text(
                q["justification"],
                font_family=FONT_BODY,
                size="2",
                color=COLORS["ink"],
                white_space="normal",
                word_break="break-word",
                line_height="1.5",
            ),
            min_width="260px",
        ),
        _hover={"background": "#F8FAFC"},
    )


def _results_cohort_question_summary_row(q: dict) -> rx.Component:
    """One row in the All Candidates Cohort Question-wise summary table (no individual justification)."""
    return rx.table.row(
        rx.table.cell(
            rx.text(
                q["q_display"],
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
                text_align="center",
            ),
            text_align="center",
            width="70px",
        ),
        rx.table.cell(
            rx.text(
                q["question"],
                font_family=FONT_BODY,
                size="2",
                color=COLORS["ink"],
                white_space="normal",
                word_break="break-word",
            ),
            min_width="220px",
        ),
        rx.table.cell(
            rx.text(
                q["marks_obtained"],
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
                text_align="center",
            ),
            text_align="center",
            width="130px",
        ),
        rx.table.cell(
            rx.text(
                q["max_marks"],
                font_family=FONT_BODY,
                size="2",
                color=COLORS["slate"],
                text_align="center",
            ),
            text_align="center",
            width="100px",
        ),
        rx.table.cell(
            rx.text(
                q["score_pct"],
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=rx.cond(
                    q["score_pct_num"].to(float) >= FacilitatorState.results_pass_percentage,
                    "#059669",
                    "#DC2626",
                ),
                text_align="center",
            ),
            text_align="center",
            width="110px",
        ),
        rx.table.cell(
            rx.center(
                rx.box(
                    rx.text(
                        q["remarks"],
                        font_family=FONT_BODY,
                        size="1",
                        weight="bold",
                        color=q["r_color"],
                    ),
                    background=q["r_bg"],
                    border_radius="6px",
                    padding="0.2em 0.6em",
                    display="inline-flex",
                ),
                width="100%",
            ),
            text_align="center",
            width="120px",
        ),
        _hover={"background": "#F8FAFC"},
    )


def _results_qwise_bar_item(q: dict) -> rx.Component:
    """One vertical bar for question-wise score distribution chart."""
    return rx.box(
        # Score percentage above bar
        rx.text(
            q["score_pct"],
            font_family=FONT_BODY,
            size="1",
            weight="bold",
            color=rx.cond(
                q["score_pct_num"].to(float) >= FacilitatorState.results_pass_percentage,
                "#059669",
                "#DC2626",
            ),
            position="absolute",
            bottom=f"calc({q['score_pct_num']}% + 4px)",
            left="50%",
            transform="translateX(-50%)",
            white_space="nowrap",
            text_align="center",
            z_index="4",
        ),
        # Vertical bar itself anchored to baseline
        rx.box(
            position="absolute",
            bottom="0",
            left="50%",
            transform="translateX(-50%)",
            width="60%",
            max_width="42px",
            min_width="14px",
            style={"height": q["score_pct"]},
            background=rx.cond(
                q["score_pct_num"].to(float) >= FacilitatorState.results_pass_percentage,
                "#5B5BD6",
                "#EF4444",
            ),
            border_radius="4px 4px 0 0",
            transition="height 0.3s ease",
            z_index="2",
        ),
        # Q label beneath baseline
        rx.text(
            q["q_display"],
            font_family=FONT_BODY,
            size="1",
            weight="bold",
            color=COLORS["slate"],
            position="absolute",
            top="100%",
            left="50%",
            transform="translateX(-50%)",
            padding_top="6px",
            white_space="nowrap",
            text_align="center",
        ),
        position="relative",
        flex="1",
        min_width="24px",
        max_width="56px",
        height="130px",
    )


def _results_question_analysis_section() -> rx.Component:
    """Question-wise Analysis view: Score Distribution bar chart + Question table."""
    return rx.vstack(
        # Header Row
        rx.hstack(
            rx.text(
                FacilitatorState.results_chart_title,
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
                letter_spacing="0.02em",
            ),
            rx.spacer(),
            rx.text(
                "Score (%) = Marks Obtained / Max Marks × 100",
                font_family=FONT_BODY,
                size="1",
                color=COLORS["slate"],
            ),
            width="100%",
            align_items="center",
            padding_bottom="1.2em",
        ),

        # No data state
        rx.cond(
            FacilitatorState.results_question_analysis_items.length() == 0,
            rx.center(
                rx.vstack(
                    rx.icon("list-x", size=28, color=COLORS["placeholder"]),
                    rx.text(
                        "Select a specific candidate and test to view question-wise analysis.",
                        font_family=FONT_BODY,
                        size="2",
                        color=COLORS["placeholder"],
                        text_align="center",
                    ),
                    align_items="center",
                    spacing="2",
                    padding="2em",
                ),
                width="100%",
            ),

            # Content: 1. Bar chart, 2. Table
            rx.vstack(
                # 1. Score Distribution Bar Chart Card
                rx.box(
                    rx.vstack(
                        rx.hstack(
                            rx.hstack(
                                rx.icon("bar-chart-2", size=15, color=COLORS["primary"]),
                                rx.text(
                                    "Score Distribution",
                                    font_family=FONT_BODY,
                                    size="2",
                                    weight="bold",
                                    color=COLORS["ink"],
                                ),
                                spacing="2",
                                align_items="center",
                            ),
                            rx.spacer(),
                            rx.hstack(
                                rx.box(width="16px", height="2px", background="#EF4444", border_radius="2px"),
                                rx.text(
                                    FacilitatorState.results_pass_percentage_str + " Pass Mark",
                                    font_family=FONT_BODY,
                                    size="1",
                                    weight="medium",
                                    color="#DC2626",
                                ),
                                spacing="2",
                                align_items="center",
                            ),
                            width="100%",
                            align_items="center",
                            padding_bottom="0.8em",
                        ),

                        # Chart Canvas with Y-axis
                        rx.hstack(
                            # Y-Axis Ticks
                            rx.vstack(
                                rx.text("100%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                                rx.text("50%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                                rx.text("0%", font_family=FONT_BODY, size="1", color="#94A3B8"),
                                style={"justify_content": "space-between"},
                                height="130px",
                                align_items="end",
                                padding_right="0.5em",
                                flex_direction="column",
                                display="flex",
                            ),
                            # Canvas Box
                            rx.box(
                                # Horizontal Gridlines
                                rx.box(position="absolute", left="0", right="0", top="0%", border_top="1px dashed #E2E8F0", z_index="1"),
                                rx.box(position="absolute", left="0", right="0", top="50%", border_top="1px dashed #E2E8F0", z_index="1"),
                                rx.box(position="absolute", left="0", right="0", bottom="0", border_top="1px solid #CBD5E1", z_index="1"),

                                # Dynamic Pass Mark line across chart
                                rx.box(
                                    position="absolute",
                                    left="0",
                                    right="0",
                                    top=FacilitatorState.results_pass_line_top,
                                    border_top="1.5px dashed #EF4444",
                                    z_index="2",
                                ),

                                # Bars row
                                rx.hstack(
                                    rx.foreach(
                                        FacilitatorState.results_question_analysis_items,
                                        _results_qwise_bar_item,
                                    ),
                                    style={"justify_content": "space-evenly"},
                                    align_items="end",
                                    height="130px",
                                    width="100%",
                                    z_index="4",
                                    position="relative",
                                    padding_x="0.8em",
                                ),

                                position="relative",
                                height="130px",
                                flex="1",
                                min_width="0",
                                border_left="1px solid #CBD5E1",
                                border_bottom="1px solid #CBD5E1",
                                margin_bottom="26px",
                            ),
                            spacing="1",
                            align_items="start",
                            width="100%",
                        ),

                        spacing="0",
                        width="100%",
                        align_items="stretch",
                    ),
                    background="#F8FAFC",
                    border=f"1px solid {COLORS['line']}",
                    border_radius="10px",
                    padding="1.2em",
                    width="100%",
                    margin_bottom=rx.cond(FacilitatorState.results_view_mode == "individual", "1.4em", "0em"),
                ),

                # 2. Question-wise Details Table: Shown only for Individual Candidate
                rx.cond(
                    FacilitatorState.results_view_mode == "individual",
                    rx.box(
                        rx.table.root(
                            rx.table.header(
                                rx.table.row(
                                    rx.table.column_header_cell(
                                        rx.text("Q. No.", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"], text_align="center"),
                                        width="70px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Question", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                        min_width="200px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Candidate Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"], text_align="center"),
                                        width="120px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Max Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"], text_align="center"),
                                        width="90px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Score (%)", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"], text_align="center"),
                                        width="95px",
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Evaluation Justification", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                        min_width="260px",
                                    ),
                                ),
                            ),
                            rx.table.body(
                                rx.foreach(
                                    FacilitatorState.results_question_analysis_items,
                                    _results_individual_question_eval_row,
                                ),
                            ),
                            width="100%",
                            variant="surface",
                        ),
                        border=f"1px solid {COLORS['line']}",
                        border_radius="10px",
                        overflow="hidden",
                        width="100%",
                    ),
                    rx.fragment(),
                ),

                spacing="0",
                width="100%",
                align_items="stretch",
            ),
        ),

        spacing="0",
        width="100%",
        align_items="stretch",
    )


# ──────────────────────────────────────────────────────────────────────────────
# Redesigned Facilitator Results Page Components (Individual & All Candidates)
# ──────────────────────────────────────────────────────────────────────────────

def _results_top_header() -> rx.Component:
    """Results page header with title, assessment name, and Download PDF button."""
    return rx.hstack(
        rx.hstack(
            rx.box(
                rx.icon("bar-chart-2", size=18, color=COLORS["primary"]),
                background=COLORS["primary_soft"],
                padding="0.45em",
                border_radius="8px",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.vstack(
                rx.text(
                    "Results",
                    font_family=FONT_DISPLAY,
                    size="6",
                    weight="bold",
                    color=COLORS["ink"],
                    line_height="1.1",
                ),
                rx.text(
                    FacilitatorState.selected_assessment_name,
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                spacing="0",
                align_items="start",
            ),
            spacing="3",
            align_items="center",
        ),
        rx.spacer(),
        rx.button(
            rx.icon("download", size=15),
            "Download PDF",
            size="2",
            background=COLORS["primary"],
            color="white",
            font_family=FONT_BODY,
            weight="medium",
            border_radius="8px",
            cursor="pointer",
            padding_x="1.2em",
            _hover={"background": COLORS["primary_hover"]},
            on_click=FacilitatorState.open_download_pdf_modal,
        ),
        width="100%",
        align_items="center",
        padding_bottom="0.5em",
    )


def _results_control_bar() -> rx.Component:
    """Toggle switch between Individual Candidate and All Candidates, plus Candidate filter."""
    is_ind = (FacilitatorState.results_view_mode == "individual")
    return rx.box(
        rx.hstack(
            # Mode toggle pill buttons
            rx.hstack(
                rx.box(
                    rx.text(
                        "Individual Candidate",
                        font_family=FONT_BODY,
                        size="2",
                        weight=rx.cond(is_ind, "bold", "medium"),
                        color=rx.cond(is_ind, COLORS["primary"], COLORS["slate"]),
                    ),
                    padding="0.45em 1.2em",
                    border_radius="8px",
                    cursor="pointer",
                    background=rx.cond(is_ind, "white", "transparent"),
                    box_shadow=rx.cond(is_ind, "0 1px 3px rgba(0,0,0,0.08)", "none"),
                    on_click=FacilitatorState.set_results_view_mode("individual"),
                    transition="all 0.15s ease",
                ),
                rx.box(
                    rx.text(
                        "All Candidates",
                        font_family=FONT_BODY,
                        size="2",
                        weight=rx.cond(~is_ind, "bold", "medium"),
                        color=rx.cond(~is_ind, COLORS["primary"], COLORS["slate"]),
                    ),
                    padding="0.45em 1.2em",
                    border_radius="8px",
                    cursor="pointer",
                    background=rx.cond(~is_ind, "white", "transparent"),
                    box_shadow=rx.cond(~is_ind, "0 1px 3px rgba(0,0,0,0.08)", "none"),
                    on_click=FacilitatorState.set_results_view_mode("all"),
                    transition="all 0.15s ease",
                ),
                background="#F1F5F9",
                border_radius="10px",
                padding="3px",
                spacing="1",
                align_items="center",
            ),

            rx.spacer(),

            # Candidate selector — only shown in Individual mode
            rx.cond(
                is_ind,
                rx.hstack(
                    rx.text(
                        "Candidate:",
                        font_family=FONT_BODY,
                        size="2",
                        weight="medium",
                        color=COLORS["ink"],
                    ),
                    rx.select(
                        FacilitatorState.results_candidate_options,
                        value=FacilitatorState.results_selected_candidate,
                        on_change=FacilitatorState.set_results_selected_candidate,
                        size="2",
                        variant="surface",
                        min_width="220px",
                    ),
                    spacing="2",
                    align_items="center",
                ),
            ),

            spacing="4",
            align_items="center",
            width="100%",
            wrap="wrap",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="0.9em 1.2em",
        width="100%",
    )


# ── Individual View Components ──────────────────────────────────────────────

def _results_individual_scores_row() -> rx.Component:
    """Dynamic test cards + Overall Assessment Score card for selected candidate."""
    overall = FacilitatorState.results_individual_overall_card
    return rx.box(
        rx.hstack(
            # Dynamic individual test cards
            rx.foreach(
                FacilitatorState.results_individual_test_cards,
                lambda c: rx.box(
                    rx.vstack(
                        rx.text(
                            c["name"],
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.hstack(
                            rx.text(
                                c["score_str"],
                                font_family=FONT_DISPLAY,
                                size="8",
                                weight="bold",
                                color=rx.cond(c["is_fail"], "#DC2626", COLORS["ink"]),
                                line_height="1",
                            ),
                            rx.spacer(),
                            rx.box(
                                rx.icon("file-text", size=18, color=COLORS["primary"]),
                                background=COLORS["primary_soft"],
                                padding="0.45em",
                                border_radius="8px",
                                display="flex",
                                align_items="center",
                                justify_content="center",
                            ),
                            width="100%",
                            align_items="center",
                            margin_y="0.3em",
                        ),
                        rx.text(
                            c["weightage_str"],
                            font_family=FONT_BODY,
                            size="1",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                        align_items="start",
                        width="100%",
                    ),
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['line']}",
                    border_radius="12px",
                    padding="1.2em 1.4em",
                    flex="1",
                    min_width="160px",
                ),
            ),

            # Overall Assessment Score card with trophy
            rx.box(
                rx.vstack(
                    rx.text(
                        "Overall Assessment Score",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.vstack(
                            rx.text(
                                overall["score_str"],
                                font_family=FONT_DISPLAY,
                                size="8",
                                weight="bold",
                                color=rx.cond(overall["is_passed"], "#059669", "#DC2626"),
                                line_height="1",
                            ),
                            rx.badge(
                                overall["status_str"],
                                color_scheme=rx.cond(overall["is_passed"], "green", "red"),
                                variant="soft",
                                size="1",
                                border_radius="6px",
                            ),
                            spacing="1",
                            align_items="start",
                        ),
                        rx.spacer(),
                        rx.box(
                            rx.icon("trophy", size=22, color="#D97706"),
                            background="#FEF3C7",
                            padding="0.55em",
                            border_radius="10px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        width="100%",
                        align_items="center",
                        margin_y="0.2em",
                    ),
                    rx.text(
                        overall["pass_mark_str"],
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                    ),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),
                background=COLORS["surface"],
                border=f"1px solid {COLORS['line']}",
                border_radius="12px",
                padding="1.2em 1.4em",
                flex="1.3",
                min_width="220px",
            ),

            spacing="3",
            width="100%",
            align_items="stretch",
            wrap="wrap",
        ),
        width="100%",
    )


def _results_question_row(q: dict) -> rx.Component:
    """Row for question-wise results table with actual Justification column (no AI mentions)."""
    return rx.table.row(
        rx.table.cell(
            rx.text(q["q_no"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
        ),
        rx.table.cell(
            rx.text(q["marks_obtained"], font_family=FONT_BODY, size="2", color=COLORS["ink"]),
        ),
        rx.table.cell(
            rx.text(q["max_marks"], font_family=FONT_BODY, size="2", color=COLORS["slate"]),
        ),
        rx.table.cell(
            rx.text(q["score_pct"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
        ),
        rx.table.cell(
            rx.text(q["justification"], font_family=FONT_BODY, size="2", color=COLORS["slate"]),
        ),
    )


def _results_individual_question_results_card() -> rx.Component:
    """Question-wise Results table card matching reference screenshot 1."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    "Question-wise Results",
                    font_family=FONT_BODY,
                    size="4",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.spacer(),
                rx.cond(
                    FacilitatorState.results_has_more_questions,
                    rx.text(
                        rx.cond(FacilitatorState.show_all_questions, "Show less questions ↑", "View all questions →"),
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["primary"],
                        cursor="pointer",
                        on_click=FacilitatorState.toggle_show_all_questions,
                        _hover={"text_decoration": "underline"},
                    ),
                ),
                width="100%",
                align_items="center",
                padding_bottom="0.8em",
            ),
            rx.cond(
                FacilitatorState.results_displayed_questions.length() == 0,
                rx.center(
                    rx.text("No question evaluation records available for this candidate and test.", font_family=FONT_BODY, size="2", color=COLORS["placeholder"]),
                    padding="2em",
                    width="100%",
                ),
                rx.table.root(
                    rx.table.header(
                        rx.table.row(
                            rx.table.column_header_cell(
                                rx.text("Q No.", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                width="90px",
                            ),
                            rx.table.column_header_cell(
                                rx.text("Marks Obtained", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                width="140px",
                            ),
                            rx.table.column_header_cell(
                                rx.text("Max Marks", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                width="120px",
                            ),
                            rx.table.column_header_cell(
                                rx.text("Score (Out of 100)", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                width="160px",
                            ),
                            rx.table.column_header_cell(
                                rx.text("Justification", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                            ),
                        ),
                    ),
                    rx.table.body(
                        rx.foreach(
                            FacilitatorState.results_displayed_questions,
                            lambda q: _results_question_row(q),
                        ),
                    ),
                    width="100%",
                    variant="surface",
                ),
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.5em",
        width="100%",
    )


def _results_individual_summary_card() -> rx.Component:
    """Summary 4-card row (Total Tests, Tests >= 60%, Overall Score, Status) at bottom of Individual page."""
    summary = FacilitatorState.results_summary_stat_cards
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.box(
                    rx.icon("layout-grid", size=14, color="white"),
                    background="#6366F1",
                    padding="0.35em",
                    border_radius="6px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.text(
                    "Summary",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                spacing="2",
                align_items="center",
                padding_bottom="0.8em",
            ),
            rx.grid(
                rx.vstack(
                    rx.text("Total Tests", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(summary["total_tests"], font_family=FONT_DISPLAY, size="7", weight="bold", color=COLORS["ink"]),
                    spacing="1",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                rx.vstack(
                    rx.text(summary["pass_label"], font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(summary["passed_tests"], font_family=FONT_DISPLAY, size="7", weight="bold", color=COLORS["ink"]),
                    spacing="1",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                rx.vstack(
                    rx.text("Overall Score", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.text(summary["overall_score"], font_family=FONT_DISPLAY, size="7", weight="bold", color="#059669"),
                    spacing="1",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                rx.vstack(
                    rx.text("Status", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                    rx.badge(
                        summary["status"],
                        color_scheme=rx.cond(summary["is_passed"], "green", "red"),
                        variant="soft",
                        size="3",
                        padding="0.4em 1.2em",
                        border_radius="8px",
                    ),
                    spacing="2",
                    align_items="center",
                    justify_content="center",
                    padding="1.1em 0.8em",
                    background="#F8FAFC",
                    border_radius="10px",
                    width="100%",
                ),
                columns=rx.breakpoints(initial="1", sm="2", md="2", lg="4"),
                spacing="3",
                width="100%",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="12px",
        padding="1.4em",
        width="100%",
    )


# ── All Candidates View Components ──────────────────────────────────────────

def _results_all_average_scores_row() -> rx.Component:
    """Average scores across all candidates for each test + Overall Assessment Score card."""
    overall = FacilitatorState.results_all_overall_avg_card
    return rx.box(
        rx.hstack(
            rx.foreach(
                FacilitatorState.results_all_test_avg_cards,
                lambda c: rx.box(
                    rx.vstack(
                        rx.text(
                            c["name"],
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.hstack(
                            rx.text(
                                c["score_str"],
                                font_family=FONT_DISPLAY,
                                size="8",
                                weight="bold",
                                color=COLORS["ink"],
                                line_height="1",
                            ),
                            rx.spacer(),
                            rx.box(
                                rx.icon("file-text", size=18, color=COLORS["primary"]),
                                background=COLORS["primary_soft"],
                                padding="0.45em",
                                border_radius="8px",
                                display="flex",
                                align_items="center",
                                justify_content="center",
                            ),
                            width="100%",
                            align_items="center",
                            margin_y="0.3em",
                        ),
                        rx.text(
                            c["subtext"],
                            font_family=FONT_BODY,
                            size="1",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                        align_items="start",
                        width="100%",
                    ),
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['line']}",
                    border_radius="12px",
                    padding="1.2em 1.4em",
                    flex="1",
                    min_width="160px",
                ),
            ),

            # Overall average score card
            rx.box(
                rx.vstack(
                    rx.text(
                        "Overall Assessment Score",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.hstack(
                        rx.text(
                            overall["score_str"],
                            font_family=FONT_DISPLAY,
                            size="8",
                            weight="bold",
                            color="#059669",
                            line_height="1",
                        ),
                        rx.spacer(),
                        rx.box(
                            rx.icon("trophy", size=22, color="#D97706"),
                            background="#FEF3C7",
                            padding="0.55em",
                            border_radius="10px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        width="100%",
                        align_items="center",
                        margin_y="0.3em",
                    ),
                    rx.text(
                        overall["subtext"],
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                    ),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),
                background=COLORS["surface"],
                border=f"1px solid {COLORS['line']}",
                border_radius="12px",
                padding="1.2em 1.4em",
                flex="1.3",
                min_width="220px",
            ),

            spacing="3",
            width="100%",
            align_items="stretch",
            wrap="wrap",
        ),
        width="100%",
    )


def _results_all_candidates_table_row(row: dict) -> rx.Component:
    """Row in Candidate Performance table with dynamic test columns and View action."""
    return rx.table.row(
        rx.table.cell(rx.text(row["idx"], font_family=FONT_BODY, size="2", color=COLORS["slate"])),
        rx.table.cell(rx.text(row["cand_id"], font_family=FONT_BODY, size="2", color=COLORS["ink"])),
        rx.table.cell(rx.text(row["cand_name"], font_family=FONT_BODY, size="2", weight="medium", color=COLORS["ink"])),
        # Dynamic test columns
        rx.foreach(
            row["scores"].to(list[dict]),
            lambda s: rx.table.cell(
                rx.text(
                    s["score_str"],
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=rx.cond(s["is_fail"], "#DC2626", COLORS["ink"]),
                ),
            ),
        ),
        rx.table.cell(rx.text(row["overall_score"], font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"])),
        rx.table.cell(
            rx.badge(
                row["status"],
                color_scheme=rx.cond(row["status"] == "Pass", "green", rx.cond(row["status"] == "Fail", "red", "gray")),
                variant="soft",
                size="1",
            ),
        ),
        rx.table.cell(
            rx.button(
                "View",
                on_click=FacilitatorState.view_individual_candidate_results(row["cand_name"], row["cand_id"]),
                size="1",
                variant="outline",
                color=COLORS["primary"],
                border=f"1px solid {COLORS['primary']}",
                font_family=FONT_BODY,
                weight="medium",
                border_radius="6px",
                _hover={"background": COLORS["primary_soft"]},
                cursor="pointer",
            ),
        ),
    )


def _results_all_candidates_table_card() -> rx.Component:
    """Candidate Performance table for All Candidates matching reference screenshot 2."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    "Candidate Performance",
                    font_family=FONT_BODY,
                    size="4",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.spacer(),
                rx.box(
                    rx.hstack(
                        rx.icon("search", size=14, color=COLORS["slate"]),
                        rx.input(
                            placeholder="Search candidates...",
                            value=FacilitatorState.results_search_candidate,
                            on_change=FacilitatorState.set_results_search_candidate,
                            variant="soft",
                            background="transparent",
                            size="1",
                            font_family=FONT_BODY,
                            width="200px",
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    background="#F8FAFC",
                    border=f"1px solid {COLORS['line']}",
                    border_radius="8px",
                    padding="0.3em 0.8em",
                ),
                width="100%",
                align_items="center",
                padding_bottom="0.8em",
            ),
            rx.cond(
                FacilitatorState.results_all_candidates_table_rows.length() == 0,
                rx.center(
                    rx.text("No candidates found.", font_family=FONT_BODY, size="2", color=COLORS["placeholder"]),
                    padding="2em",
                    width="100%",
                ),
                rx.box(
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell(rx.text("#", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="50px"),
                                rx.table.column_header_cell(rx.text("Candidate ID", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="130px"),
                                rx.table.column_header_cell(rx.text("Candidate Name", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="180px"),
                                # Dynamic test headers
                                rx.foreach(
                                    FacilitatorState.results_all_tests_headers,
                                    lambda t_name: rx.table.column_header_cell(
                                        rx.text(t_name, font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]),
                                    ),
                                ),
                                rx.table.column_header_cell(rx.text("Overall Score", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="120px"),
                                rx.table.column_header_cell(rx.text("Status", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="100px"),
                                rx.table.column_header_cell(rx.text("Actions", font_family=FONT_BODY, size="1", weight="bold", color=COLORS["slate"]), width="80px"),
                            ),
                        ),
                        rx.table.body(
                            rx.foreach(
                                FacilitatorState.results_all_candidates_table_rows,
                                lambda r: _results_all_candidates_table_row(r),
                            ),
                        ),
                        width="100%",
                        variant="surface",
                    ),
                    overflow_x="auto",
                    width="100%",
                ),
            ),
            rx.hstack(
                rx.text(
                    FacilitatorState.results_all_candidates_count_str,
                    font_family=FONT_BODY,
                    size="1",
                    color=COLORS["slate"],
                ),
                width="100%",
                padding_top="0.8em",
            ),
            spacing="0",
            width="100%",
            align_items="stretch",
        ),
        background=COLORS["surface"],
        border=f"1px solid {COLORS['line']}",
        border_radius="14px",
        padding="1.5em",
        width="100%",
    )


# ── Results Report Modal (Print & Downloadable) ──────────────────────────────

def _results_report_modal() -> rx.Component:
    """Preview modal containing the full printable Results Report."""
    stats = FacilitatorState.report_summary_stats
    meta = FacilitatorState.report_metadata
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Modal Toolbar (hidden when printing via data-report-chrome)
                rx.hstack(
                    rx.vstack(
                        rx.text("Results Assessment Report", font_family=FONT_DISPLAY, size="4", weight="bold", color=COLORS["ink"]),
                        rx.text("Print-ready official evaluation report", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.hstack(
                        rx.button(
                            rx.icon("printer", size=14),
                            "Print",
                            on_click=FacilitatorState.results_report_print,
                            variant="outline",
                            color=COLORS["ink"],
                            size="2",
                            border=f"1px solid {COLORS['line']}",
                            background="white",
                        ),
                        rx.button(
                            rx.icon("download", size=14),
                            "Download PDF",
                            on_click=FacilitatorState.results_report_download_pdf,
                            background=COLORS["primary"],
                            color="white",
                            size="2",
                        ),
                        rx.dialog.close(
                            rx.button(
                                rx.icon("x", size=16),
                                variant="ghost",
                                color=COLORS["slate"],
                                size="2",
                                on_click=FacilitatorState.close_results_report_modal,
                            ),
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="1em",
                    border_bottom=f"1px solid {COLORS['line']}",
                    data_report_chrome="true",
                ),

                # Printable Document Container
                rx.box(
                    rx.vstack(
                        # TVS Document Header
                        rx.hstack(
                            rx.image(
                                src="/tvs_logo.png",
                                height="34px",
                                width="auto",
                                object_fit="contain",
                            ),
                            rx.spacer(),
                            rx.text(
                                "GEN AI HYBRID EVALUATOR",
                                font_family=FONT_BODY,
                                size="3",
                                weight="bold",
                                color="#1E293B",
                                letter_spacing="0.04em",
                            ),
                            rx.spacer(),
                            rx.text(
                                "Assessment Report",
                                font_family=FONT_BODY,
                                size="3",
                                weight="bold",
                                color="#1E293B",
                            ),
                            width="100%",
                            align_items="center",
                        ),
                        rx.box(width="100%", height="1px", background="#E2E8F0", margin_y="1.2em"),

                        # Report Metadata Header
                        rx.hstack(
                            rx.vstack(
                                rx.text(
                                    FacilitatorState.selected_assessment_name + " Evaluation Report",
                                    font_family=FONT_DISPLAY,
                                    size="6",
                                    weight="bold",
                                    color="#0F172A",
                                ),
                                rx.text(
                                    rx.cond(
                                        FacilitatorState.results_view_mode == "individual",
                                        "Candidate: " + FacilitatorState.results_selected_candidate,
                                        "Cohort: All Candidates Performance Summary",
                                    ),
                                    font_family=FONT_BODY,
                                    size="2",
                                    weight="bold",
                                    color=COLORS["primary"],
                                ),
                                spacing="1",
                                align_items="start",
                            ),
                            rx.spacer(),
                            rx.vstack(
                                rx.badge(
                                    meta["badge"],
                                    color_scheme=meta["badge_scheme"],
                                    variant="soft",
                                    size="2",
                                    border_radius="12px",
                                    padding_x="0.7em",
                                ),
                                rx.text(
                                    meta["generated_date"],
                                    font_family=FONT_BODY,
                                    size="1",
                                    color="#64748B",
                                ),
                                spacing="1",
                                align_items="end",
                            ),
                            width="100%",
                            align_items="center",
                            margin_bottom="1.2em",
                        ),

                        # Section 1: Summary Stats Banner
                        _report_doc_section_banner("file-text", "Summary Overview", "sec-res-summary"),
                        rx.box(
                            rx.hstack(
                                rx.vstack(
                                    rx.text("Total Candidates", font_family=FONT_BODY, size="2", color="#475467"),
                                    rx.text(stats["total_candidates"], font_family=FONT_DISPLAY, size="7", weight="bold", color="#0F172A"),
                                    spacing="1", align_items="center",
                                ),
                                rx.vstack(
                                    rx.text("Passed", font_family=FONT_BODY, size="2", color="#059669"),
                                    rx.text(stats["passed"], font_family=FONT_DISPLAY, size="7", weight="bold", color="#059669"),
                                    spacing="1", align_items="center",
                                ),
                                rx.vstack(
                                    rx.text("Failed", font_family=FONT_BODY, size="2", color="#DC2626"),
                                    rx.text(stats["failed"], font_family=FONT_DISPLAY, size="7", weight="bold", color="#DC2626"),
                                    spacing="1", align_items="center",
                                ),
                                rx.vstack(
                                    rx.text("Pass Mark", font_family=FONT_BODY, size="2", color="#475467"),
                                    rx.text(FacilitatorState.results_pass_percentage_str, font_family=FONT_DISPLAY, size="7", weight="bold", color="#2563EB"),
                                    spacing="1", align_items="center",
                                ),
                                spacing="8",
                                justify="center",
                                width="100%",
                            ),
                            background="#F8FAFC",
                            border="1px solid #E2E8F0",
                            border_radius="8px",
                            padding="1.2em 1.5em",
                            width="100%",
                            margin_bottom="1.2em",
                        ),

                        # Section 2: Question-wise or Candidate-wise breakdown
                        rx.cond(
                            FacilitatorState.results_view_mode == "individual",
                            rx.fragment(
                                _report_doc_section_banner("layers", "Question-wise Evaluation & Justifications", "sec-res-questions"),
                                rx.table.root(
                                    rx.table.header(
                                        rx.table.row(
                                            rx.table.column_header_cell(rx.text("Q No.", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="80px"),
                                            rx.table.column_header_cell(rx.text("Marks", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="90px"),
                                            rx.table.column_header_cell(rx.text("Max Marks", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="100px"),
                                            rx.table.column_header_cell(rx.text("Score (%)", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="100px"),
                                            rx.table.column_header_cell(rx.text("Justification", font_family=FONT_BODY, size="1", weight="bold", color="#64748B")),
                                        ),
                                    ),
                                    rx.table.body(
                                        rx.foreach(
                                            FacilitatorState.results_displayed_questions,
                                            lambda q: _results_question_row(q),
                                        ),
                                    ),
                                    width="100%",
                                    variant="surface",
                                    margin_bottom="1.2em",
                                ),
                            ),
                            rx.fragment(
                                _report_doc_section_banner("users", "Candidate Scores Across Tests", "sec-res-candidates"),
                                rx.table.root(
                                    rx.table.header(
                                        rx.table.row(
                                            rx.table.column_header_cell(rx.text("#", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="50px"),
                                            rx.table.column_header_cell(rx.text("Candidate ID", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="120px"),
                                            rx.table.column_header_cell(rx.text("Candidate Name", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="160px"),
                                            rx.table.column_header_cell(rx.text("Overall Score", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="110px"),
                                            rx.table.column_header_cell(rx.text("Status", font_family=FONT_BODY, size="1", weight="bold", color="#64748B"), width="90px"),
                                        ),
                                    ),
                                    rx.table.body(
                                        rx.foreach(
                                            FacilitatorState.results_all_candidates_table_rows,
                                            lambda r: rx.table.row(
                                                rx.table.cell(rx.text(r["idx"], font_family=FONT_BODY, size="2", color="#64748B")),
                                                rx.table.cell(rx.text(r["cand_id"], font_family=FONT_BODY, size="2", color="#334155")),
                                                rx.table.cell(rx.text(r["cand_name"], font_family=FONT_BODY, size="2", color="#0F172A", weight="medium")),
                                                rx.table.cell(rx.text(r["overall_score"], font_family=FONT_BODY, size="2", color="#0F172A", weight="bold")),
                                                rx.table.cell(
                                                    rx.badge(
                                                        r["status"],
                                                        color_scheme=rx.cond(r["status"] == "Pass", "green", rx.cond(r["status"] == "Fail", "red", "gray")),
                                                        variant="soft",
                                                        size="1",
                                                    ),
                                                ),
                                            ),
                                        ),
                                    ),
                                    width="100%",
                                    variant="surface",
                                    margin_bottom="1.2em",
                                ),
                            ),
                        ),

                        spacing="0",
                        width="100%",
                        align_items="stretch",
                    ),
                    id="report-printable-doc",
                    background="white",
                    border="1px solid #E2E8F0",
                    border_radius="12px",
                    padding="2.5em 3em",
                    width="100%",
                    box_shadow="0 1px 3px rgba(0,0,0,0.05)",
                ),

                spacing="3",
                width="100%",
                align_items="stretch",
            ),
            max_width="850px",
            max_height="90vh",
            overflow_y="auto",
            padding="1.5em",
        ),
        open=FacilitatorState.show_results_report_modal,
        on_open_change=FacilitatorState.close_results_report_modal,
    )


# ── Results Download PDF Modal (UI Only Dialog) ──────────────────────────────

def _download_pdf_test_item(test_name: rx.Var[str]) -> rx.Component:
    is_checked = FacilitatorState.download_pdf_selected_tests.contains(test_name)
    return rx.hstack(
        rx.checkbox(
            checked=is_checked,
            color_scheme="indigo",
            size="2",
            pointer_events="none",
        ),
        rx.text(
            test_name,
            font_family=FONT_BODY,
            size="2",
            color="#1E293B",
            weight="medium",
        ),
        spacing="3",
        align_items="center",
        cursor="pointer",
        padding_y="0.3em",
        width="100%",
        on_click=FacilitatorState.toggle_download_pdf_test(test_name),
    )


def _results_download_pdf_modal() -> rx.Component:
    """Download Results PDF modal dialog matching the user design specification."""
    is_ind = (FacilitatorState.download_pdf_report_type == "individual")
    is_all = (FacilitatorState.download_pdf_report_type == "all")

    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Modal Header
                rx.hstack(
                    rx.box(
                        rx.icon("file-text", size=22, color=COLORS["primary"]),
                        background="#F3E8FF",
                        padding="0.55em",
                        border_radius="10px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.vstack(
                        rx.text(
                            "Download Results PDF",
                            font_family=FONT_DISPLAY,
                            size="4",
                            weight="bold",
                            color="#0F172A",
                        ),
                        rx.text(
                            "Select the options to generate the results report.",
                            font_family=FONT_BODY,
                            size="2",
                            color="#64748B",
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=18),
                            size="1",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                            on_click=FacilitatorState.close_download_pdf_modal,
                        ),
                    ),
                    width="100%",
                    align_items="center",
                ),

                # 1. Report Type Section
                rx.vstack(
                    rx.text(
                        "1. Report Type",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color="#1E293B",
                    ),
                    rx.grid(
                        # Individual Candidate Card
                        rx.box(
                            rx.hstack(
                                rx.cond(
                                    is_ind,
                                    rx.box(
                                        rx.box(
                                            width="8px",
                                            height="8px",
                                            border_radius="50%",
                                            background=COLORS["primary"],
                                        ),
                                        width="18px",
                                        height="18px",
                                        border_radius="50%",
                                        border=f"2px solid {COLORS['primary']}",
                                        display="flex",
                                        align_items="center",
                                        justify_content="center",
                                        flex_shrink="0",
                                        margin_top="2px",
                                    ),
                                    rx.box(
                                        width="18px",
                                        height="18px",
                                        border_radius="50%",
                                        border="2px solid #CBD5E1",
                                        flex_shrink="0",
                                        margin_top="2px",
                                    ),
                                ),
                                rx.vstack(
                                    rx.text(
                                        "Individual Candidate",
                                        font_family=FONT_BODY,
                                        size="2",
                                        weight="bold",
                                        color="#1E293B",
                                    ),
                                    rx.text(
                                        "Download report for a specific candidate",
                                        font_family=FONT_BODY,
                                        size="1",
                                        color="#64748B",
                                        line_height="1.3",
                                    ),
                                    spacing="1",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="start",
                            ),
                            border=rx.cond(is_ind, f"1.5px solid {COLORS['primary']}", "1px solid #E2E8F0"),
                            background=rx.cond(is_ind, "#FAF5FF", "white"),
                            border_radius="12px",
                            padding="0.9em 1em",
                            cursor="pointer",
                            on_click=FacilitatorState.set_download_pdf_report_type("individual"),
                            transition="all 0.15s ease",
                        ),
                        # All Candidates Card
                        rx.box(
                            rx.hstack(
                                rx.cond(
                                    is_all,
                                    rx.box(
                                        rx.box(
                                            width="8px",
                                            height="8px",
                                            border_radius="50%",
                                            background=COLORS["primary"],
                                        ),
                                        width="18px",
                                        height="18px",
                                        border_radius="50%",
                                        border=f"2px solid {COLORS['primary']}",
                                        display="flex",
                                        align_items="center",
                                        justify_content="center",
                                        flex_shrink="0",
                                        margin_top="2px",
                                    ),
                                    rx.box(
                                        width="18px",
                                        height="18px",
                                        border_radius="50%",
                                        border="2px solid #CBD5E1",
                                        flex_shrink="0",
                                        margin_top="2px",
                                    ),
                                ),
                                rx.vstack(
                                    rx.text(
                                        "All Candidates",
                                        font_family=FONT_BODY,
                                        size="2",
                                        weight="bold",
                                        color="#1E293B",
                                    ),
                                    rx.text(
                                        "Download consolidated report for all candidates",
                                        font_family=FONT_BODY,
                                        size="1",
                                        color="#64748B",
                                        line_height="1.3",
                                    ),
                                    spacing="1",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="start",
                            ),
                            border=rx.cond(is_all, f"1.5px solid {COLORS['primary']}", "1px solid #E2E8F0"),
                            background=rx.cond(is_all, "#FAF5FF", "white"),
                            border_radius="12px",
                            padding="0.9em 1em",
                            cursor="pointer",
                            on_click=FacilitatorState.set_download_pdf_report_type("all"),
                            transition="all 0.15s ease",
                        ),
                        columns=rx.breakpoints(initial="1", sm="1", md="2", lg="2"),
                        spacing="3",
                        width="100%",
                    ),
                    spacing="2",
                    align_items="start",
                    width="100%",
                ),

                # 2. Select Candidate Section (only when Individual Candidate is selected)
                rx.cond(
                    is_ind,
                    rx.vstack(
                        rx.text(
                            "2. Select Candidate",
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color="#1E293B",
                        ),
                        rx.select(
                            FacilitatorState.report_candidate_options,
                            value=FacilitatorState.download_pdf_candidate,
                            on_change=FacilitatorState.set_download_pdf_candidate,
                            size="2",
                            variant="surface",
                            width="100%",
                        ),
                        spacing="2",
                        align_items="start",
                        width="100%",
                    ),
                ),

                # 3. Select Test(s) Section
                rx.vstack(
                    rx.text(
                        "3. Select Test(s)",
                        font_family=FONT_BODY,
                        size="2",
                        weight="bold",
                        color="#1E293B",
                    ),
                    rx.text(
                        "Choose one test to include in the report.",
                        font_family=FONT_BODY,
                        size="1",
                        color="#64748B",
                        margin_top="-4px",
                    ),
                    rx.box(
                        rx.vstack(
                            rx.foreach(
                                FacilitatorState.download_pdf_test_options,
                                _download_pdf_test_item,
                            ),
                            spacing="1",
                            align_items="start",
                            width="100%",
                        ),
                        border="1px solid #E2E8F0",
                        border_radius="10px",
                        padding="0.8em 1.2em",
                        background="white",
                        width="100%",
                        max_height="200px",
                        overflow_y="auto",
                    ),
                    spacing="2",
                    align_items="start",
                    width="100%",
                ),

                # 4. Buttons (Footer)
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Cancel",
                            variant="outline",
                            color="#1E293B",
                            border="1px solid #CBD5E1",
                            background="white",
                            size="2",
                            font_family=FONT_BODY,
                            weight="medium",
                            border_radius="8px",
                            padding_x="1.4em",
                            cursor="pointer",
                            _hover={"background": "#F8FAFC"},
                            on_click=FacilitatorState.close_download_pdf_modal,
                        ),
                    ),
                    rx.button(
                        rx.icon("eye", size=15),
                        "View PDF",
                        variant="outline",
                        color=COLORS["primary"],
                        border=f"1px solid {COLORS['primary']}",
                        background="white",
                        size="2",
                        font_family=FONT_BODY,
                        weight="medium",
                        border_radius="8px",
                        padding_x="1.4em",
                        cursor="pointer",
                        _hover={"background": "#F5F3FF"},
                        on_click=FacilitatorState.view_pdf_preview,
                    ),
                    rx.button(
                        "Download PDF",
                        background=COLORS["primary"],
                        color="white",
                        size="2",
                        font_family=FONT_BODY,
                        weight="medium",
                        border_radius="8px",
                        padding_x="1.4em",
                        cursor="pointer",
                        _hover={"background": COLORS["primary_hover"]},
                        on_click=FacilitatorState.download_pdf_modal_submit,
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                    padding_top="0.6em",
                ),

                spacing="4",
                width="100%",
                align_items="stretch",
            ),
            style={"maxWidth": "540px", "width": "90vw"},
            padding="1.8em",
            border_radius="16px",
        ),
        open=FacilitatorState.show_download_pdf_modal,
        on_open_change=FacilitatorState.set_show_download_pdf_modal,
    )


def _results_pdf_preview_modal() -> rx.Component:
    """Preview modal displaying the complete rendered results PDF before downloading."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Modal Header Toolbar
                rx.hstack(
                    rx.hstack(
                        rx.box(
                            rx.icon("file-text", size=20, color=COLORS["primary"]),
                            background="#EEF2FF",
                            padding="8px",
                            border_radius="10px",
                            border="1px solid #E0E7FF",
                        ),
                        rx.vstack(
                            rx.text(
                                FacilitatorState.pdf_preview_title,
                                font_family=FONT_DISPLAY,
                                size="4",
                                weight="bold",
                                color=COLORS["ink"],
                            ),
                            rx.text(
                                "Review evaluation results, visual performance charts, and question justifications before downloading.",
                                font_family=FONT_BODY,
                                size="1",
                                color=COLORS["slate"],
                            ),
                            spacing="0",
                            align_items="start",
                        ),
                        spacing="3",
                        align_items="center",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            rx.icon("x", size=18),
                            variant="ghost",
                            color=COLORS["slate"],
                            size="2",
                            cursor="pointer",
                            on_click=FacilitatorState.close_pdf_preview_modal,
                        ),
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                    border_bottom=f"1px solid {COLORS['line']}",
                ),

                # Preview Iframe Container
                rx.box(
                    rx.el.iframe(
                        src_doc=FacilitatorState.pdf_preview_html,
                        width="100%",
                        height="70vh",
                        style={
                            "border": "1px solid #E2E8F0",
                            "borderRadius": "8px",
                            "background": "#FFFFFF",
                            "boxShadow": "inset 0 1px 3px rgba(0,0,0,0.06)",
                        },
                    ),
                    width="100%",
                    padding_y="0.6em",
                ),

                # Modal Footer
                rx.hstack(
                    rx.text(
                        "Print-ready document generated directly from real AI evaluation records.",
                        font_family=FONT_BODY,
                        size="1",
                        color="#64748B",
                        font_style="italic",
                    ),
                    rx.spacer(),
                    rx.button(
                        "Close Preview",
                        variant="outline",
                        color="#1E293B",
                        border="1px solid #CBD5E1",
                        background="white",
                        size="2",
                        font_family=FONT_BODY,
                        weight="medium",
                        border_radius="8px",
                        padding_x="1.4em",
                        cursor="pointer",
                        _hover={"background": "#F8FAFC"},
                        on_click=FacilitatorState.close_pdf_preview_modal,
                    ),
                    rx.button(
                        rx.icon("download", size=14),
                        "Download PDF",
                        background=COLORS["primary"],
                        color="white",
                        size="2",
                        font_family=FONT_BODY,
                        weight="medium",
                        border_radius="8px",
                        padding_x="1.4em",
                        cursor="pointer",
                        _hover={"background": COLORS["primary_hover"]},
                        on_click=FacilitatorState.download_pdf_from_preview,
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                    padding_top="0.4em",
                ),

                spacing="3",
                width="100%",
                align_items="stretch",
            ),
            style={"maxWidth": "1000px", "width": "92vw"},
            padding="1.6em",
            border_radius="16px",
        ),
        open=FacilitatorState.show_pdf_preview_modal,
        on_open_change=FacilitatorState.set_show_pdf_preview_modal,
    )


# ── Shared section-banner helper (used in Results and previously Report Detail) ─
def _report_doc_section_banner(icon_name: str, title: str, sec_id: str) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.icon(icon_name, size=15, color="#4F46E5"),
            rx.text(title, font_family=FONT_BODY, size="2", weight="bold", color="#1E293B"),
            spacing="2",
            align_items="center",
        ),
        id=sec_id,
        background="#EEF2FF",
        border="1px solid #E0E7FF",
        border_radius="6px",
        padding="0.5em 0.85em",
        width="100%",
        margin_top="1.8em",
        margin_bottom="0.8em",
    )


# ── Main Results Tab ────────────────────────────────────────────────────────

def _close_assessment_section() -> rx.Component:
    """Bottom-of-results UI entry point for the close-assessment flow."""
    return rx.box(
        rx.hstack(
            rx.vstack(
                rx.text(
                    "Close Assessment",
                    font_family=FONT_BODY,
                    size="3",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.text(
                    "Submit the facilitator feedback form to finish this assessment.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                spacing="1",
                align_items="start",
            ),
            rx.spacer(),
            rx.button(
                "Close Assessment",
                rx.icon("lock-keyhole", size=15),
                on_click=FacilitatorState.open_close_assessment_dialog,
                background="#B42318",
                color="white",
                size="2",
                font_family=FONT_BODY,
                weight="medium",
                border_radius="8px",
                cursor="pointer",
                _hover={"background": "#912018"},
            ),
            width="100%",
            align_items="center",
            spacing="4",
        ),
        background=COLORS["surface"],
        border="1px solid #FECACA",
        border_radius="14px",
        padding="1.3em 1.5em",
        width="100%",
    )


def _close_assessment_confirmation_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                rx.hstack(
                    rx.box(
                        rx.icon("triangle-alert", size=20, color="#B42318"),
                        background="#FEF2F2",
                        border_radius="9px",
                        padding="0.55em",
                    ),
                    rx.vstack(
                        rx.text("Close Assessment", font_family=FONT_DISPLAY, size="4", weight="bold", color=COLORS["ink"]),
                        rx.text(
                            "Are you sure you want to close this assessment?",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    spacing="3",
                    align_items="start",
                    width="100%",
                ),
                rx.hstack(
                    rx.spacer(),
                    rx.button(
                        "Cancel",
                        variant="outline",
                        color=COLORS["ink"],
                        border=f"1px solid {COLORS['line']}",
                        background="white",
                        font_family=FONT_BODY,
                        on_click=FacilitatorState.close_close_assessment_dialog,
                    ),
                    rx.button(
                        "Close Assessment",
                        background="#B42318",
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": "#912018"},
                        on_click=FacilitatorState.confirm_close_assessment,
                    ),
                    spacing="3",
                    width="100%",
                    justify="end",
                ),
                spacing="5",
                width="100%",
            ),
            style={"maxWidth": "480px", "width": "90vw"},
            padding="1.6em",
            border_radius="14px",
        ),
        open=FacilitatorState.show_close_assessment_confirm_dialog,
        on_open_change=FacilitatorState.set_show_close_assessment_confirm_dialog,
    )


def _close_assessment_feedback_question(question: dict) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(question["text"], font_family=FONT_BODY, size="2", weight="medium", color=COLORS["ink"]),
                rx.cond(
                    question["required"],
                    rx.text("Required", font_family=FONT_BODY, size="1", color="#B42318"),
                    rx.text("Optional", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                ),
                spacing="2",
                align_items="center",
                width="100%",
            ),
            rx.text_area(
                on_change=FacilitatorState.set_close_assessment_feedback_answer(question["id"]),
                placeholder="Enter your response...",
                min_height="88px",
                width="100%",
                font_family=FONT_BODY,
                color=COLORS["ink"],
                background="white",
                border=f"1px solid {COLORS['line']}",
                border_radius="8px",
            ),
            rx.hstack(
                *[
                    rx.icon(
                        "star",
                        size=20,
                        color=rx.cond(
                            question["rating"].to(int) >= i,
                            "#F59E0B",
                            "#D1D5DB",
                        ),
                        fill=rx.cond(
                            question["rating"].to(int) >= i,
                            "#F59E0B",
                            "none",
                        ),
                        cursor="pointer",
                        on_click=FacilitatorState.set_close_assessment_feedback_rating(question["id"], i),
                        _hover={"color": "#F59E0B"},
                    )
                    for i in range(1, 6)
                ],
                spacing="1",
                align_items="center",
            ),
            spacing="2",
            width="100%",
            align_items="stretch",
        ),
        background="#F8FAFC",
        border="1px solid #F1F5F9",
        border_radius="10px",
        padding="1em",
        width="100%",
    )


def _facilitator_feedback_average_score_section() -> rx.Component:
    """Average Feedback Score section showing live calculated average from individual question ratings."""
    return rx.box(
        rx.vstack(
            rx.text(
                "Average Feedback Score",
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
            ),
            rx.hstack(
                rx.text(
                    FacilitatorState.close_assessment_feedback_avg_score_str,
                    font_family=FONT_DISPLAY,
                    size="4",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.hstack(
                    *[
                        rx.icon(
                            "star",
                            size=20,
                            color=rx.cond(
                                FacilitatorState.close_assessment_feedback_avg_stars_count >= i,
                                "#F59E0B",
                                "#D1D5DB",
                            ),
                            fill=rx.cond(
                                FacilitatorState.close_assessment_feedback_avg_stars_count >= i,
                                "#F59E0B",
                                "none",
                            ),
                        )
                        for i in range(1, 6)
                    ],
                    spacing="1",
                    align_items="center",
                ),
                spacing="3",
                align_items="center",
            ),
            spacing="2",
            align_items="start",
            width="100%",
        ),
        background="#F8FAFC",
        border="1px solid #F1F5F9",
        border_radius="10px",
        padding="1em",
        width="100%",
    )


def _facilitator_feedback_additional_section() -> rx.Component:
    """Required additional feedback textarea section."""
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.text(
                    "Additional Feedback / Suggestions",
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.text("Required", font_family=FONT_BODY, size="1", color="#B42318"),
                spacing="2",
                align_items="center",
            ),
            rx.text(
                "Any additional comments or suggestions for improvement?",
                font_family=FONT_BODY,
                size="2",
                color=COLORS["slate"],
            ),
            rx.text_area(
                value=FacilitatorState.close_assessment_feedback_additional,
                on_change=FacilitatorState.set_close_assessment_feedback_additional,
                placeholder="Enter your feedback here...",
                min_height="88px",
                width="100%",
                font_family=FONT_BODY,
                color=COLORS["ink"],
                background="white",
                border=f"1px solid {COLORS['line']}",
                border_radius="8px",
            ),
            rx.cond(
                FacilitatorState.close_assessment_feedback_additional_error != "",
                rx.text(
                    FacilitatorState.close_assessment_feedback_additional_error,
                    font_family=FONT_BODY,
                    size="1",
                    color="#B42318",
                ),
                rx.fragment(),
            ),
            spacing="2",
            align_items="start",
            width="100%",
        ),
        background="#F8FAFC",
        border="1px solid #F1F5F9",
        border_radius="10px",
        padding="1em",
        width="100%",
    )


def _close_assessment_feedback_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.text(FacilitatorState.close_assessment_feedback_title, font_family=FONT_DISPLAY, size="4", weight="bold", color=COLORS["ink"]),
                        rx.text(
                            "Please complete the feedback form before finishing this assessment.",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.icon_button(
                        rx.icon("x", size=18),
                        variant="ghost",
                        color=COLORS["slate"],
                        on_click=FacilitatorState.close_facilitator_feedback_modal,
                    ),
                    width="100%",
                    align_items="start",
                ),
                rx.divider(),
                rx.vstack(
                    rx.foreach(
                        FacilitatorState.close_assessment_feedback_questions,
                        _close_assessment_feedback_question,
                    ),
                    _facilitator_feedback_average_score_section(),
                    _facilitator_feedback_additional_section(),
                    spacing="4",
                    width="100%",
                    align_items="stretch",
                ),
                rx.hstack(
                    rx.spacer(),
                    rx.button(
                        "Cancel",
                        variant="outline",
                        color=COLORS["ink"],
                        border=f"1px solid {COLORS['line']}",
                        background="white",
                        font_family=FONT_BODY,
                        on_click=FacilitatorState.close_facilitator_feedback_modal,
                    ),
                    rx.button(
                        "Submit Feedback",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                        on_click=FacilitatorState.submit_facilitator_feedback_modal,
                    ),
                    spacing="3",
                    width="100%",
                    justify="end",
                ),
                spacing="4",
                width="100%",
                align_items="stretch",
            ),
            style={"maxWidth": "680px", "width": "90vw"},
            max_height="85vh",
            overflow_y="auto",
            padding="1.6em",
            border_radius="14px",
        ),
        open=FacilitatorState.show_facilitator_feedback_modal,
        on_open_change=FacilitatorState.set_show_facilitator_feedback_modal,
    )


def results_tab() -> rx.Component:
    """Master Facilitator Results page supporting both Individual Candidate and All Candidates views."""
    return rx.vstack(
        # Top assessment header + action buttons
        _results_top_header(),

        # View mode toggle (Individual vs All Candidates) + Filters
        _results_control_bar(),

        # Content based on View Mode
        rx.cond(
            FacilitatorState.results_view_mode == "individual",
            # ── 1. INDIVIDUAL CANDIDATE VIEW ────────────────────────────────
            rx.vstack(
                # Dynamic test scores row + Overall Score card
                _results_individual_scores_row(),

                # Test selector — applies to Performance Analysis below
                _results_analysis_test_selector(),

                # Performance Analysis (Tabs: Overall, CO, LO, Knowledge Type, Domain, RBT Level, Question-wise)
                results_performance_analysis_card(),

                spacing="4",
                width="100%",
                align_items="stretch",
            ),

            # ── 2. ALL CANDIDATES VIEW ──────────────────────────────────────
            rx.vstack(
                # Average scores row across all tests + Overall Average card
                _results_all_average_scores_row(),

                # Candidate Performance table with dynamic test columns & search
                _results_all_candidates_table_card(),

                # Test selector — applies to Performance Analysis below
                _results_analysis_test_selector(),

                # Performance Analysis card for cohort
                results_performance_analysis_card(),

                spacing="4",
                width="100%",
                align_items="stretch",
            ),
        ),

        # Embedded Report Modal
        _results_report_modal(),

        # Results Download PDF Modal Dialog
        _results_download_pdf_modal(),
        _results_pdf_preview_modal(),

        # Close Assessment is intentionally the final Results-page section.
        _close_assessment_section(),
        _close_assessment_confirmation_dialog(),
        _close_assessment_feedback_dialog(),

        spacing="4",
        width="100%",
        align_items="stretch",
    )


# ──────────────────────────────────────────────────────────────────────────────
# Question Paper Excel Spreadsheet Viewer Dialog
# ──────────────────────────────────────────────────────────────────────────────


def qp_preview_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Excel Ribbon Header
                rx.hstack(
                    rx.box(
                        rx.icon("file-spreadsheet", size=22, color="white"),
                        background="#107C41",
                        padding="0.45em",
                        border_radius="6px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.vstack(
                        rx.hstack(
                            rx.text(
                                FacilitatorState.viewing_qp_filename,
                                font_family=FONT_BODY,
                                size="3",
                                weight="bold",
                                color="#0F172A",
                            ),
                            rx.badge("Microsoft Excel (.xlsx)", color_scheme="green", variant="soft", size="1"),
                            spacing="2",
                            align_items="center",
                        ),
                        rx.text(
                            "Workbook: ", FacilitatorState.viewing_qp_assessment_name, "  •  Test Stage: ", FacilitatorState.viewing_qp_test_name,
                            font_family=FONT_BODY,
                            size="1",
                            color="#64748B",
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.badge(
                        FacilitatorState.excel_total_rows_count.to_string(), " Questions / Rows",
                        color_scheme="indigo",
                        variant="soft",
                        size="2",
                    ),
                    rx.badge(
                        FacilitatorState.excel_total_cols_count.to_string(), " Columns",
                        color_scheme="gray",
                        variant="soft",
                        size="2",
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.8em",
                    border_bottom="1px solid #E2E8F0",
                ),

                # Excel Formula Bar
                rx.hstack(
                    rx.box(
                        rx.text("fx", font_family="serif", font_style="italic", weight="bold", size="2", color="#64748B"),
                        background="#F1F5F9",
                        padding="0.2em 0.6em",
                        border_radius="4px",
                        border="1px solid #CBD5E1",
                    ),
                    rx.box(
                        rx.text(
                            "=", FacilitatorState.viewing_qp_filename, "!", FacilitatorState.excel_sheet_name, "$A$1:$I$", (FacilitatorState.excel_total_rows_count + 1).to_string(),
                            font_family="monospace",
                            size="1",
                            color="#334155",
                        ),
                        background="#FFFFFF",
                        border="1px solid #CBD5E1",
                        border_radius="4px",
                        padding="0.3em 0.8em",
                        flex="1",
                    ),
                    width="100%",
                    align_items="center",
                    padding="0.4em 0",
                ),

                # Spreadsheet Grid View
                rx.box(
                    rx.table.root(
                        rx.table.header(
                            rx.table.row(
                                rx.table.column_header_cell(
                                    rx.text("#", font_family="monospace", size="1", color="#64748B", weight="bold", text_align="center"),
                                    background="#E2E8F0",
                                    border_right="2px solid #CBD5E1",
                                    border_bottom="2px solid #CBD5E1",
                                    padding="0.5em 0.8em",
                                    width="40px",
                                    min_width="40px",
                                ),
                                rx.foreach(
                                    FacilitatorState.excel_headers,
                                    lambda h: rx.table.column_header_cell(
                                        rx.text(h, font_family=FONT_BODY, size="2", color="#0F172A", weight="bold"),
                                        background="#F1F5F9",
                                        border_right="1px solid #E2E8F0",
                                        border_bottom="2px solid #CBD5E1",
                                        padding="0.6em 0.9em",
                                        white_space="nowrap",
                                    ),
                                ),
                            ),
                        ),
                        rx.table.body(
                            rx.foreach(
                                FacilitatorState.excel_rows,
                                lambda r, idx: rx.table.row(
                                    rx.table.cell(
                                        rx.text(
                                            (idx + 1).to_string(),
                                            font_family="monospace",
                                            size="1",
                                            color="#64748B",
                                            weight="bold",
                                            text_align="center",
                                        ),
                                        background="#F8FAFC",
                                        border_right="2px solid #CBD5E1",
                                        border_bottom="1px solid #E2E8F0",
                                        padding="0.6em 0.8em",
                                        width="40px",
                                        min_width="40px",
                                    ),
                                    rx.foreach(
                                        r,
                                        lambda val: rx.table.cell(
                                            rx.text(val, font_family=FONT_BODY, size="2", color="#1E293B"),
                                            border_right="1px solid #E2E8F0",
                                            border_bottom="1px solid #E2E8F0",
                                            padding="0.6em 0.9em",
                                            white_space="normal",
                                            min_width="120px",
                                        ),
                                    ),
                                ),
                            ),
                        ),
                        width="100%",
                    ),
                    border="1px solid #CBD5E1",
                    border_radius="6px",
                    overflow="auto",
                    max_height="380px",
                    width="100%",
                    background="#FFFFFF",
                ),

                # Excel Bottom Sheet Tab Bar
                rx.hstack(
                    rx.box(
                        rx.hstack(
                            rx.icon("sheet", size=13, color="#107C41"),
                            rx.text(FacilitatorState.excel_sheet_name, font_family=FONT_BODY, size="1", weight="bold", color="#107C41"),
                            spacing="1",
                            align_items="center",
                        ),
                        background="#FFFFFF",
                        border_top="2px solid #107C41",
                        border_left="1px solid #CBD5E1",
                        border_right="1px solid #CBD5E1",
                        border_bottom="none",
                        padding="0.4em 1em",
                        border_radius="4px 4px 0 0",
                    ),
                    rx.spacer(),
                    rx.text("Excel Spreadsheet View  •  Ready", font_family=FONT_BODY, size="1", color="#64748B"),
                    width="100%",
                    align_items="center",
                    background="#F1F5F9",
                    padding="0.3em 0.8em 0 0.8em",
                    border_radius="0 0 6px 6px",
                    border="1px solid #CBD5E1",
                ),

                spacing="2",
                width="100%",
            ),
            rx.hstack(
                rx.spacer(),
                rx.dialog.close(
                    rx.button(
                        "Close Excel View",
                        variant="solid",
                        background="#107C41",
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": "#0B5A2F"},
                    )
                ),
                padding_top="1.2em",
                width="100%",
            ),
            style={"maxWidth": "920px", "width": "90vw"},
        ),
        open=FacilitatorState.show_qp_preview_dialog,
        on_open_change=FacilitatorState.set_show_qp_preview_dialog,
    )


def time_picker_combobox(
    label: str,
    value: rx.Var[str],
    on_change,
    is_open: rx.Var[bool],
    on_toggle,
    on_open,
    search_value: rx.Var[str],
    on_search_change,
    options: rx.Var[list[str]],
    on_select,
    on_clear,
    on_clear_search,
    on_blur,
    error: rx.Var[str],
    close_all,
) -> rx.Component:
    return rx.vstack(
        rx.text(label, font_family=FONT_BODY, size="1", weight="medium", color=COLORS["slate"]),
        rx.box(
            # Input with clock icon on left and clear/chevron on right
            rx.input(
                rx.input.slot(
                    rx.icon("clock", size=16, color=COLORS["slate"]),
                ),
                rx.input.slot(
                    rx.hstack(
                        rx.cond(
                            value != "",
                            rx.box(
                                rx.icon("x", size=14, color=COLORS["slate"]),
                                cursor="pointer",
                                on_click=on_clear,
                                padding="2px",
                                _hover={"color": COLORS["ink"]},
                            ),
                        ),
                        rx.box(
                            rx.icon("chevron-down", size=16, color=COLORS["slate"]),
                            cursor="pointer",
                            on_click=on_toggle,
                            padding="2px",
                            _hover={"color": COLORS["ink"]},
                        ),
                        spacing="1",
                        align_items="center",
                    ),
                ),
                value=value,
                on_change=on_change,
                on_focus=on_open,
                on_blur=on_blur,
                placeholder="Select Time",
                width="100%",
                size="2",
                radius="medium",
                font_family=FONT_BODY,
                style={
                    "backgroundColor": "#FFFFFF",
                    "border": rx.cond(error != "", "1px solid #EF4444", "1px solid #E2E8F0"),
                    "borderRadius": "8px",
                    "cursor": "text",
                    "&:focus-within": {
                        "borderColor": rx.cond(error != "", "#EF4444 !important", "#7C3AED !important"),
                        "boxShadow": rx.cond(error != "", "0 0 0 1px #EF4444 !important", "0 0 0 1px #7C3AED !important"),
                    },
                },
            ),
            # Transparent backdrop to dismiss dropdown on outside click
            rx.cond(
                is_open,
                rx.box(
                    position="fixed",
                    top="0",
                    left="0",
                    right="0",
                    bottom="0",
                    z_index="40",
                    on_click=close_all,
                ),
            ),
            # Dropdown suggestions panel
            rx.cond(
                is_open,
                rx.box(
                    # Search bar matching user screenshot
                    rx.box(
                        rx.input(
                            rx.input.slot(
                                rx.icon("search", size=14, color=COLORS["slate"]),
                            ),
                            rx.input.slot(
                                rx.cond(
                                    search_value != "",
                                    rx.box(
                                        rx.icon("x", size=12, color=COLORS["slate"]),
                                        cursor="pointer",
                                        on_click=on_clear_search,
                                        _hover={"color": COLORS["ink"]},
                                    ),
                                ),
                            ),
                            placeholder="Search time...",
                            value=search_value,
                            on_change=on_search_change,
                            size="1",
                            width="100%",
                            font_family=FONT_BODY,
                            style={
                                "borderRadius": "6px",
                                "backgroundColor": "#F8FAFC",
                                "border": "1px solid #E2E8F0",
                            },
                        ),
                        padding="8px 8px 6px 8px",
                        background="#FFFFFF",
                        border_bottom="1px solid #F1F5F9",
                        position="sticky",
                        top="0",
                        z_index="2",
                    ),
                    # Options list
                    rx.vstack(
                        rx.foreach(
                            options,
                            lambda opt: rx.box(
                                rx.text(
                                    opt,
                                    font_family=FONT_BODY,
                                    size="2",
                                    color=rx.cond(value == opt, "#7C3AED", COLORS["ink"]),
                                    weight=rx.cond(value == opt, "medium", "regular"),
                                ),
                                width="100%",
                                padding="8px 12px",
                                border_radius="6px",
                                cursor="pointer",
                                background=rx.cond(value == opt, "#F3E8FF", "transparent"),
                                _hover={"background": rx.cond(value == opt, "#EDE9FE", "#F8FAFC")},
                                on_click=on_select(opt),
                            ),
                        ),
                        spacing="0",
                        width="100%",
                        padding="4px",
                    ),
                    position="absolute",
                    top="calc(100% + 4px)",
                    left="0",
                    width="100%",
                    max_height="220px",
                    overflow_y="auto",
                    background="#FFFFFF",
                    border="1px solid #E2E8F0",
                    border_radius="8px",
                    box_shadow="0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)",
                    z_index="50",
                ),
            ),
            # Inline error text
            rx.cond(
                error != "",
                rx.text(
                    error,
                    font_family=FONT_BODY,
                    size="1",
                    color="#EF4444",
                    margin_top="3px",
                ),
            ),
            position="relative",
            width="100%",
        ),
        spacing="1",
        width="50%",
        align_items="start",
    )


def add_new_test_dialog() -> rx.Component:
    is_formative = FacilitatorState.new_test_type == "Formative"
    is_summative = FacilitatorState.new_test_type == "Summative"

    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # ── Header ──────────────────────────────────────────────
                rx.hstack(
                    rx.vstack(
                        rx.text(
                            "Add New Test",
                            font_family=FONT_DISPLAY,
                            size="5",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            "Create a new test for the assessment \"",
                            FacilitatorState.selected_assessment_name,
                            "\".",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=18),
                            size="2",
                            variant="ghost",
                            color_scheme="gray",
                            cursor="pointer",
                            on_click=FacilitatorState.close_add_test_modal,
                        ),
                    ),
                    width="100%",
                    align_items="start",
                    padding_bottom="0.5em",
                ),

                # ── Test Type Selection ─────────────────────────────────
                rx.vstack(
                    rx.hstack(
                        rx.text("Test Type", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("*", font_family=FONT_BODY, size="2", weight="bold", color="#EF4444"),
                        spacing="1",
                        align_items="center",
                    ),
                    rx.hstack(
                        # Formative Option Card
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.cond(
                                        is_formative,
                                        rx.box(
                                            rx.box(width="8px", height="8px", border_radius="50%", background=COLORS["primary"]),
                                            width="18px",
                                            height="18px",
                                            border_radius="50%",
                                            border=f"2px solid {COLORS['primary']}",
                                            display="flex",
                                            align_items="center",
                                            justify_content="center",
                                        ),
                                        rx.box(
                                            width="18px",
                                            height="18px",
                                            border_radius="50%",
                                            border=f"2px solid {COLORS['line']}",
                                        ),
                                    ),
                                    flex_shrink=0,
                                ),
                                rx.box(
                                    rx.icon("file-text", size=18, color=COLORS["primary"]),
                                    background="#EDE9FE",
                                    padding="0.45em",
                                    border_radius="8px",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                    flex_shrink=0,
                                ),
                                rx.vstack(
                                    rx.text("Formative", font_family=FONT_BODY, size="2", weight="bold", color=rx.cond(is_formative, COLORS["primary"], COLORS["ink"])),
                                    rx.text("Ongoing assessment during the learning process.", font_family=FONT_BODY, size="1", color=COLORS["slate"], line_height="1.2"),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            padding="0.85em 1em",
                            border_radius="12px",
                            border=rx.cond(is_formative, f"2px solid {COLORS['primary']}", f"1px solid {COLORS['line']}"),
                            background=rx.cond(is_formative, "#FAF5FF", "#FFFFFF"),
                            cursor="pointer",
                            flex="1",
                            on_click=FacilitatorState.set_new_test_type("Formative"),
                            transition="all 0.15s ease",
                        ),

                        # Summative Option Card
                        rx.box(
                            rx.hstack(
                                rx.box(
                                    rx.cond(
                                        is_summative,
                                        rx.box(
                                            rx.box(width="8px", height="8px", border_radius="50%", background=COLORS["primary"]),
                                            width="18px",
                                            height="18px",
                                            border_radius="50%",
                                            border=f"2px solid {COLORS['primary']}",
                                            display="flex",
                                            align_items="center",
                                            justify_content="center",
                                        ),
                                        rx.box(
                                            width="18px",
                                            height="18px",
                                            border_radius="50%",
                                            border=f"2px solid {COLORS['line']}",
                                        ),
                                    ),
                                    flex_shrink=0,
                                ),
                                rx.box(
                                    rx.icon("award", size=18, color="#D97706"),
                                    background="#FEF3C7",
                                    padding="0.45em",
                                    border_radius="8px",
                                    display="flex",
                                    align_items="center",
                                    justify_content="center",
                                    flex_shrink=0,
                                ),
                                rx.vstack(
                                    rx.text("Summative", font_family=FONT_BODY, size="2", weight="bold", color=rx.cond(is_summative, COLORS["primary"], COLORS["ink"])),
                                    rx.text("Final assessment to measure overall learning.", font_family=FONT_BODY, size="1", color=COLORS["slate"], line_height="1.2"),
                                    spacing="0",
                                    align_items="start",
                                ),
                                spacing="3",
                                align_items="center",
                            ),
                            padding="0.85em 1em",
                            border_radius="12px",
                            border=rx.cond(is_summative, f"2px solid {COLORS['primary']}", f"1px solid {COLORS['line']}"),
                            background=rx.cond(is_summative, "#FAF5FF", "#FFFFFF"),
                            cursor="pointer",
                            flex="1",
                            on_click=FacilitatorState.set_new_test_type("Summative"),
                            transition="all 0.15s ease",
                        ),
                        spacing="3",
                        width="100%",
                    ),
                    spacing="2",
                    width="100%",
                    align_items="start",
                ),

                # ── Test Name ───────────────────────────────────────────
                rx.vstack(
                    rx.hstack(
                        rx.text("Test Name", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("*", font_family=FONT_BODY, size="2", weight="bold", color="#EF4444"),
                        spacing="1",
                        align_items="center",
                    ),
                    rx.input(
                        value=FacilitatorState.new_test_name,
                        on_change=FacilitatorState.set_new_test_name,
                        placeholder="e.g. Formative 4",
                        width="100%",
                        border_radius="8px",
                        border=f"1px solid {COLORS['line']}",
                        font_family=FONT_BODY,
                        size="2",
                    ),
                    rx.text(
                        "You can edit the test name if needed.",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                    ),
                    spacing="1",
                    width="100%",
                    align_items="start",
                ),

                # ── Question Type ────────────────────────────────────────
                rx.vstack(
                    rx.hstack(
                        rx.text("Question Type", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("*", font_family=FONT_BODY, size="2", weight="bold", color="#EF4444"),
                        spacing="1",
                        align_items="center",
                    ),
                    rx.select(
                        ["Objective", "Subjective", "Hybrid"],
                        placeholder="Select Question Type",
                        value=FacilitatorState.new_question_type,
                        on_change=FacilitatorState.set_new_question_type,
                        width="100%",
                        size="2",
                        font_family=FONT_BODY,
                    ),
                    rx.text(
                        "Objective = MCQ only · Subjective = written only · Hybrid = both",
                        font_family=FONT_BODY,
                        size="1",
                        color=COLORS["slate"],
                    ),
                    spacing="1",
                    width="100%",
                    align_items="start",
                ),

                # ── Test Date ───────────────────────────────────────────
                rx.vstack(
                    rx.hstack(
                        rx.text("Test Date", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("*", font_family=FONT_BODY, size="2", weight="bold", color="#EF4444"),
                        spacing="1",
                        align_items="center",
                    ),
                    rx.input(
                        rx.input.slot(
                            rx.icon("calendar", size=16, color=COLORS["slate"]),
                        ),
                        type="date",
                        value=FacilitatorState.new_test_date,
                        min=FacilitatorState.min_test_date,
                        on_change=FacilitatorState.set_new_test_date,
                        width="100%",
                        size="2",
                        font_family=FONT_BODY,
                    ),
                    spacing="1",
                    width="100%",
                    align_items="start",
                ),

                # ── Test Timing ─────────────────────────────────────────
                rx.vstack(
                    rx.text("Test Timing", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                    rx.hstack(
                        # Start Time
                        time_picker_combobox(
                            label="Start Time",
                            value=FacilitatorState.new_test_start_time,
                            on_change=FacilitatorState.set_new_test_start_time,
                            is_open=FacilitatorState.start_time_dropdown_open,
                            on_toggle=FacilitatorState.toggle_start_time_dropdown,
                            on_open=FacilitatorState.open_start_time_dropdown,
                            search_value=FacilitatorState.start_time_search,
                            on_search_change=FacilitatorState.set_start_time_search,
                            options=FacilitatorState.filtered_start_time_options,
                            on_select=FacilitatorState.select_start_time,
                            on_clear=FacilitatorState.clear_start_time,
                            on_clear_search=FacilitatorState.clear_start_time_search,
                            on_blur=FacilitatorState.validate_start_time,
                            error=FacilitatorState.start_time_error,
                            close_all=FacilitatorState.close_time_dropdowns,
                        ),
                        # End Time
                        time_picker_combobox(
                            label="End Time",
                            value=FacilitatorState.new_test_end_time,
                            on_change=FacilitatorState.set_new_test_end_time,
                            is_open=FacilitatorState.end_time_dropdown_open,
                            on_toggle=FacilitatorState.toggle_end_time_dropdown,
                            on_open=FacilitatorState.open_end_time_dropdown,
                            search_value=FacilitatorState.end_time_search,
                            on_search_change=FacilitatorState.set_end_time_search,
                            options=FacilitatorState.filtered_end_time_options,
                            on_select=FacilitatorState.select_end_time,
                            on_clear=FacilitatorState.clear_end_time,
                            on_clear_search=FacilitatorState.clear_end_time_search,
                            on_blur=FacilitatorState.validate_end_time,
                            error=FacilitatorState.end_time_error,
                            close_all=FacilitatorState.close_time_dropdowns,
                        ),
                        spacing="3",
                        width="100%",
                        align_items="start",
                    ),
                    spacing="2",
                    width="100%",
                    align_items="start",
                ),


                # ── Info Callout ────────────────────────────────────────
                rx.box(
                    rx.hstack(
                        rx.icon("info", size=18, color=COLORS["primary"], flex_shrink=0),
                        rx.text(
                            "After creating the test, you can upload the Question Paper and Answer Key from the test management page.",
                            font_family=FONT_BODY,
                            size="1",
                            color=COLORS["primary"],
                            weight="medium",
                            line_height="1.4",
                        ),
                        spacing="2",
                        align_items="center",
                    ),
                    background="#F5F3FF",
                    border="1px solid #E9D5FF",
                    border_radius="10px",
                    padding="0.8em 1em",
                    width="100%",
                ),

                # ── Actions ─────────────────────────────────────────────
                rx.hstack(
                    rx.spacer(),
                    rx.button(
                        "Cancel",
                        variant="outline",
                        color_scheme="gray",
                        on_click=FacilitatorState.close_add_test_modal,
                        font_family=FONT_BODY,
                        size="2",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        cursor="pointer",
                    ),
                    rx.button(
                        "Create Test",
                        on_click=FacilitatorState.create_new_test,
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        size="2",
                        border_radius="8px",
                        _hover={"background": COLORS["primary_hover"]},
                        cursor="pointer",
                    ),
                    spacing="3",
                    width="100%",
                    align_items="center",
                    padding_top="0.5em",
                ),

                spacing="4",
                width="100%",
            ),
            style={"maxWidth": "540px", "width": "92vw", "padding": "1.8em", "borderRadius": "16px"},
        ),
        open=FacilitatorState.show_add_test_modal,
        on_open_change=FacilitatorState.set_show_add_test_modal,
    )


# ──────────────────────────────────────────────────────────────────────────────
# Workspace page
# ──────────────────────────────────────────────────────────────────────────────

def qp_upload_dialog() -> rx.Component:
    """Dialog modal for uploading or replacing question paper for the selected test."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                rx.hstack(
                    rx.vstack(
                        rx.dialog.title(
                            rx.cond(
                                FacilitatorState.has_current_test_qp,
                                "Replace Question Paper",
                                "Upload Question Paper",
                            ),
                            font_family=FONT_DISPLAY,
                            size="4",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.dialog.description(
                            rx.hstack(
                                rx.text("Assessment: ", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
                                rx.text(FacilitatorState.selected_assessment_name, font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                                rx.text(" • Test: ", font_family=FONT_BODY, size="2", color=COLORS["slate"]),
                                rx.text(FacilitatorState.selected_test_name, font_family=FONT_BODY, size="2", weight="bold", color=COLORS["primary"]),
                                spacing="1",
                                align_items="center",
                            ),
                        ),
                        spacing="1",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon_button(
                            rx.icon("x", size=18),
                            variant="ghost",
                            color_scheme="gray",
                            size="2",
                            cursor="pointer",
                            on_click=FacilitatorState.cancel_replacing_qp,
                        ),
                    ),
                    width="100%",
                    align_items="start",
                    padding_bottom="0.5em",
                ),
                active_test_dropzone_card(),
                spacing="3",
                width="100%",
            ),
            style={"maxWidth": "620px", "width": "92vw", "padding": "1.8em", "borderRadius": "16px"},
        ),
        open=FacilitatorState.is_replacing_qp,
        on_open_change=FacilitatorState.set_is_replacing_qp,
    )


def qp_validation_result_dialog() -> rx.Component:
    """Centered validation-result popup modal displayed after Question Paper upload."""
    is_success = FacilitatorState.qp_validation_status == "success"

    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Status icon badge (✓ or ✕)
                rx.box(
                    rx.cond(
                        is_success,
                        rx.icon("check", size=28, color="#059669", stroke_width=2.5),
                        rx.icon("x", size=28, color="#DC2626", stroke_width=2.5),
                    ),
                    background=rx.cond(is_success, COLORS["success_soft"], COLORS["danger_soft"]),
                    border=rx.cond(is_success, "1px solid #A6F4C5", "1px solid #FECACA"),
                    width="60px",
                    height="60px",
                    border_radius="50%",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                    margin_bottom="0.2em",
                ),
                # Title
                rx.dialog.title(
                    rx.cond(
                        is_success,
                        "Question Paper Uploaded Successfully",
                        "Invalid Question Paper Format",
                    ),
                    font_family=FONT_DISPLAY,
                    size="4",
                    weight="bold",
                    color=COLORS["ink"],
                    text_align="center",
                ),
                # Description
                rx.dialog.description(
                    rx.cond(
                        is_success,
                        rx.text(
                            "Your question paper is in the correct format.",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                            text_align="center",
                        ),
                        rx.vstack(
                            rx.text(
                                "The uploaded question paper is not in the correct format.",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["slate"],
                                text_align="center",
                            ),
                            rx.text(
                                "Please upload the correct format.",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["slate"],
                                text_align="center",
                            ),
                            spacing="1",
                            align_items="center",
                        ),
                    ),
                    text_align="center",
                    width="100%",
                ),
                # Action Button
                rx.button(
                    "OK",
                    on_click=FacilitatorState.close_qp_validation_popup,
                    size="3",
                    width="100%",
                    background=COLORS["primary"],
                    color="white",
                    font_family=FONT_BODY,
                    font_weight="600",
                    border_radius="10px",
                    cursor="pointer",
                    _hover={"background": COLORS["primary_hover"]},
                    margin_top="0.8em",
                ),
                spacing="3",
                align_items="center",
                width="100%",
            ),
            style={
                "maxWidth": "420px",
                "width": "90vw",
                "padding": "2.2em 2em 1.8em",
                "borderRadius": "16px",
                "textAlign": "center",
                "backgroundColor": COLORS["surface"],
                "boxShadow": "0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 8px 10px -6px rgba(0, 0, 0, 0.05)",
            },
        ),
        open=FacilitatorState.qp_validation_popup_open,
        on_open_change=FacilitatorState.set_qp_validation_popup_open,
    )


def lock_test_confirmation_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                rx.dialog.title("Lock Test"),
                rx.text(
                    "Lock this test? You will no longer be able to edit, delete, upload, or replace its content.",
                    font_family=FONT_BODY,
                    size="2",
                    color=COLORS["slate"],
                ),
                rx.hstack(
                    rx.dialog.close(
                        rx.button(
                            "Cancel",
                            variant="outline",
                            disabled=FacilitatorState.lock_test_request_in_progress,
                            on_click=FacilitatorState.set_show_lock_test_confirmation(False),
                        ),
                    ),
                    rx.button(
                        rx.cond(FacilitatorState.lock_test_request_in_progress, "Locking...", "Lock Test"),
                        on_click=FacilitatorState.confirm_lock_test,
                        disabled=FacilitatorState.lock_test_request_in_progress,
                        color_scheme="red",
                    ),
                    justify="end",
                    width="100%",
                    padding_top="1em",
                ),
                spacing="3",
                width="100%",
            ),
            max_width="480px",
            padding="1.5em",
            border_radius="12px",
        ),
        open=FacilitatorState.show_lock_test_confirmation,
        on_open_change=FacilitatorState.set_show_lock_test_confirmation,
    )


def assessment_workspace_page() -> rx.Component:
    content = rx.vstack(
        rx.match(
            FacilitatorState.active_workspace_tab,
            ("tests", tests_tab()),
            ("question_paper", tests_tab()),
            ("evaluation", evaluation_tab()),
            ("weightage", weightage_tab()),
            ("results", results_tab()),
            # Fallback
            tests_tab(),
        ),
        qp_preview_dialog(),
        qp_upload_dialog(),
        qp_validation_result_dialog(),
        add_new_test_dialog(),
        lock_test_confirmation_dialog(),
        spacing="0",
        width="100%",
        align_items="stretch",
    )

    return facilitator_shell(
        active="assessments",
        title=FacilitatorState.selected_assessment_name,
        subtitle="Assessment workspace",
        content=content,
    )
