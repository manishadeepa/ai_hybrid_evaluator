"""Candidates page — list + Add / Edit / Delete Candidate (mock data)."""

import reflex as rx
from ai_hybrid_evaluator.components.layout.dashboard_shell import admin_shell
from ai_hybrid_evaluator.state.admin_state import AdminState
from ai_hybrid_evaluator.theme import COLORS, FONT_BODY


def candidate_row(c: dict, idx: int) -> rx.Component:
    return rx.table.row(
        rx.table.cell(c["emp_id"], font_family=FONT_BODY, color=COLORS["slate"]),
        rx.table.cell(c["name"], font_family=FONT_BODY, color=COLORS["ink"]),
        rx.table.cell(
            rx.cond(
                c["department"] != "",
                c["department"],
                "—",
            ),
            font_family=FONT_BODY,
            color=COLORS["slate"],
        ),
        rx.table.cell(c["email"], font_family=FONT_BODY, color=COLORS["slate"]),
        rx.table.cell(
            rx.hstack(
                rx.button(
                    rx.icon("eye", size=14),
                    "View Profile",
                    on_click=AdminState.open_view_candidate_profile(idx),
                    size="1",
                    variant="outline",
                    color=COLORS["primary"],
                    background=COLORS["surface"],
                    border=f"1px solid {COLORS['primary']}",
                    font_family=FONT_BODY,
                    _hover={"background": COLORS["canvas"]},
                ),
                rx.button(
                    rx.icon("pencil", size=14),
                    "Edit",
                    on_click=AdminState.open_edit_candidate(idx),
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
                    on_click=AdminState.open_delete_candidate(idx),
                    size="1",
                    color=COLORS["danger"],
                    background="#FEE4E2",
                    border="1px solid #FDA29B",
                    font_family=FONT_BODY,
                    _hover={"background": "#FECDCA"},
                ),
                spacing="2",
            ),
        ),
    )


def employee_suggestion_item(emp: dict) -> rx.Component:
    return rx.box(
        rx.hstack(
            rx.box(
                rx.icon("user", size=15, color="#7C3AED"),
                background="#F3E8FF",
                padding="6px",
                border_radius="6px",
                display="flex",
                align_items="center",
                justify_content="center",
            ),
            rx.vstack(
                rx.text(emp["emp_id"], font_size="13px", font_weight="600", color="#0F172A", font_family=FONT_BODY),
                rx.text(emp["name"], font_size="12px", color="#64748B", font_family=FONT_BODY),
                spacing="0",
                align_items="start",
            ),
            rx.spacer(),
            rx.text(emp["department"], font_size="12px", color="#64748B", font_family=FONT_BODY),
            width="100%",
            align_items="center",
            spacing="3",
        ),
        padding="8px 12px",
        border_radius="6px",
        cursor="pointer",
        _hover={"background": "#F5F3FF"},
        on_click=AdminState.select_employee_suggestion_by_id(emp["emp_id"]),
        width="100%",
    )


