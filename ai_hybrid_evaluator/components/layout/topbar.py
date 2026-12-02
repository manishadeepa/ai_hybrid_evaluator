"""
Unified Top Header for GenAI Hybrid Evaluator — used across Admin, Facilitator, and Candidate.
Features TVS logo on left, centered brand title with sparkle accents, and user profile avatar on right.
"""

import reflex as rx
from ai_hybrid_evaluator.theme import COLORS, FONT_BODY


def mobile_nav_drawer(drawer_body: rx.Component) -> rx.Component:
    """Responsive hamburger drawer for viewports below 1024px."""
    return rx.drawer.root(
        rx.drawer.trigger(
            rx.box(
                rx.icon("menu", size=20, color=COLORS["ink"]),
                padding="0.45em",
                border_radius="8px",
                cursor="pointer",
                display="flex",
                align_items="center",
                justify_content="center",
                _hover={"background": "#F1F5F9"},
                aria_label="Open navigation menu",
            )
        ),
        rx.drawer.overlay(z_index="40"),
        rx.drawer.portal(
            rx.drawer.content(
                rx.vstack(
                    rx.hstack(
                        rx.image(
                            src="/tvs_logo.png",
                            height="32px",
                            width="auto",
                            object_fit="contain",
                        ),
                        rx.spacer(),
                        rx.drawer.close(
                            rx.box(
                                rx.icon("x", size=18, color=COLORS["slate"]),
                                padding="0.35em",
                                border_radius="6px",
                                cursor="pointer",
                                _hover={"background": "#F1F5F9"},
                            )
                        ),
                        width="100%",
                        align_items="center",
                        padding="0.85em 1em",
                        border_bottom=f"1px solid {COLORS['line']}",
                        flex_shrink="0",
                    ),
                    rx.box(
                        drawer_body,
                        width="100%",
                        flex="1",
                        min_height="0",
                        overflow_y="auto",
                    ),
                    spacing="0",
                    width="100%",
                    height="100%",
                    align_items="stretch",
                ),
                top="0",
                left="0",
                height="100vh",
                width="260px",
                max_width="82vw",
                background=COLORS["surface"],
                padding="0",
                z_index="50",
                box_shadow="0 10px 30px rgba(15, 23, 42, 0.16)",
            )
        ),
        direction="left",
    )


def unified_topbar(
    user_name: str = "Admin",
    role_name: str = "Administrator",
    avatar_initial: str = "A",
    mobile_nav: rx.Component | None = None,
) -> rx.Component:
    return rx.hstack(
        # ── Left: Mobile Hamburger (below lg) + TVS Brand Logo ────────────
        rx.hstack(
            rx.box(
                mobile_nav if mobile_nav is not None else rx.fragment(),
                display=["flex", "flex", "flex", "none"] if mobile_nav is not None else "none",
                align_items="center",
                flex_shrink="0",
            ),
            rx.image(
                src="/tvs_logo.png",
                height=["32px", "38px", "44px", "48px"],
                width="auto",
                object_fit="contain",
            ),
            spacing="2",
            align_items="center",
            min_width="0",
            flex_shrink="0",
        ),

        # ── Center: Brand Title with Decorative Accents ───────────────────
        rx.hstack(
            rx.box(
                width="40px",
                height="2px",
                background="linear-gradient(90deg, transparent, #8B5CF6)",
                display=["none", "none", "none", "block"],
            ),
            rx.box(
                rx.icon("sparkle", size=16, color="#8B5CF6"),
                display=["none", "flex", "flex", "flex"],
                align_items="center",
                flex_shrink="0",
            ),
            rx.text(
                "GEN AI HYBRID EVALUATOR",
                font_family=FONT_BODY,
                font_size=["0.8rem", "0.92rem", "1.05rem", "1.125rem"],
                weight="bold",
                letter_spacing="0.04em",
                color=COLORS["ink"],
                white_space="nowrap",
                overflow="hidden",
                text_overflow="ellipsis",
            ),
            rx.box(
                rx.icon("sparkle", size=16, color="#8B5CF6"),
                display=["none", "flex", "flex", "flex"],
                align_items="center",
                flex_shrink="0",
            ),
            rx.box(
                width="40px",
                height="2px",
                background="linear-gradient(90deg, #8B5CF6, transparent)",
                display=["none", "none", "none", "block"],
            ),
            spacing="2",
            align_items="center",
            justify_content="center",
            flex="1",
            min_width="0",
            padding_x="0.5em",
        ),

        # ── Right: User Profile Avatar & Role ─────────────────────────────
        rx.hstack(
            rx.box(
                rx.text(
                    avatar_initial,
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color="#6D28D9",
                ),
                background="#EDE9FE",
                width="36px",
                height="36px",
                border_radius="50%",
                display="flex",
                align_items="center",
                justify_content="center",
                flex_shrink="0",
            ),
            rx.vstack(
                rx.text(
                    user_name,
                    font_family=FONT_BODY,
                    size="2",
                    weight="bold",
                    color=COLORS["ink"],
                    white_space="nowrap",
                ),
                rx.text(
                    role_name,
                    font_family=FONT_BODY,
                    size="1",
                    color=COLORS["slate"],
                    white_space="nowrap",
                ),
                spacing="0",
                align_items="start",
                display=["none", "none", "flex", "flex"],
            ),
            spacing="3",
            align_items="center",
            min_width="0",
            flex_shrink="0",
            justify_content="end",
        ),

        width="100%",
        height="64px",
        padding=["0 0.75em", "0 1em", "0 1.5em", "0 2em"],
        border_bottom=f"1px solid {COLORS['line']}",
        background=COLORS["surface"],
        align_items="center",
        justify_content="space-between",
        box_shadow="0 1px 2px 0 rgba(0, 0, 0, 0.03)",
        z_index="20",
        flex_shrink="0",
    )


def topbar(title: str = "", subtitle: str = "") -> rx.Component:
    """Default Admin topbar wrapper for backward-compatibility."""
    return unified_topbar(
        user_name="Admin",
        role_name="Administrator",
        avatar_initial="A",
    )