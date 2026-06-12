import reflex as rx
from orgbrain_ai_development.states.ui_state import UIState
from orgbrain_ai_development.states.auth_state import AuthState


NAV_ITEMS = [
    {"label": "Dashboard", "icon": "layout-dashboard", "href": "/dashboard"},
    {"label": "Interview Agent", "icon": "mic", "href": "/interviews"},
    {"label": "Knowledge Hub", "icon": "book-open", "href": "/knowledge"},
    {"label": "SOP Center", "icon": "file-text", "href": "/sops"},
    {"label": "AI Twin Chat", "icon": "bot", "href": "/twins"},
    {"label": "Analytics", "icon": "bar-chart-3", "href": "/analytics"},
    {"label": "Settings", "icon": "settings", "href": "/settings"},
]


def nav_link(item: dict) -> rx.Component:
    return rx.el.a(
        rx.icon(item["icon"], class_name="h-5 w-5 shrink-0"),
        rx.cond(
            UIState.sidebar_collapsed,
            rx.fragment(),
            rx.el.span(
                item["label"], class_name="text-sm font-medium truncate"
            ),
        ),
        href=item["href"],
        class_name="flex items-center gap-3 px-3 py-2.5 rounded-lg text-gray-700 dark:text-gray-300 hover:bg-violet-50 dark:hover:bg-violet-500/10 hover:text-violet-700 dark:hover:text-violet-300 transition-colors",
    )


def sidebar() -> rx.Component:
    return rx.el.aside(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon("brain-circuit", class_name="h-6 w-6 text-white"),
                    class_name="h-9 w-9 rounded-lg bg-gradient-to-br from-violet-600 to-blue-600 flex items-center justify-center shrink-0",
                ),
                rx.cond(
                    UIState.sidebar_collapsed,
                    rx.fragment(),
                    rx.el.div(
                        rx.el.p(
                            "OrgBrain",
                            class_name="text-sm font-bold text-gray-900 dark:text-white leading-tight",
                        ),
                        rx.el.p(
                            "AI Platform",
                            class_name="text-xs text-gray-500 dark:text-gray-400",
                        ),
                    ),
                ),
                class_name="flex items-center gap-3 px-3 py-4 border-b border-gray-200 dark:border-gray-800",
            ),
            rx.el.nav(
                rx.foreach(NAV_ITEMS, nav_link),
                class_name="flex flex-col gap-1 p-3 flex-1",
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon(
                        rx.cond(
                            UIState.sidebar_collapsed,
                            "chevrons-right",
                            "chevrons-left",
                        ),
                        class_name="h-4 w-4",
                    ),
                    rx.cond(
                        UIState.sidebar_collapsed,
                        rx.fragment(),
                        rx.el.span(
                            "Collapse", class_name="text-xs font-medium"
                        ),
                    ),
                    on_click=UIState.toggle_sidebar,
                    class_name="flex items-center gap-2 w-full px-3 py-2 rounded-lg text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-gray-800 transition-colors",
                ),
                rx.el.button(
                    rx.icon("log-out", class_name="h-4 w-4"),
                    rx.cond(
                        UIState.sidebar_collapsed,
                        rx.fragment(),
                        rx.el.span(
                            "Sign out", class_name="text-xs font-medium"
                        ),
                    ),
                    on_click=AuthState.logout,
                    class_name="flex items-center gap-2 w-full px-3 py-2 rounded-lg text-gray-600 dark:text-gray-400 hover:bg-red-50 dark:hover:bg-red-500/10 hover:text-red-600 transition-colors mt-1",
                ),
                class_name="p-3 border-t border-gray-200 dark:border-gray-800",
            ),
            class_name="flex flex-col h-full",
        ),
        class_name=rx.cond(
            UIState.sidebar_collapsed,
            "flex flex-col h-screen border-r border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 w-20 shrink-0 transition-all duration-200 sticky top-0",
            "flex flex-col h-screen border-r border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 w-64 shrink-0 transition-all duration-200 sticky top-0",
        ),
    )