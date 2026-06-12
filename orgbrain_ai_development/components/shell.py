import reflex as rx
from orgbrain_ai_development.states.ui_state import UIState
from orgbrain_ai_development.components.sidebar import sidebar
from orgbrain_ai_development.components.topbar import topbar


def app_shell(
    content: rx.Component, title: str = "Dashboard", subtitle: str = ""
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            sidebar(),
            rx.el.div(
                topbar(title, subtitle),
                rx.el.main(
                    content,
                    class_name="p-6 lg:p-8",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex min-h-screen",
        ),
        class_name=rx.cond(
            UIState.dark_mode,
            "dark bg-gray-950 min-h-screen font-['Inter']",
            "bg-gray-50 min-h-screen font-['Inter']",
        ),
    )