def search_employee_section() -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.box(
                    rx.icon("user", size=18, color="#7C3AED"),
                    background="#F3E8FF",
                    padding="6px",
                    border_radius="8px",
                    display="flex",
                    align_items="center",
                    justify_content="center",
                ),
                rx.vstack(
                    rx.text("Search Employee", font_size="13.5px", font_weight="600", color="#0F172A", font_family=FONT_BODY),
                    rx.text("Search by Employee ID, Name, or Department", font_size="11.5px", color="#64748B", font_family=FONT_BODY),
                    spacing="0",
                    align_items="start",
                ),
                spacing="3",
                align_items="center",
                width="100%",
            ),
            rx.input(
                rx.input.slot(
                    rx.icon("search", size=16, color="#64748B"),
                    side="left",
                ),
                rx.input.slot(
                    rx.cond(
                        AdminState.employee_search_query != "",
                        rx.icon_button(
                            rx.icon("x", size=14),
                            size="1",
                            variant="ghost",
                            color="#64748B",
                            cursor="pointer",
                            type="button",
                            on_click=AdminState.clear_employee_search,
                            _hover={"color": "#0F172A", "background": "transparent"},
                            style={
                                "background": "transparent",
                                "border": "none",
                                "box_shadow": "none",
                                "padding": "0",
                            },
                        ),
                        rx.box(),
                    ),
                    side="right",
                ),
                placeholder="Search by Employee ID, Name, or Department",
                value=AdminState.employee_search_query,
                on_change=AdminState.set_employee_search_query,
                on_focus=AdminState.open_employee_search_dropdown,
                width="100%",
                background="white",
                border="1px solid #8B5CF6",
                border_radius="8px",
                font_family=FONT_BODY,
                font_size="13px",
            ),
            rx.cond(
                AdminState.show_employee_search_dropdown,
                rx.box(
                    rx.cond(
                        AdminState.has_employee_matches,
                        rx.vstack(
                            rx.vstack(
                                rx.foreach(
                                    AdminState.filtered_employee_suggestions,
                                    employee_suggestion_item,
                                ),
                                spacing="1",
                                width="100%",
                                max_height="160px",
                                overflow_y="auto",
                                padding="4px",
                            ),
                            rx.box(
                                rx.text(
                                    "Showing " + AdminState.employee_matches_count.to_string() + ' results for "' + AdminState.employee_search_query + '"',
                                    font_size="11px",
                                    color="#64748B",
                                    font_family=FONT_BODY,
                                    text_align="center",
                                ),
                                padding="7px 10px",
                                border_top="1px solid #F1F5F9",
                                background="#FAF9FC",
                                border_bottom_left_radius="8px",
                                border_bottom_right_radius="8px",
                                width="100%",
                            ),
                            spacing="0",
                            width="100%",
                        ),
                        rx.box(
                            rx.text(
                                "No matching employees found.",
                                font_size="12.5px",
                                color="#64748B",
                                font_family=FONT_BODY,
                                text_align="center",
                            ),
                            padding="14px 12px",
                            width="100%",
                        ),
                    ),
                    background="white",
                    border="1px solid #EDE9FE",
                    border_radius="10px",
                    box_shadow="0 4px 16px -2px rgba(124, 58, 237, 0.08), 0 2px 6px -1px rgba(0, 0, 0, 0.04)",
                    width="100%",
                ),
            ),
            spacing="3",
            width="100%",
            align_items="stretch",
        ),
        background="#FAF8FF",
        border="1px solid #EDE9FE",
        border_radius="12px",
        padding="14px",
        margin_bottom="1.2em",
        width="100%",
    )


