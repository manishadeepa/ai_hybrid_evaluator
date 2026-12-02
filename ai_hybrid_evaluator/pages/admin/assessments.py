"""Assessments page â€” list + Add / Edit / Delete Assessment + Tests Management & Details (mock data)."""

import reflex as rx
from ai_hybrid_evaluator.components.layout.dashboard_shell import admin_shell
from ai_hybrid_evaluator.state.admin_state import AdminState
from ai_hybrid_evaluator.models.models import Candidate, Facilitator
from ai_hybrid_evaluator.theme import COLORS, FONT_BODY


def test_chip(assessment_index: int, test_name: str) -> rx.Component:
    """Clickable test badge shown directly under the assessment name."""
    return rx.badge(
        rx.icon("file-text", size=11),
        test_name,
        color_scheme="indigo",
        variant="soft",
        size="1",
        cursor="pointer",
        font_family=FONT_BODY,
        on_click=AdminState.open_test_details(assessment_index, test_name),
        _hover={"background": COLORS["primary_soft"], "color": COLORS["primary"]},
    )


def final_test_chip(assessment_index: int, final_test_name: str) -> rx.Component:
    """Clickable final test badge shown directly under the assessment name."""
    return rx.badge(
        rx.icon("award", size=11),
        final_test_name,
        color_scheme="amber",
        variant="soft",
        size="1",
        cursor="pointer",
        font_family=FONT_BODY,
        on_click=AdminState.open_test_details(assessment_index, final_test_name),
        _hover={"background": "#FEF3C7", "color": "#B45309"},
    )


def facilitator_response_badge(approval_status: str) -> rx.Component:
    """Shows the facilitator's Approve/Decline response for the admin to see."""
    approved_badge = rx.hstack(
        rx.icon("circle-check", size=13, color="#027A48"),
        rx.text("Approved", font_family=FONT_BODY, size="1", weight="medium", color="#027A48"),
        spacing="1",
        align_items="center",
        background="#ECFDF3",
        border="1px solid #A6F4C5",
        padding="0.3em 0.7em",
        border_radius="999px",
    )
    declined_badge = rx.hstack(
        rx.icon("circle-x", size=13, color="#991B1B"),
        rx.text("Declined", font_family=FONT_BODY, size="1", weight="medium", color="#991B1B"),
        spacing="1",
        align_items="center",
        background="#FEF2F2",
        border="1px solid #FECACA",
        padding="0.3em 0.7em",
        border_radius="999px",
    )
    approval_pending_badge = rx.hstack(
        rx.icon("clock", size=13, color="#B45309"),
        rx.text("Approval Pending", font_family=FONT_BODY, size="1", weight="medium", color="#B45309"),
        spacing="1",
        align_items="center",
        background="#FFFBEB",
        border="1px solid #FDE68A",
        padding="0.3em 0.7em",
        border_radius="999px",
    )
    return rx.match(
        approval_status,
        ("approved", approved_badge),
        ("Approved", approved_badge),
        ("declined", declined_badge),
        ("Declined", declined_badge),
        # Default — pending / awaiting
        approval_pending_badge,
    )


def _approval_facilitator_row(item: dict) -> rx.Component:
    """Single facilitator row inside the Facilitator Approval Status dialog."""
    num = item["num"]
    name = item["name"]
    status = item["status"]
    approved_badge = rx.hstack(
        rx.icon("circle-check", size=12, color="#027A48"),
        rx.text("Approved", font_family=FONT_BODY, size="1", weight="medium", color="#027A48"),
        spacing="1",
        align_items="center",
        background="#ECFDF3",
        border="1px solid #A6F4C5",
        padding="0.25em 0.65em",
        border_radius="999px",
    )
    pending_badge = rx.hstack(
        rx.icon("clock", size=12, color="#B45309"),
        rx.text("Approval Pending", font_family=FONT_BODY, size="1", weight="medium", color="#B45309"),
        spacing="1",
        align_items="center",
        background="#FFFBEB",
        border="1px solid #FDE68A",
        padding="0.25em 0.65em",
        border_radius="999px",
    )
    declined_badge = rx.hstack(
        rx.icon("circle-x", size=12, color="#991B1B"),
        rx.text("Declined", font_family=FONT_BODY, size="1", weight="medium", color="#991B1B"),
        spacing="1",
        align_items="center",
        background="#FEF2F2",
        border="1px solid #FECACA",
        padding="0.25em 0.65em",
        border_radius="999px",
    )
    return rx.table.row(
        rx.table.cell(
            rx.text(num.to_string(), font_family=FONT_BODY, size="2", color=COLORS["slate"]),
        ),
        rx.table.cell(
            rx.text(name, font_family=FONT_BODY, size="2", color=COLORS["ink"], weight="medium"),
        ),
        rx.table.cell(
            rx.match(
                status,
                ("approved", approved_badge),
                ("Approved", approved_badge),
                ("declined", declined_badge),
                ("Declined", declined_badge),
                pending_badge,
            ),
        ),
    )


