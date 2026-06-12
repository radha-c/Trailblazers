import reflex as rx
from orgbrain_ai_development.states.ui_state import UIState
from orgbrain_ai_development.states.auth_state import AuthState


def topbar(title: str, subtitle: str = "") -> rx.Component:
    return rx.el.header(
        rx.el.div(
            rx.el.div(
                rx.el.h1(
                    title,
                    class_name="text-xl font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    subtitle,
                    class_name="text-sm text-gray-500 dark:text-gray-400 mt-0.5",
                ),
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "search",
                        class_name="h-4 w-4 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2",
                    ),
                    rx.el.input(
                        placeholder="Search across OrgBrain...",
                        class_name="pl-9 pr-3 py-2 w-72 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                    ),
                    class_name="relative hidden md:block",
                ),
                rx.el.button(
                    rx.icon(
                        rx.cond(UIState.dark_mode, "sun", "moon"),
                        class_name="h-4 w-4",
                    ),
                    on_click=UIState.toggle_dark_mode,
                    class_name="h-9 w-9 flex items-center justify-center rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-600 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                ),
                rx.el.button(
                    rx.icon("bell", class_name="h-4 w-4"),
                    rx.el.span(
                        class_name="absolute top-1.5 right-1.5 h-2 w-2 bg-red-500 rounded-full"
                    ),
                    class_name="relative h-9 w-9 flex items-center justify-center rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-600 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700 transition-colors",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.el.span(
                            "SC", class_name="text-xs font-semibold text-white"
                        ),
                        class_name="h-9 w-9 rounded-full bg-gradient-to-br from-violet-600 to-blue-600 flex items-center justify-center",
                    ),
                    rx.el.div(
                        rx.el.p(
                            "Sarah Chen",
                            class_name="text-sm font-medium text-gray-900 dark:text-white leading-tight",
                        ),
                        rx.el.p(
                            AuthState.email,
                            class_name="text-xs text-gray-500 dark:text-gray-400 truncate max-w-[140px]",
                        ),
                        class_name="hidden lg:block",
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="flex items-center gap-3",
            ),
            class_name="flex items-center justify-between px-6 py-4",
        ),
        class_name="border-b border-gray-200 dark:border-gray-800 bg-white dark:bg-gray-900 sticky top-0 z-10",
    )