def add_candidate_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.trigger(
            rx.button(
                rx.icon("plus", size=16),
                "Add Candidate",
                background=COLORS["primary"],
                color="white",
                border_radius="8px",
                font_family=FONT_BODY,
                _hover={"background": COLORS["primary_hover"]},
            ),
        ),
        rx.dialog.content(
            rx.hstack(
                rx.vstack(
                    rx.dialog.title("Add Candidate", font_family=FONT_BODY, color=COLORS["ink"], margin="0"),
                    rx.dialog.description(
                        "The candidate will be able to sign in once created.",
                        size="2", color=COLORS["slate"], font_family=FONT_BODY, margin="0",
                    ),
                    spacing="1",
                    align_items="start",
                ),
                rx.spacer(),
                rx.dialog.close(
                    rx.icon_button(
                        rx.icon("x", size=18),
                        variant="ghost",
                        color=COLORS["slate"],
                        cursor="pointer",
                        _hover={"color": COLORS["ink"], "background": "#F1F5F9"},
                        border_radius="6px",
                        size="2",
                    ),
                ),
                width="100%",
                align_items="start",
                padding_bottom="1.2em",
            ),
            search_employee_section(),
            rx.vstack(
                rx.text("Employee ID", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY),
                rx.input(
                    placeholder="21234",
                    value=AdminState.new_candidate_id,
                    on_change=AdminState.set_new_candidate_id,
                    width="100%",
                ),
                rx.text("Name", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    placeholder="Full Name",
                    value=AdminState.new_candidate_name,
                    on_change=AdminState.set_new_candidate_name,
                    width="100%",
                ),
                rx.text("Department", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    placeholder="Department",
                    value=AdminState.new_candidate_department,
                    on_change=AdminState.set_new_candidate_department,
                    width="100%",
                ),
                rx.text("Email ID", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    placeholder="name@tvsmotor.com",
                    value=AdminState.new_candidate_email,
                    on_change=AdminState.set_new_candidate_email,
                    width="100%",
                ),
                rx.text("Password", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    rx.input.slot(
                        rx.icon_button(
                            rx.cond(
                                AdminState.new_candidate_show_password,
                                rx.icon("eye-off", size=16),
                                rx.icon("eye", size=16),
                            ),
                            size="1",
                            variant="ghost",
                            color=COLORS["slate"],
                            cursor="pointer",
                            type="button",
                            tab_index=-1,
                            on_click=AdminState.toggle_new_candidate_password,
                            _hover={"color": COLORS["ink"], "background": "transparent"},
                            style={
                                "background": "transparent",
                                "border": "none",
                                "box_shadow": "none",
                                "padding": "0",
                            },
                        ),
                        side="right",
                    ),
                    type=rx.cond(AdminState.new_candidate_show_password, "text", "password"),
                    placeholder="Set a password for this candidate",
                    value=AdminState.new_candidate_password,
                    on_change=AdminState.set_new_candidate_password,
                    width="100%",
                ),
                rx.cond(
                    AdminState.candidate_form_error != "",
                    rx.text(AdminState.candidate_form_error, color=COLORS["danger"], size="2", font_family=FONT_BODY, padding_top="0.7em"),
                ),
                spacing="1", width="100%", align_items="stretch",
            ),
            rx.hstack(
                rx.dialog.close(rx.button("Cancel", variant="outline", color=COLORS["slate"], font_family=FONT_BODY)),
                rx.button(
                    "Create", on_click=AdminState.add_candidate,
                    background=COLORS["primary"], color="white", font_family=FONT_BODY,
                    _hover={"background": COLORS["primary_hover"]},
                ),
                spacing="3", justify="end", padding_top="1.6em", width="100%",
            ),
            style={"maxWidth": "460px"},
        ),
        open=AdminState.show_add_candidate,
        on_open_change=AdminState.set_show_add_candidate,
    )


def edit_candidate_dialog() -> rx.Component:
    return rx.dialog.root(
        rx.dialog.content(
            rx.dialog.title("Edit Candidate", font_family=FONT_BODY, color=COLORS["ink"]),
            rx.dialog.description(
                "Update this candidate's details.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY, padding_bottom="1.2em",
            ),
            rx.vstack(
                rx.text("Employee ID", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY),
                rx.input(
                    value=AdminState.edit_candidate_id,
                    on_change=AdminState.set_edit_candidate_id,
                    width="100%",
                ),
                rx.text("Name", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    value=AdminState.edit_candidate_name,
                    on_change=AdminState.set_edit_candidate_name,
                    width="100%",
                ),
                rx.text("Department", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    placeholder="Department",
                    value=AdminState.edit_candidate_department,
                    on_change=AdminState.set_edit_candidate_department,
                    width="100%",
                ),
                rx.text("Email ID", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    value=AdminState.edit_candidate_email,
                    on_change=AdminState.set_edit_candidate_email,
                    width="100%",
                ),
                rx.text("Password", size="2", weight="medium", color=COLORS["ink"], font_family=FONT_BODY, padding_top="0.9em"),
                rx.input(
                    rx.input.slot(
                        rx.icon_button(
                            rx.cond(
                                AdminState.edit_candidate_show_password,
                                rx.icon("eye-off", size=16),
                                rx.icon("eye", size=16),
                            ),
                            size="1",
                            variant="ghost",
                            color=COLORS["slate"],
                            cursor="pointer",
                            type="button",
                            tab_index=-1,
                            on_click=AdminState.toggle_edit_candidate_password,
                            _hover={"color": COLORS["ink"], "background": "transparent"},
                            style={
                                "background": "transparent",
                                "border": "none",
                                "box_shadow": "none",
                                "padding": "0",
                            },
                        ),
                        side="right",
                    ),
                    type=rx.cond(AdminState.edit_candidate_show_password, "text", "password"),
                    placeholder="Enter a password (leave blank to keep current)",
                    value=AdminState.edit_candidate_password,
                    on_change=AdminState.set_edit_candidate_password,
                    width="100%",
                ),
                rx.cond(
                    AdminState.edit_candidate_password_hash_only,
                    rx.text(
                        "This account has an older hash-only password that cannot be displayed. Enter and save a new password to make it visible here.",
                        color=COLORS["slate"], size="1", font_family=FONT_BODY, padding_top="0.3em",
                    ),
                    rx.text(
                        "The saved password is shown here. Use the eye icon to reveal or hide it.",
                        color=COLORS["slate"], size="1", font_family=FONT_BODY, padding_top="0.3em",
                    ),
                ),
                rx.cond(
                    AdminState.edit_candidate_error != "",
                    rx.text(AdminState.edit_candidate_error, color=COLORS["danger"], size="2", font_family=FONT_BODY, padding_top="0.7em"),
                ),
                spacing="1", width="100%", align_items="stretch",
            ),
            rx.hstack(
                rx.dialog.close(rx.button("Cancel", variant="outline", color=COLORS["slate"], font_family=FONT_BODY)),
                rx.button(
                    "Save Changes", on_click=AdminState.save_edit_candidate,
                    background=COLORS["primary"], color="white", font_family=FONT_BODY,
                    _hover={"background": COLORS["primary_hover"]},
                ),
                spacing="3", justify="end", padding_top="1.6em", width="100%",
            ),
            style={"maxWidth": "420px"},
        ),
        open=AdminState.show_edit_candidate,
        on_open_change=AdminState.set_show_edit_candidate,
    )