def facilitator_approval_dialog() -> rx.Component:
    """Facilitator Approval Status dialog — opened by clicking the Facilitator Response badge."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.box(
                        rx.icon("users", size=20, color="#6941C6"),
                        background="#F4EBFF",
                        padding="0.5em",
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.vstack(
                        rx.text(
                            "Facilitator Approval Status",
                            font_family=FONT_BODY,
                            size="3",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            "View the approval status of all facilitators for this assessment.",
                            font_family=FONT_BODY,
                            size="1",
                            color=COLORS["slate"],
                        ),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.dialog.close(
                        rx.icon(
                            "x",
                            size=18,
                            color=COLORS["slate"],
                            cursor="pointer",
                            _hover={"color": COLORS["ink"]},
                            on_click=AdminState.close_facilitator_approval_dialog,
                        ),
                    ),
                    spacing="3",
                    align_items="center",
                    width="100%",
                ),
                # Assessment Name Row
                rx.box(
                    rx.hstack(
                        rx.text(
                            "Assessment Name",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                            weight="medium",
                            min_width="140px",
                        ),
                        rx.text(
                            AdminState.approval_dialog_assessment_name,
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        spacing="4",
                        align_items="center",
                        width="100%",
                    ),
                    background=COLORS["canvas"],
                    border=f"1px solid {COLORS['line']}",
                    border_radius="8px",
                    padding="0.75em 1em",
                    width="100%",
                ),
                # Facilitators Table
                rx.vstack(
                    rx.hstack(
                        rx.text(
                            "Facilitators (",
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            AdminState.approval_dialog_facilitators.length().to_string(),
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            ")",
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        spacing="0",
                    ),
                    rx.box(
                        rx.table.root(
                            rx.table.header(
                                rx.table.row(
                                    rx.table.column_header_cell(
                                        rx.text("#", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Facilitator Name", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    ),
                                    rx.table.column_header_cell(
                                        rx.text("Approval Status", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                                    ),
                                ),
                            ),
                            rx.table.body(
                                rx.foreach(
                                    AdminState.approval_dialog_facilitators,
                                    _approval_facilitator_row,
                                ),
                            ),
                            width="100%",
                        ),
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        overflow="hidden",
                        width="100%",
                    ),
                    spacing="2",
                    align_items="start",
                    width="100%",
                ),
                # Close button row
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Close",
                            on_click=AdminState.close_facilitator_approval_dialog,
                            variant="outline",
                            color=COLORS["ink"],
                            background=COLORS["surface"],
                            border=f"1px solid {COLORS['line']}",
                            font_family=FONT_BODY,
                            _hover={"background": COLORS["canvas"]},
                        ),
                    ),
                    width="100%",
                ),
                spacing="4",
                width="100%",
            ),
            style={"maxWidth": "560px"},
        ),
        open=AdminState.show_facilitator_approval_dialog,
        on_open_change=AdminState.set_show_facilitator_approval_dialog,
    )


def assessment_status_badge(status: str) -> rx.Component:
    """Shows the assessment status badge: Not Completed, In Progress, or Completed."""
    in_progress_badge = rx.hstack(
        rx.icon("loader-circle", size=13, color="#175CD3"),
        rx.text("In Progress", font_family=FONT_BODY, size="1", weight="medium", color="#175CD3"),
        spacing="1",
        align_items="center",
        background="#EFF8FF",
        border="1px solid #B2DDFF",
        padding="0.3em 0.7em",
        border_radius="999px",
    )
    completed_badge = rx.hstack(
        rx.icon("circle-check", size=13, color="#027A48"),
        rx.text("Completed", font_family=FONT_BODY, size="1", weight="medium", color="#027A48"),
        spacing="1",
        align_items="center",
        background="#ECFDF3",
        border="1px solid #A6F4C5",
        padding="0.3em 0.7em",
        border_radius="999px",
    )
    not_completed_badge = rx.hstack(
        rx.icon("clock", size=13, color="#B45309"),
        rx.text("Not Completed", font_family=FONT_BODY, size="1", weight="medium", color="#B45309"),
        spacing="1",
        align_items="center",
        background="#FFFBEB",
        border="1px solid #FDE68A",
        padding="0.3em 0.7em",
        border_radius="999px",
    )
    return rx.match(
        status,
        ("In Progress", in_progress_badge),
        ("in_progress", in_progress_badge),
        ("Active", in_progress_badge),
        ("Completed", completed_badge),
        ("completed", completed_badge),
        ("Pending", not_completed_badge),
        ("pending", not_completed_badge),
        # Default — Not Completed
        not_completed_badge,
    )


def assessment_row(a: dict, idx: int) -> rx.Component:
    return rx.table.row(
        # 1. Assessment
        rx.table.cell(
            rx.vstack(
                rx.text(
                    a["name"],
                    font_family=FONT_BODY,
                    color=COLORS["ink"],
                    weight="bold",
                    size="3",
                ),
                spacing="1",
                align_items="start",
            )
        ),
        # 2. Facilitator
        rx.table.cell(
            rx.cond(
                a["facilitator_names"].length() > 0,
                rx.text(
                    a["facilitator_names"].join(", "),
                    font_family=FONT_BODY, color=COLORS["slate"], size="2",
                ),
                rx.text(a["facilitator_name"], font_family=FONT_BODY, color=COLORS["slate"]),
            )
        ),
        # 3. Candidates
        rx.table.cell(
            rx.text(
                a["assigned_candidates"].length().to_string() + " candidates",
                font_family=FONT_BODY, color=COLORS["slate"], size="2",
            ),
        ),

        rx.table.cell(
            rx.hstack(
                rx.button(
                    rx.icon("pencil", size=14),
                    "Edit",
                    on_click=AdminState.open_edit_assessment(idx),
                    size="1",
                    variant="outline",
                    color=COLORS["ink"],
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['line']}",
                    font_family=FONT_BODY,
                    _hover={"background": COLORS["canvas"]},
                ),
                rx.button(
                    rx.icon("trash-2", size=14),
                    "Delete",
                    on_click=AdminState.open_delete_assessment(idx),
                    size="1",
                    color=COLORS["danger"],
                    background="#FEE4E2",
                    border="1px solid #FDA29B",
                    font_family=FONT_BODY,
                    _hover={"background": "#FECDCA"},
                ),
                rx.button(
                    rx.icon("message-square", size=14),
                    "Feedback",
                    on_click=AdminState.open_feedback_dialog(idx),
                    size="1",
                    color=COLORS["primary"],
                    background=COLORS["primary_soft"],
                    border=f"1px solid {COLORS['primary_light']}",
                    font_family=FONT_BODY,
                    _hover={"background": COLORS["primary_light"]},
                ),
                spacing="2",
                justify="center",
                width="100%",
            ),
            justify="center",
            align="center",
        ),
        # 7. Facilitator Response — clickable badge opens Approval Status dialog
        rx.table.cell(
            rx.box(
                facilitator_response_badge(a.get("approval_status", "pending")),
                cursor="pointer",
                on_click=AdminState.open_facilitator_approval_dialog(idx),
                _hover={"opacity": "0.8"},
                display="inline-flex",
            ),
        ),
        # 8. Status (Not Completed / In Progress / Completed)
        rx.table.cell(
            assessment_status_badge(a.get("status", "Pending")),
        ),
    )



# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Searchable Facilitator Items & Dropdowns
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def add_facilitator_item(f: Facilitator) -> rx.Component:
    is_selected = AdminState.new_assessment_facilitator_ids.contains(f["emp_id"])
    return rx.box(
        rx.hstack(
            rx.box(
                rx.checkbox(
                    checked=is_selected,
                    on_change=AdminState.toggle_add_facilitator(f["emp_id"]),
                    color_scheme="indigo",
                    size="2",
                ),
                on_click=rx.stop_propagation,
            ),
            rx.vstack(
                rx.text(f["name"], font_family=FONT_BODY, color=COLORS["ink"], size="2", weight="medium"),
                rx.text(f["emp_id"] + " Â· " + f["email"], font_family=FONT_BODY, color=COLORS["slate"], size="1"),
                spacing="0", align_items="start",
                flex="1",
                width="100%",
            ),
            width="100%",
            align_items="center",
            spacing="3",
        ),
        padding="0.5em 0.6em",
        border_radius="6px",
        cursor="pointer",
        background=rx.cond(is_selected, COLORS["primary_soft"], "transparent"),
        _hover={"background": rx.cond(is_selected, COLORS["primary_soft"], COLORS["canvas"])},
        on_click=AdminState.toggle_add_facilitator(f["emp_id"]),
        width="100%",
    )


def edit_facilitator_item(f: Facilitator) -> rx.Component:
    is_selected = AdminState.edit_assessment_facilitator_ids.contains(f["emp_id"])
    return rx.box(
        rx.hstack(
            rx.box(
                rx.checkbox(
                    checked=is_selected,
                    on_change=AdminState.toggle_edit_facilitator(f["emp_id"]),
                    color_scheme="indigo",
                    size="2",
                ),
                on_click=rx.stop_propagation,
            ),
            rx.vstack(
                rx.text(f["name"], font_family=FONT_BODY, color=COLORS["ink"], size="2", weight="medium"),
                rx.text(f["emp_id"] + " Â· " + f["email"], font_family=FONT_BODY, color=COLORS["slate"], size="1"),
                spacing="0", align_items="start",
                flex="1",
                width="100%",
            ),
            width="100%",
            align_items="center",
            spacing="3",
        ),
        padding="0.5em 0.6em",
        border_radius="6px",
        cursor="pointer",
        background=rx.cond(is_selected, COLORS["primary_soft"], "transparent"),
        _hover={"background": rx.cond(is_selected, COLORS["primary_soft"], COLORS["canvas"])},
        on_click=AdminState.toggle_edit_facilitator(f["emp_id"]),
        width="100%",
    )


def add_facilitator_select() -> rx.Component:
    """Searchable multi-select facilitator control for Create Assessment."""
    return rx.vstack(
        rx.hstack(
            rx.cond(
                AdminState.new_assessment_facilitator_ids.length() == 0,
                rx.text("Select Facilitators", font_family=FONT_BODY, size="2", color=COLORS["placeholder"]),
                rx.text(AdminState.selected_add_facilitators_label, font_family=FONT_BODY, size="2", color=COLORS["ink"], weight="medium"),
            ),
            rx.spacer(),
            rx.icon(
                rx.cond(AdminState.show_add_facilitator_dropdown, "chevron-up", "chevron-down"),
                size=15, color=COLORS["slate"],
            ),
            width="100%",
            align_items="center",
            padding="0.5em 0.75em",
            border=f"1px solid {COLORS['line']}",
            border_radius="8px",
            cursor="pointer",
            background=COLORS["surface"],
            on_click=AdminState.toggle_add_facilitator_dropdown,
            _hover={"border_color": COLORS["primary"]},
        ),
        rx.cond(
            AdminState.show_add_facilitator_dropdown,
            rx.box(
                rx.vstack(
                    rx.hstack(
                        rx.icon("search", size=14, color=COLORS["slate"]),
                        rx.input(
                            placeholder="Search facilitators...",
                            value=AdminState.add_facilitator_search,
                            on_change=AdminState.set_add_facilitator_search,
                            size="1",
                            variant="surface",
                            width="100%",
                            font_family=FONT_BODY,
                        ),
                        align_items="center",
                        padding="0.4em 0.5em",
                        border_bottom=f"1px solid {COLORS['line']}",
                        width="100%",
                        spacing="2",
                    ),
                    rx.cond(
                        AdminState.filtered_add_facilitators.length() == 0,
                        rx.text("No facilitators found", font_family=FONT_BODY, size="2", color=COLORS["slate"], padding="0.8em", text_align="center"),
                        rx.box(
                            rx.foreach(AdminState.filtered_add_facilitators, add_facilitator_item),
                            max_height="180px",
                            overflow_y="auto",
                            width="100%",
                            padding="0.3em",
                        ),
                    ),
                    spacing="0",
                    width="100%",
                ),
                border=f"1px solid {COLORS['line']}",
                border_radius="8px",
                width="100%",
                background=COLORS["surface"],
                box_shadow="0 4px 12px rgba(0,0,0,0.08)",
            ),
        ),
        spacing="1",
        width="100%",
        align_items="stretch",
    )


def edit_facilitator_select() -> rx.Component:
    """Searchable multi-select facilitator control for Edit Assessment."""
    return rx.vstack(
        rx.hstack(
            rx.cond(
                AdminState.edit_assessment_facilitator_ids.length() == 0,
                rx.text("Select Facilitators", font_family=FONT_BODY, size="2", color=COLORS["placeholder"]),
                rx.text(AdminState.selected_edit_facilitators_label, font_family=FONT_BODY, size="2", color=COLORS["ink"], weight="medium"),
            ),
            rx.spacer(),
            rx.icon(
                rx.cond(AdminState.show_edit_facilitator_dropdown, "chevron-up", "chevron-down"),
                size=15, color=COLORS["slate"],
            ),
            width="100%",
            align_items="center",
            padding="0.5em 0.75em",
            border=f"1px solid {COLORS['line']}",
            border_radius="8px",
            cursor="pointer",
            background=COLORS["surface"],
            on_click=AdminState.toggle_edit_facilitator_dropdown,
            _hover={"border_color": COLORS["primary"]},
        ),
        rx.cond(
            AdminState.show_edit_facilitator_dropdown,
            rx.box(
                rx.vstack(
                    rx.hstack(
                        rx.icon("search", size=14, color=COLORS["slate"]),
                        rx.input(
                            placeholder="Search facilitators...",
                            value=AdminState.edit_facilitator_search,
                            on_change=AdminState.set_edit_facilitator_search,
                            size="1",
                            variant="surface",
                            width="100%",
                            font_family=FONT_BODY,
                        ),
                        align_items="center",
                        padding="0.4em 0.5em",
                        border_bottom=f"1px solid {COLORS['line']}",
                        width="100%",
                        spacing="2",
                    ),
                    rx.cond(
                        AdminState.filtered_edit_facilitators.length() == 0,
                        rx.text("No facilitators found", font_family=FONT_BODY, size="2", color=COLORS["slate"], padding="0.8em", text_align="center"),
                        rx.box(
                            rx.foreach(AdminState.filtered_edit_facilitators, edit_facilitator_item),
                            max_height="180px",
                            overflow_y="auto",
                            width="100%",
                            padding="0.3em",
                        ),
                    ),
                    spacing="0",
                    width="100%",
                ),
                border=f"1px solid {COLORS['line']}",
                border_radius="8px",
                width="100%",
                background=COLORS["surface"],
                box_shadow="0 4px 12px rgba(0,0,0,0.08)",
            ),
        ),
        spacing="1",
        width="100%",
        align_items="stretch",
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Candidate Checkbox Rows
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def add_candidate_checkbox_row(c: Candidate) -> rx.Component:
    is_selected = AdminState.new_assessment_candidate_ids.contains(c["emp_id"])
    return rx.box(
        rx.hstack(
            rx.box(
                rx.checkbox(
                    checked=is_selected,
                    on_change=AdminState.toggle_new_assessment_candidate(c["emp_id"]),
                    color_scheme="indigo",
                    size="2",
                ),
                on_click=rx.stop_propagation,
            ),
            rx.vstack(
                rx.text(c["name"], font_family=FONT_BODY, color=COLORS["ink"], size="2", weight="medium"),
                rx.text(c["emp_id"] + " Â· " + c["email"], font_family=FONT_BODY, color=COLORS["slate"], size="1"),
                spacing="0", align_items="start",
                flex="1",
                width="100%",
            ),
            spacing="3", align_items="center", width="100%",
        ),
        padding="0.5em 0.5em",
        border_radius="6px",
        border_bottom=f"1px solid {COLORS['line']}",
        cursor="pointer",
        background=rx.cond(is_selected, COLORS["primary_soft"], "transparent"),
        _hover={"background": rx.cond(is_selected, COLORS["primary_soft"], COLORS["canvas"])},
        on_click=AdminState.toggle_new_assessment_candidate(c["emp_id"]),
        width="100%",
    )


def edit_candidate_checkbox_row(c: Candidate) -> rx.Component:
    is_selected = AdminState.edit_assessment_candidate_ids.contains(c["emp_id"])
    return rx.box(
        rx.hstack(
            rx.box(
                rx.checkbox(
                    checked=is_selected,
                    on_change=AdminState.toggle_edit_assessment_candidate(c["emp_id"]),
                    color_scheme="indigo",
                    size="2",
                ),
                on_click=rx.stop_propagation,
            ),
            rx.vstack(
                rx.text(c["name"], font_family=FONT_BODY, color=COLORS["ink"], size="2", weight="medium"),
                rx.text(c["emp_id"] + " Â· " + c["email"], font_family=FONT_BODY, color=COLORS["slate"], size="1"),
                spacing="0", align_items="start",
                flex="1",
                width="100%",
            ),
            spacing="3", align_items="center", width="100%",
        ),
        padding="0.5em 0.5em",
        border_radius="6px",
        border_bottom=f"1px solid {COLORS['line']}",
        cursor="pointer",
        background=rx.cond(is_selected, COLORS["primary_soft"], "transparent"),
        _hover={"background": rx.cond(is_selected, COLORS["primary_soft"], COLORS["canvas"])},
        on_click=AdminState.toggle_edit_assessment_candidate(c["emp_id"]),
        width="100%",
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Type of Test / Assessment Tests Dialog (Add / Remove Tests)
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def test_card(item: dict) -> rx.Component:
    test_name = item["name"]
    test_date = item["date"]
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon("file-text", size=16, color=COLORS["primary"]),
                background=COLORS["primary_soft"],
                padding="0.5em",
                border_radius="8px",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.text(
                test_name,
                font_family=FONT_BODY,
                size="2",
                weight="bold",
                color=COLORS["ink"],
            ),
            rx.cond(
                item["is_locked"],
                rx.badge("Locked · View only", color_scheme="gray", variant="soft", size="1"),
            ),
            rx.spacer(),
            # Date picker
            rx.vstack(
                rx.text("Date", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                rx.input(
                    type="date",
                    value=test_date,
                    min=AdminState.min_test_date,
                    on_change=lambda v: AdminState.set_test_date(test_name, v),
                    disabled=item["is_locked"],
                    size="1",
                    width="160px",
                    font_family=FONT_BODY,
                ),
                spacing="1",
                align_items="start",
            ),
            rx.button(
                rx.icon("trash-2", size=13),
                on_click=AdminState.remove_test_from_selected_assessment(test_name),
                disabled=item["is_locked"],
                size="1",
                variant="ghost",
                color=COLORS["danger"],
                _hover={"background": "#FEE4E2"},
            ),
            width="100%",
            align_items="center",
        ),
        padding="0.75em 1em",
        border=f"1px solid {COLORS['line']}",
        border_radius="10px",
        background=COLORS["surface"],
        width="100%",
    )


def assessment_tests_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(
                rx.hstack(
                    rx.icon("layers", size=20, color=COLORS["primary"]),
                    rx.text(
                        AdminState.current_tests_assessment_name + " â€” Type of Test",
                        font_family=FONT_BODY,
                        color=COLORS["ink"],
                    ),
                    spacing="2",
                    align_items="center",
                )
            ),
            rx.dialog.description(
                "Configure formative tests and the main summative test for this assessment.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY, padding_bottom="1.2em",
            ),
            rx.vstack(
                # â”€â”€ Formative Tests Section â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.hstack(
                    rx.vstack(
                        rx.text("Formative Tests", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("Tests administered progressively before the summative evaluation.", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                        spacing="0",
                        align_items="start",
                    ),
                    rx.spacer(),
                    rx.button(
                        rx.icon("plus", size=14),
                        "Add Test",
                        on_click=AdminState.add_test_to_selected_assessment,
                        size="1",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                    ),
                    width="100%",
                    align_items="center",
                    padding_bottom="0.5em",
                ),
                rx.cond(
                    AdminState.current_assessment_tests_with_dates.length() == 0,
                    rx.box(
                        rx.text("No formative tests added yet. Click '+ Add Test' to add Formative 1.", font_family=FONT_BODY, size="1", color=COLORS["slate"], text_align="center", padding="1em"),
                        border=f"1px dashed {COLORS['line']}",
                        border_radius="8px",
                        width="100%",
                        margin_y="0.4em",
                    ),
                    rx.vstack(
                        rx.foreach(AdminState.current_assessment_tests_with_dates, test_card),
                        spacing="2",
                        width="100%",
                        max_height="220px",
                        overflow_y="auto",
                        padding_right="0.2em",
                    ),
                ),

                # â”€â”€ Divider â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.box(height="1px", background=COLORS["line"], width="100%", margin="0.8em 0"),

                # â”€â”€ Summative Test Section â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.vstack(
                    rx.text("Summative Test", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                    rx.text("The one main comprehensive summative evaluation test.", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                    spacing="0",
                    align_items="start",
                    padding_bottom="0.5em",
                    width="100%",
                ),
                rx.box(
                    rx.hstack(
                        rx.box(
                            rx.icon("award", size=20, color="#B45309"),
                            background="#FEF3C7",
                            padding="0.6em",
                            border_radius="10px",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        rx.text(
                            AdminState.current_assessment_final_test,
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.cond(
                            AdminState.current_assessment_final_test_is_locked,
                            rx.badge("Locked · View only", color_scheme="gray", variant="soft", size="1"),
                        ),
                        rx.spacer(),
                        # Date picker for Summative Test
                        rx.vstack(
                            rx.text("Date", font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                            rx.input(
                                type="date",
                                value=AdminState.current_assessment_final_test_date,
                                min=AdminState.min_test_date,
                                on_change=lambda v: AdminState.set_test_date(AdminState.current_assessment_final_test, v),
                                disabled=AdminState.current_assessment_final_test_is_locked,
                                size="1",
                                width="160px",
                                font_family=FONT_BODY,
                            ),
                            spacing="1",
                            align_items="start",
                        ),
                        width="100%",
                        align_items="center",
                    ),
                    padding="0.85em 1em",
                    border="1px solid #FCD34D",
                    border_radius="10px",
                    background="#FFFDF5",
                    width="100%",
                ),
                spacing="1",
                width="100%",
                align_items="stretch",
            ),
            rx.hstack(
                rx.spacer(),
                rx.dialog.close(
                    rx.button(
                        "Done",
                        variant="solid",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                    )
                ),
                padding_top="1.4em",
                width="100%",
            ),
            style={"maxWidth": "480px"},
        ),
        open=AdminState.show_assessment_tests_dialog,
        on_open_change=AdminState.set_show_assessment_tests_dialog,
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Test Details / Updates Dialog (When Clicking a Test Badge)
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def test_details_candidate_row(c: Candidate) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon("user", size=14, color=COLORS["primary"]),
                background=COLORS["primary_soft"],
                padding="0.4em",
                border_radius="6px",
            ),
            rx.vstack(
                rx.text(c["name"], font_family=FONT_BODY, size="2", weight="medium", color=COLORS["ink"]),
                rx.text(c["emp_id"] + " Â· " + c["email"], font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                spacing="0",
                align_items="start",
            ),
            rx.spacer(),
            rx.badge("Enrolled", color_scheme="green", variant="soft", size="1"),
            width="100%",
            align_items="center",
        ),
        padding="0.5em 0.6em",
        border_bottom=f"1px solid {COLORS['line']}",
        width="100%",
    )


def test_details_facilitator_row(f: dict) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon("user-cog", size=18, color=COLORS["primary"]),
                background=COLORS["primary_soft"],
                padding="0.6em",
                border_radius="8px",
            ),
            rx.vstack(
                rx.text(
                    f["name"],
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                ),
                rx.text(
                    f["emp_id"].to(str) + " Â· " + f["email"].to(str),
                    font_family=FONT_BODY,
                    size="1",
                    color=COLORS["slate"],
                ),
                spacing="0",
                align_items="start",
            ),
            rx.spacer(),
            rx.badge("Active Facilitator", color_scheme="indigo", variant="soft", size="1"),
            width="100%",
            align_items="center",
        ),
        padding="0.75em 0.9em",
        border=f"1px solid {COLORS['line']}",
        border_radius="10px",
        background=COLORS["surface"],
        width="100%",
    )


def test_details_dialog() -> rx.Component:
    """Shows real-time updates and assignment details when clicking a test badge."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title(
                rx.hstack(
                    rx.cond(
                        AdminState.viewing_test_is_final,
                        rx.icon("award", size=20, color="#B45309"),
                        rx.icon("file-text", size=20, color=COLORS["primary"]),
                    ),
                    rx.text(
                        AdminState.viewing_test_assessment_name + " â€” " + AdminState.viewing_test_name,
                        font_family=FONT_BODY,
                        color=COLORS["ink"],
                        weight="bold",
                    ),
                    rx.cond(
                        AdminState.viewing_test_is_final,
                        rx.badge("Summative", color_scheme="amber", variant="soft", size="1"),
                        rx.badge("Formative", color_scheme="indigo", variant="soft", size="1"),
                    ),
                    rx.cond(
                        AdminState.viewing_test_is_locked,
                        rx.badge("Locked · View only", color_scheme="gray", variant="soft", size="1"),
                    ),
                    spacing="2",
                    align_items="center",
                )
            ),
            rx.dialog.description(
                "Test status, handling facilitator, and enrolled candidates list.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY, padding_bottom="1.2em",
            ),
            rx.vstack(
                # â”€â”€ Handling Facilitator Card(s) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.text("Facilitator Handling", size="2", weight="bold", color=COLORS["ink"], font_family=FONT_BODY),
                rx.vstack(
                    rx.foreach(AdminState.viewing_test_facilitators_list, test_details_facilitator_row),
                    spacing="2",
                    width="100%",
                ),

                # â”€â”€ Date & Stage Info â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.hstack(
                    rx.box(
                        rx.vstack(
                            rx.text("Scheduled Date", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                            rx.text(AdminState.viewing_test_date, font_family=FONT_BODY, size="2", weight="medium", color=COLORS["ink"]),
                            spacing="0",
                        ),
                        padding="0.6em 0.8em",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        background=COLORS["surface"],
                        flex="1",
                    ),
                    rx.box(
                        rx.vstack(
                            rx.text("Stage Type", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                            rx.cond(
                                AdminState.viewing_test_is_final,
                                rx.text("Summative Evaluation", font_family=FONT_BODY, size="2", weight="medium", color="#B45309"),
                                rx.text("Formative Assessment", font_family=FONT_BODY, size="2", weight="medium", color=COLORS["ink"]),
                            ),
                            spacing="0",
                        ),
                        padding="0.6em 0.8em",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        background=COLORS["surface"],
                        flex="1",
                    ),
                    rx.box(
                        rx.vstack(
                            rx.text("Question Paper", font_family=FONT_BODY, size="1", color=COLORS["slate"]),
                            rx.cond(
                                AdminState.viewing_test_has_qp,
                                rx.hstack(
                                    rx.icon("circle-check", size=13, color="#027A48"),
                                    rx.text(AdminState.viewing_test_qp_filename, font_family=FONT_BODY, size="2", weight="medium", color="#027A48", no_of_lines=1),
                                    spacing="1",
                                    align_items="center",
                                ),
                                rx.hstack(
                                    rx.icon("clock", size=13, color="#D97706"),
                                    rx.text("Question Paper Pending", font_family=FONT_BODY, size="2", weight="medium", color="#D97706"),
                                    spacing="1",
                                    align_items="center",
                                ),
                            ),
                            spacing="0",
                        ),
                        padding="0.6em 0.8em",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        background=COLORS["surface"],
                        flex="1.2",
                    ),
                    width="100%",
                    spacing="2",
                    padding_top="0.4em",
                ),

                # â”€â”€ Assigned Candidates Section â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.hstack(
                    rx.text("Assigned Candidates", size="2", weight="bold", color=COLORS["ink"], font_family=FONT_BODY),
                    rx.spacer(),
                    rx.text(
                        AdminState.viewing_test_candidates_list.length().to_string() + " candidate(s)",
                        font_family=FONT_BODY, size="1", color=COLORS["slate"],
                    ),
                    width="100%",
                    align_items="center",
                    padding_top="0.8em",
                ),
                rx.cond(
                    AdminState.viewing_test_candidates_list.length() == 0,
                    rx.text("No candidates assigned to this assessment.", font_family=FONT_BODY, size="2", color=COLORS["slate"], padding="0.8em", text_align="center"),
                    rx.box(
                        rx.foreach(AdminState.viewing_test_candidates_list, test_details_candidate_row),
                        max_height="180px",
                        overflow_y="auto",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        padding="0.2em 0.6em",
                        width="100%",
                        background=COLORS["surface"],
                    ),
                ),
                spacing="2",
                width="100%",
                align_items="stretch",
            ),
            rx.hstack(
                rx.spacer(),
                rx.dialog.close(
                    rx.button(
                        "Close",
                        variant="solid",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                    )
                ),
                padding_top="1.4em",
                width="100%",
            ),
            style={"maxWidth": "480px"},
        ),
        open=AdminState.show_test_details_dialog,
        on_open_change=AdminState.set_show_test_details_dialog,
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Add Assessment Dialog
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def add_assessment_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=16),
                "Create Assessment",
                background=COLORS["primary"],
                color="white",
                border_radius="8px",
                font_family=FONT_BODY,
                _hover={"background": COLORS["primary_hover"]},
            ),
        ),
        rx.dialog.content(
            rx.dialog.title("Create Assessment", font_family=FONT_BODY, color=COLORS["ink"]),
            rx.dialog.description(
                "Set up an assessment and assign it to a facilitator and candidates.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY, padding_bottom="1.2em",
            ),
            rx.vstack(
                # â”€â”€ 1. Assessment Name â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.text("Assessment Name", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY),
                rx.input(
                    placeholder="e.g. Q3 Technical Assessment",
                    value=AdminState.new_assessment_name,
                    on_change=AdminState.set_new_assessment_name,
                    width="100%",
                ),
                # â”€â”€ 2. Facilitator (Searchable) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.text("Facilitator", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                add_facilitator_select(),
                # â”€â”€ 4. Candidates (Searchable Multi-select) â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.text("Candidates", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.vstack(
                    # Trigger row â€” click to open/close the checkbox panel
                    rx.hstack(
                        rx.cond(
                            AdminState.new_assessment_candidate_ids.length() == 0,
                            rx.text("Select Candidates", font_family=FONT_BODY, size="2", color=COLORS["placeholder"]),
                            rx.text(
                                AdminState.new_assessment_candidate_ids.length().to_string() + " candidate(s) selected",
                                font_family=FONT_BODY, size="2", color=COLORS["ink"], weight="medium",
                            ),
                        ),
                        rx.spacer(),
                        rx.icon(
                            rx.cond(AdminState.show_add_candidate_dropdown, "chevron-up", "chevron-down"),
                            size=15, color=COLORS["slate"],
                        ),
                        width="100%",
                        align_items="center",
                        padding="0.5em 0.75em",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        cursor="pointer",
                        background=COLORS["surface"],
                        on_click=AdminState.toggle_add_candidate_dropdown,
                        _hover={"border_color": COLORS["primary"]},
                    ),
                    # Checkbox panel with Search bar â€” only visible when open
                    rx.cond(
                        AdminState.show_add_candidate_dropdown,
                        rx.box(
                            rx.vstack(
                                rx.hstack(
                                    rx.icon("search", size=14, color=COLORS["slate"]),
                                    rx.input(
                                        placeholder="Search candidates...",
                                        value=AdminState.add_candidate_search,
                                        on_change=AdminState.set_add_candidate_search,
                                        size="1",
                                        variant="surface",
                                        width="100%",
                                        font_family=FONT_BODY,
                                    ),
                                    align_items="center",
                                    padding="0.4em 0.5em",
                                    border_bottom=f"1px solid {COLORS['line']}",
                                    width="100%",
                                    spacing="2",
                                ),
                                rx.cond(
                                    AdminState.filtered_add_candidates.length() == 0,
                                    rx.text("No candidates found", font_family=FONT_BODY, size="2", color=COLORS["slate"], padding="0.8em", text_align="center"),
                                    rx.box(
                                        rx.foreach(AdminState.filtered_add_candidates, add_candidate_checkbox_row),
                                        max_height="200px",
                                        overflow_y="auto",
                                        width="100%",
                                        padding="0.2em 0.6em",
                                    ),
                                ),
                                spacing="0",
                                width="100%",
                            ),
                            border=f"1px solid {COLORS['line']}",
                            border_radius="8px",
                            width="100%",
                            background=COLORS["surface"],
                            box_shadow="0 4px 12px rgba(0,0,0,0.08)",
                        ),
                    ),
                    spacing="1",
                    width="100%",
                    align_items="stretch",
                ),
                # â”€â”€ Validation error â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
                rx.cond(
                    AdminState.assessment_form_error != "",
                    rx.text(AdminState.assessment_form_error, color=COLORS["danger"], size="2", font_family=FONT_BODY, padding_top="0.7em"),
                ),
                spacing="1", width="100%", align_items="stretch",
            ),
            rx.hstack(
                rx.dialog.close(rx.button("Cancel", variant="outline", color=COLORS["slate"], font_family=FONT_BODY)),
                rx.button(
                    "Create", on_click=AdminState.add_assessment,
                    background=COLORS["primary"], color="white", font_family=FONT_BODY,
                    _hover={"background": COLORS["primary_hover"]},
                ),
                spacing="3", justify="end", padding_top="1.6em", width="100%",
            ),
            style={"maxWidth": "460px"},
        ),
        open=AdminState.show_add_assessment,
        on_open_change=AdminState.set_show_add_assessment,
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Edit Assessment Dialog
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def edit_assessment_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title("Edit Assessment", font_family=FONT_BODY, color=COLORS["ink"]),
            rx.dialog.description(
                "Update this assessment's details and assignments.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY, padding_bottom="1.2em",
            ),
            rx.vstack(
                rx.text("Assessment Name", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY),
                rx.input(
                    value=AdminState.edit_assessment_name,
                    on_change=AdminState.set_edit_assessment_name,
                    width="100%",
                ),
                rx.text("Facilitator", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                edit_facilitator_select(),
                rx.hstack(
                    rx.text("Candidates", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY),
                    rx.spacer(),
                    rx.text(
                        AdminState.edit_assessment_candidate_ids.length().to_string() + " candidate(s) selected",
                        font_family=FONT_BODY, size="1", color=COLORS["slate"],
                    ),
                    width="100%",
                    align_items="center",
                    padding_top="0.9em",
                ),
                rx.vstack(
                    rx.hstack(
                        rx.icon("search", size=14, color=COLORS["slate"]),
                        rx.input(
                            placeholder="Search candidates...",
                            value=AdminState.edit_candidate_search,
                            on_change=AdminState.set_edit_candidate_search,
                            size="1",
                            variant="surface",
                            width="100%",
                            font_family=FONT_BODY,
                        ),
                        align_items="center",
                        padding="0.4em 0.5em",
                        border=f"1px solid {COLORS['line']}",
                        border_radius="8px",
                        width="100%",
                        spacing="2",
                        background=COLORS["surface"],
                    ),
                    rx.cond(
                        AdminState.filtered_edit_candidates.length() == 0,
                        rx.text("No candidates found", font_family=FONT_BODY, size="2", color=COLORS["slate"], padding="0.8em", text_align="center"),
                        rx.box(
                            rx.foreach(AdminState.filtered_edit_candidates, edit_candidate_checkbox_row),
                            max_height="200px",
                            overflow_y="auto",
                            border=f"1px solid {COLORS['line']}",
                            border_radius="8px",
                            padding="0.2em 0.8em",
                            width="100%",
                        ),
                    ),
                    spacing="2",
                    width="100%",
                    align_items="stretch",
                ),
                rx.cond(
                    AdminState.edit_assessment_error != "",
                    rx.text(AdminState.edit_assessment_error, color=COLORS["danger"], size="2", font_family=FONT_BODY, padding_top="0.7em"),
                ),
                spacing="1", width="100%", align_items="stretch",
            ),
            rx.hstack(
                rx.dialog.close(rx.button("Cancel", variant="outline", color=COLORS["slate"], font_family=FONT_BODY)),
                rx.button(
                    "Save Changes", on_click=AdminState.save_edit_assessment,
                    background=COLORS["primary"], color="white", font_family=FONT_BODY,
                    _hover={"background": COLORS["primary_hover"]},
                ),
                spacing="3", justify="end", padding_top="1.6em", width="100%",
            ),
            style={"maxWidth": "460px"},
        ),
        open=AdminState.show_edit_assessment,
        on_open_change=AdminState.set_show_edit_assessment,
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Feedback Type Dialog  (Step 1 â€” choose form type)
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def feedback_type_dialog() -> rx.Component:
    """Choose between Facilitator or Candidate feedback form."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.box(
                        rx.icon("message-square", size=20, color=COLORS["primary"]),
                        background=COLORS["primary_soft"],
                        padding="0.5em",
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.vstack(
                        rx.text(
                            "Create Feedback Form",
                            font_family=FONT_BODY,
                            size="4",
                            weight="bold",
                            color=COLORS["ink"],
                        ),
                        rx.text(
                            "Choose the type of feedback form you want to create for the assessment",
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        rx.text(
                            "\"" + AdminState.feedback_assessment_name + "\"",
                            font_family=FONT_BODY,
                            size="2",
                            weight="bold",
                            color=COLORS["ink"],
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
                            on_click=AdminState.close_feedback_type_dialog,
                        ),
                    ),
                    width="100%",
                    align_items="start",
                    spacing="3",
                    padding_bottom="1.2em",
                ),

                # Two option cards
                rx.grid(
                    # Facilitator card
                    rx.box(
                        rx.vstack(
                            rx.box(
                                rx.icon("users", size=28, color=COLORS["primary"]),
                                padding="0.6em",
                                background=COLORS["primary_soft"],
                                border_radius="10px",
                                display="flex",
                                align_items="center",
                                justify_content="center",
                            ),
                            rx.text(
                                "Create Facilitator Feedback Form",
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color=COLORS["ink"],
                                text_align="center",
                            ),
                            rx.icon("arrow-right", size=18, color=COLORS["primary"]),
                            spacing="3",
                            align_items="center",
                            padding="1.4em 1em",
                        ),
                        border=f"1.5px solid {COLORS['primary_light']}",
                        border_radius="12px",
                        cursor="pointer",
                        background=COLORS["surface"],
                        _hover={"background": COLORS["primary_soft"], "border": f"1.5px solid {COLORS['primary']}"},
                        transition="all 0.15s ease",
                        on_click=AdminState.open_facilitator_feedback_builder,
                        width="100%",
                    ),
                    # Candidate card
                    rx.box(
                        rx.vstack(
                            rx.box(
                                rx.icon("user", size=28, color=COLORS["primary"]),
                                padding="0.6em",
                                background=COLORS["primary_soft"],
                                border_radius="10px",
                                display="flex",
                                align_items="center",
                                justify_content="center",
                            ),
                            rx.text(
                                "Create Candidate Feedback Form",
                                font_family=FONT_BODY,
                                size="2",
                                weight="bold",
                                color=COLORS["ink"],
                                text_align="center",
                            ),
                            rx.icon("arrow-right", size=18, color=COLORS["primary"]),
                            spacing="3",
                            align_items="center",
                            padding="1.4em 1em",
                        ),
                        border=f"1.5px solid {COLORS['primary_light']}",
                        border_radius="12px",
                        cursor="pointer",
                        background=COLORS["surface"],
                        _hover={"background": COLORS["primary_soft"], "border": f"1.5px solid {COLORS['primary']}"},
                        transition="all 0.15s ease",
                        on_click=AdminState.open_candidate_feedback_builder,
                        width="100%",
                    ),
                    columns=rx.breakpoints(initial="1", sm="1", md="2", lg="2"),
                    spacing="3",
                    width="100%",
                ),

                # Cancel row
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Cancel",
                            variant="outline",
                            color=COLORS["slate"],
                            font_family=FONT_BODY,
                            on_click=AdminState.close_feedback_type_dialog,
                        ),
                    ),
                    width="100%",
                    padding_top="0.8em",
                ),

                spacing="0",
                width="100%",
                align_items="stretch",
            ),
            style={"maxWidth": "520px"},
        ),
        open=AdminState.show_feedback_type_dialog,
        on_open_change=AdminState.set_show_feedback_type_dialog,
    )


def _facilitator_question_row(item: dict) -> rx.Component:
    return rx.hstack(
        rx.icon("grip-vertical", size=14, color=COLORS["placeholder"], flex_shrink="0"),
        rx.input(
            placeholder="Enter your question here...",
            value=item["text"],
           on_change=lambda value: AdminState.set_facilitator_question_text(item["id"], value),
            size="2",
            variant="surface",
            font_family=FONT_BODY,
            flex="1",
            min_width="0",
            _placeholder={"color": COLORS["placeholder"]},
        ),
        rx.hstack(
            rx.text("Required", font_family=FONT_BODY, size="1", color=COLORS["slate"], white_space="nowrap"),
            rx.switch(
                checked=item["required"],
                on_change=AdminState.toggle_facilitator_question_required(item["id"]),
                color_scheme="indigo",
                size="2",
            ),
            spacing="2",
            align_items="center",
            flex_shrink="0",
        ),
        rx.icon_button(
            rx.icon("trash-2", size=14),
            size="1",
            variant="ghost",
            color_scheme="red",
            cursor="pointer",
            flex_shrink="0",
            on_click=AdminState.delete_facilitator_question(item["id"]),
        ),
        spacing="2",
        align_items="center",
        border_bottom=f"1px solid {COLORS['line']}",
        padding_y="0.75em",
        width="100%",
    )


def _candidate_question_row(item: dict) -> rx.Component:
    return rx.hstack(
        rx.icon("grip-vertical", size=14, color=COLORS["placeholder"], flex_shrink="0"),
        rx.input(
            placeholder="Enter your question here...",
            value=item["text"],
            on_change=lambda value: AdminState.set_candidate_question_text(item["id"], value),
            size="2",
            variant="surface",
            font_family=FONT_BODY,
            flex="1",
            min_width="0",
            _placeholder={"color": COLORS["placeholder"]},
        ),
        rx.hstack(
            rx.text("Required", font_family=FONT_BODY, size="1", color=COLORS["slate"], white_space="nowrap"),
            rx.switch(
                checked=item["required"],
                on_change=AdminState.toggle_candidate_question_required(item["id"]),
                color_scheme="indigo",
                size="2",
            ),
            spacing="2",
            align_items="center",
            flex_shrink="0",
        ),
        rx.icon_button(
            rx.icon("trash-2", size=14),
            size="1",
            variant="ghost",
            color_scheme="red",
            cursor="pointer",
            flex_shrink="0",
            on_click=AdminState.delete_candidate_question(item["id"]),
        ),
        spacing="2",
        align_items="center",
        border_bottom=f"1px solid {COLORS['line']}",
        padding_y="0.75em",
        width="100%",
    )


def facilitator_feedback_builder_dialog() -> rx.Component:
    """Form builder modal for creating a Facilitator Feedback Form."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.box(
                        rx.icon("users", size=20, color=COLORS["primary"]),
                        background=COLORS["primary_soft"],
                        padding="0.5em",
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.text(
                        "Create Facilitator Feedback Form",
                        font_family=FONT_BODY,
                        size="4",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.spacer(),
                    rx.icon_button(
                        rx.icon("x", size=16),
                        size="1",
                        variant="ghost",
                        color_scheme="gray",
                        cursor="pointer",
                        on_click=AdminState.close_facilitator_feedback_builder,
                    ),
                    width="100%",
                    align_items="center",
                    spacing="3",
                    padding_bottom="1.2em",
                ),

                # Form Title
                rx.vstack(
                    rx.hstack(
                        rx.text("Form Title", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("*", color=COLORS["danger"], size="2"),
                        spacing="1",
                    ),
                    rx.input(
                        value=AdminState.facilitator_form_title,
                        on_change=AdminState.set_facilitator_form_title,
                        placeholder="Enter form title...",
                        size="2",
                        variant="surface",
                        font_family=FONT_BODY,
                        width="100%",
                    ),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),

                # Questions section header
                rx.hstack(
                    rx.text("Questions", font_family=FONT_BODY, size="3", weight="bold", color=COLORS["ink"]),
                    rx.spacer(),
                    rx.button(
                        rx.icon("plus", size=14),
                        "Add Question",
                        size="1",
                        variant="ghost",
                        color=COLORS["primary"],
                        font_family=FONT_BODY,
                        cursor="pointer",
                        on_click=AdminState.add_facilitator_question,
                        _hover={"background": COLORS["primary_soft"]},
                    ),
                    width="100%",
                    align_items="center",
                    padding_top="0.6em",
                ),

                # Question list
                rx.box(
                    rx.cond(
                        AdminState.facilitator_form_questions.length() == 0,
                        rx.box(
                            rx.text(
                                "No questions yet. Click \"+ Add Question\" to get started.",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["placeholder"],
                                text_align="center",
                            ),
                            padding="2em",
                            width="100%",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        rx.vstack(
                            rx.foreach(
                                AdminState.facilitator_form_questions,
                                _facilitator_question_row,
                            ),
                            spacing="0",
                            width="100%",
                        ),
                    ),
                    width="100%",
                    max_height="340px",
                    overflow_y="auto",
                    overflow_x="hidden",
                    border=f"1px solid {COLORS['line']}",
                    border_radius="8px",
                    padding="0 0.8em",
                    background=COLORS["surface"],
                ),

                # Action buttons
                rx.hstack(
                    rx.button(
                        "Cancel",
                        variant="outline",
                        color=COLORS["slate"],
                        font_family=FONT_BODY,
                        on_click=AdminState.close_facilitator_feedback_builder,
                    ),
                    rx.button(
                        "Create Form",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                        on_click=AdminState.submit_facilitator_feedback_form,
                    ),
                    spacing="3",
                    justify="end",
                    padding_top="1em",
                    width="100%",
                ),

                spacing="3",
                width="100%",
                align_items="stretch",
            ),
            style={"maxWidth": "580px"},
        ),
        open=AdminState.show_facilitator_feedback_builder,
        on_open_change=AdminState.set_show_facilitator_feedback_builder,
    )


