"""Shared shell for Admin pages — full-width unified top bar + clean white sidebar + content area."""

import reflex as rx
from ai_hybrid_evaluator.components.layout.sidebar import sidebar
from ai_hybrid_evaluator.components.layout.topbar import mobile_nav_drawer, unified_topbar
from ai_hybrid_evaluator.state.auth_state import AuthState
from ai_hybrid_evaluator.theme import COLORS


def admin_shell(active: str, title: str, subtitle: str, content: rx.Component) -> rx.Component:
    return rx.vstack(
        # Full-width Top Header
        unified_topbar(
            user_name=AuthState.admin_name,
            role_name="Administrator",
            avatar_initial=AuthState.admin_avatar_initial,
            mobile_nav=mobile_nav_drawer(sidebar(active, in_drawer=True)),
        ),
        # Body: Sidebar + Main Content Area
        rx.hstack(
            sidebar(active),
            rx.box(
                content,
                class_name="app-main-content",
                padding=["1em", "1.25em", "1.5em", "2em"],
                width="100%",
                flex="1",
                min_width="0",
                height="calc(100vh - 64px)",
                overflow_y="auto",
                overflow_x="hidden",
                background=COLORS["canvas"],
            ),
            spacing="0",
            width="100%",
            flex="1",
            min_width="0",
            overflow="hidden",
        ),
        spacing="0",
        width="100%",
        height="100vh",
        overflow="hidden",
        background=COLORS["canvas"],
    )