def delete_candidate_dialog() -> rx.Component:
    return rx.alert_dialog.root(
        rx.alert_dialog.content(
            rx.alert_dialog.title("Remove candidate?", font_family=FONT_BODY, color=COLORS["ink"]),
            rx.alert_dialog.description(
                "Are you sure you want to remove " + AdminState.delete_candidate_name + "? This action cannot be undone.",
                size="2", color=COLORS["slate"], font_family=FONT_BODY,
            ),
            rx.hstack(
                rx.alert_dialog.cancel(
                    rx.button("Cancel", variant="outline", color=COLORS["slate"], font_family=FONT_BODY),
                ),
                rx.alert_dialog.action(
                    rx.button(
                        "Remove", on_click=AdminState.confirm_delete_candidate,
                        background=COLORS["danger"], color="white", font_family=FONT_BODY,
                    ),
                ),
                spacing="3", justify="end", padding_top="1.4em", width="100%",
            ),
            style={"maxWidth": "380px"},
        ),
        open=AdminState.show_delete_candidate,
        on_open_change=AdminState.set_show_delete_candidate,
    )


def _profile_info_item(label: str, value: rx.Var, icon_name: str) -> rx.Component:
    return rx.box(
        rx.vstack(
            rx.hstack(
                rx.icon(icon_name, size=13, color=COLORS["slate"]),
                rx.text(label, font_family=FONT_BODY, size="1", color=COLORS["slate"], weight="medium"),
                spacing="1",
                align_items="center",
            ),
            rx.text(
                rx.cond(value != "", value, "—"),
                font_family=FONT_BODY,
                size="2",
                weight="medium",
                color=COLORS["ink"],
            ),
            spacing="1",
            align_items="start",
        ),
        background="#F8FAFC",
        padding="0.6em 0.8em",
        border_radius="8px",
        border=f"1px solid {COLORS['line']}",
        width="100%",
    )