def candidate_feedback_builder_dialog() -> rx.Component:
    """Form builder modal for creating a Candidate Feedback Form."""
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header
                rx.hstack(
                    rx.box(
                        rx.icon("user", size=20, color=COLORS["primary"]),
                        background=COLORS["primary_soft"],
                        padding="0.5em",
                        border_radius="8px",
                        display="flex",
                        align_items="center",
                        justify_content="center",
                    ),
                    rx.text(
                        "Create Candidate Feedback Form",
                        font_family=FONT_BODY,
                        size="4",
                        weight="bold",
                        color=COLORS["ink"],
                    ),
                    rx.spacer(),
                    rx.icon_button(
                        rx.icon("x", size=16),
                        size="1",
                        variant="ghost",
                        color_scheme="gray",
                        cursor="pointer",
                        on_click=AdminState.close_candidate_feedback_builder,
                    ),
                    width="100%",
                    align_items="center",
                    spacing="3",
                    padding_bottom="1.2em",
                ),

                # Form Title
                rx.vstack(
                    rx.hstack(
                        rx.text("Form Title", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"]),
                        rx.text("*", color=COLORS["danger"], size="2"),
                        spacing="1",
                    ),
                    rx.input(
                        value=AdminState.candidate_form_title,
                        on_change=AdminState.set_candidate_form_title,
                        placeholder="Enter form title...",
                        size="2",
                        variant="surface",
                        font_family=FONT_BODY,
                        width="100%",
                    ),
                    spacing="1",
                    align_items="start",
                    width="100%",
                ),

                # Questions section header
                rx.hstack(
                    rx.text("Questions", font_family=FONT_BODY, size="3", weight="bold", color=COLORS["ink"]),
                    rx.spacer(),
                    rx.button(
                        rx.icon("plus", size=14),
                        "Add Question",
                        size="1",
                        variant="ghost",
                        color=COLORS["primary"],
                        font_family=FONT_BODY,
                        cursor="pointer",
                        on_click=AdminState.add_candidate_question,
                        _hover={"background": COLORS["primary_soft"]},
                    ),
                    width="100%",
                    align_items="center",
                    padding_top="0.6em",
                ),

                # Question list
                rx.box(
                    rx.cond(
                        AdminState.candidate_form_questions.length() == 0,
                        rx.box(
                            rx.text(
                                "No questions yet. Click \"+ Add Question\" to get started.",
                                font_family=FONT_BODY,
                                size="2",
                                color=COLORS["placeholder"],
                                text_align="center",
                            ),
                            padding="2em",
                            width="100%",
                            display="flex",
                            align_items="center",
                            justify_content="center",
                        ),
                        rx.vstack(
                            rx.foreach(
                                AdminState.candidate_form_questions,
                                _candidate_question_row,
                            ),
                            spacing="0",
                            width="100%",
                        ),
                    ),
                    width="100%",
                    max_height="340px",
                    overflow_y="auto",
                    overflow_x="hidden",
                    border=f"1px solid {COLORS['line']}",
                    border_radius="8px",
                    padding="0 0.8em",
                    background=COLORS["surface"],
                ),

                # Action buttons
                rx.hstack(
                    rx.button(
                        "Cancel",
                        variant="outline",
                        color=COLORS["slate"],
                        font_family=FONT_BODY,
                        on_click=AdminState.close_candidate_feedback_builder,
                    ),
                    rx.button(
                        "Create Form",
                        background=COLORS["primary"],
                        color="white",
                        font_family=FONT_BODY,
                        _hover={"background": COLORS["primary_hover"]},
                        on_click=AdminState.submit_candidate_feedback_form,
                    ),
                    spacing="3",
                    justify="end",
                    padding_top="1em",
                    width="100%",
                ),

                spacing="3",
                width="100%",
                align_items="stretch",
            ),
            style={"maxWidth": "580px"},
        ),
        open=AdminState.show_candidate_feedback_builder,
        on_open_change=AdminState.set_show_candidate_feedback_builder,
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Delete Assessment Dialog
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def delete_assessment_dialog() -> rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.content(
            rx.alert_dialog.title("Remove assessment?", font_family=FONT_BODY, color=COLORS["ink"]),
            rx.alert_dialog.description(
                "Are you sure you want to remove " + AdminState.delete_assessment_name + "? This action cannot be undone.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY,
            ),
            rx.hstack(
                rx.alert_dialog.cancel(
                    rx.button("Cancel", variant="outline", color=COLORS["slate"], font_family=FONT_BODY),
                ),
                rx.alert_dialog.action(
                    rx.button(
                        "Remove", on_click=AdminState.confirm_delete_assessment,
                        background=COLORS["danger"], color="white", font_family=FONT_BODY,
                    ),
                ),
                spacing="3", justify="end", padding_top="1.4em", width="100%",
            ),
            style={"maxWidth": "380px"},
        ),
        open=AdminState.show_delete_assessment,
        on_open_change=AdminState.set_show_delete_assessment,
    )


# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€
# Assessments Page
# â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€â”€

def assessments_page() -> rx.Component:
    content = rx.vstack(
        rx.hstack(
            rx.text(
                AdminState.total_assessments.to_string() + " assessments",
                font_family=FONT_BODY, color=COLORS["slate"], size="2",
            ),
            rx.spacer(),
            add_assessment_dialog(),
            width="100%", align_items="center",
        ),
        rx.box(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell("Assessment"),
                        rx.table.column_header_cell("Facilitator"),
                        rx.table.column_header_cell("Candidates"),
                        rx.table.column_header_cell("Actions", justify="center", align="center"),
                        rx.table.column_header_cell("Facilitator Response"),
                        rx.table.column_header_cell("Status"),
                    ),
                ),
                rx.table.body(rx.foreach(AdminState.assessments, assessment_row)),
                width="100%",
            ),
            background=COLORS["surface"],
            border=f"1px solid {COLORS['line']}",
            border_radius="12px",
            padding="0.5em",
            margin_top="1.2em",
            width="100%",
        ),
        edit_assessment_dialog(),
        delete_assessment_dialog(),
        facilitator_approval_dialog(),
        feedback_type_dialog(),
        facilitator_feedback_builder_dialog(),
        candidate_feedback_builder_dialog(),
        width="100%",
    )
    return admin_shell(
        active="assessments",
        title="Assessments",
        subtitle="Create assessments and assign them to facilitators and candidates.",
        content=content,
    )