def view_candidate_profile_dialog() -> rx.Component:
    p = AdminState.viewing_candidate_profile
    return rx.dialog.root(
        rx.dialog.content(
            rx.vstack(
                # Header row with avatar and basic info
                rx.hstack(
                    rx.avatar(
                        src=rx.cond(
                            p["profile_photo_url"] != "",
                            p["profile_photo_url"],
                            "",
                        ),
                        fallback="CA",
                        size="6",
                        radius="full",
                        color_scheme="indigo",
                    ),
                    rx.vstack(
                        rx.hstack(
                            rx.text(p["full_name"], font_family=FONT_BODY, size="4", weight="bold", color=COLORS["ink"]),
                            rx.badge(p["emp_id"], color_scheme="indigo", size="1"),
                            rx.badge(
                                rx.cond(p["employment_status"] != "", p["employment_status"], "Active"),
                                color_scheme="green",
                                size="1",
                            ),
                            spacing="2",
                            align_items="center",
                        ),
                        rx.text(
                            p["designation"],
                            font_family=FONT_BODY,
                            size="2",
                            color=COLORS["slate"],
                        ),
                        spacing="1",
                    ),
                    spacing="4",
                    align_items="center",
                    padding_bottom="1.2em",
                    border_bottom=f"1px solid {COLORS['line']}",
                    width="100%",
                ),
                
                # Details Grid in a scrollable container
                rx.vstack(
                    rx.text("Employee Information", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"], padding_top="0.8em"),
                    rx.grid(
                        _profile_info_item("Official Email", p["email"], "mail"),
                        _profile_info_item("Phone Number", p["phone"], "phone"),
                        _profile_info_item("Location", p["location"], "map-pin"),
                        _profile_info_item("Date of Joining", p["date_of_joining"], "calendar"),
                        columns=rx.breakpoints(initial="1", sm="1", md="2", lg="2"),
                        spacing="3",
                        width="100%",
                    ),
                    
                    rx.text("Organization Details", font_family=FONT_BODY, size="2", weight="bold", color=COLORS["ink"], padding_top="1em"),
                    rx.grid(
                        _profile_info_item("Company / BU", p["company_bu"], "building-2"),
                        _profile_info_item("Department", p["department"], "briefcase"),
                        _profile_info_item("Grade / Level", p["grade_level"], "award"),
                        _profile_info_item("Reporting Manager", p["reporting_manager"], "user-check"),
                        columns=rx.breakpoints(initial="1", sm="1", md="2", lg="2"),
                        spacing="3",
                        width="100%",
                    ),
                    
                    _profile_info_item("Work Location", p["work_location"], "map-pinned"),
                    
                    spacing="2",
                    width="100%",
                    max_height="55vh",
                    overflow_y="auto",
                    padding_right="0.5em",
                ),
                
                # Footer Close Button
                rx.hstack(
                    rx.spacer(),
                    rx.dialog.close(
                        rx.button(
                            "Close",
                            variant="outline",
                            color=COLORS["slate"],
                            font_family=FONT_BODY,
                            on_click=AdminState.close_view_candidate_profile,
                        ),
                    ),
                    width="100%",
                    padding_top="1.2em",
                    border_top=f"1px solid {COLORS['line']}",
                ),
                spacing="3",
                width="100%",
            ),
            style={"maxWidth": "620px"},
        ),
        open=AdminState.show_view_candidate_profile,
        on_open_change=AdminState.set_show_view_candidate_profile,
    )


def candidates_page() -> rx.Component:
    content = rx.vstack(
        rx.hstack(
            rx.text(
                AdminState.total_candidates.to_string() + " candidates",
                font_family=FONT_BODY, color=COLORS["slate"], size="2",
            ),
            rx.spacer(),
            add_candidate_dialog(),
            width="100%", align_items="center",
        ),
        rx.box(
            rx.table.root(
                rx.table.header(
                    rx.table.row(
                        rx.table.column_header_cell("EID", width="12%"),
                        rx.table.column_header_cell("Name", width="20%"),
                        rx.table.column_header_cell("Department", width="18%"),
                        rx.table.column_header_cell("Email", width="26%"),
                        rx.table.column_header_cell("Actions", width="24%"),
                    ),
                ),
                rx.table.body(rx.foreach(AdminState.candidates, candidate_row)),
                width="100%",
                table_layout="fixed",
            ),
            background=COLORS["surface"],
            border=f"1px solid {COLORS['line']}",
            border_radius="12px",
            padding="0.5em",
            margin_top="1.2em",
            width="100%",
        ),
        view_candidate_profile_dialog(),
        edit_candidate_dialog(),
        delete_candidate_dialog(),
        width="100%",
    )
    return admin_shell(
        active="candidates",
        title="Candidates",
        subtitle="Manage candidate accounts.",
        content=content,
    )
