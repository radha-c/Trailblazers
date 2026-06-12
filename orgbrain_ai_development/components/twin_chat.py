import reflex as rx
from orgbrain_ai_development.states.twin_state import TwinState, TwinMessage, TwinSource


def twin_tab(twin: str) -> rx.Component:
    is_active = TwinState.selected_twin == twin
    icon = rx.match(
        twin,
        ("Software Development", "code-2"),
        ("Software Testing", "flask-conical"),
        ("IT Marketing", "megaphone"),
        "bot",
    )
    return rx.el.button(
        rx.icon(icon, class_name="h-4 w-4"),
        rx.el.span(twin, class_name="text-sm font-semibold"),
        on_click=lambda: TwinState.select_twin(twin),
        class_name=rx.cond(
            is_active,
            "flex items-center gap-2 px-4 py-2.5 rounded-lg bg-gradient-to-br from-violet-600 to-blue-600 text-white shadow-sm",
            "flex items-center gap-2 px-4 py-2.5 rounded-lg bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:border-violet-300 dark:hover:border-violet-700",
        ),
    )


def source_chip(source: TwinSource) -> rx.Component:
    return rx.el.div(
        rx.icon(
            rx.cond(source["type"] == "SOP", "file-text", "book-open"),
            class_name="h-3 w-3",
        ),
        rx.el.span(source["title"], class_name="text-xs font-medium truncate"),
        rx.el.span(
            f"· {source['author']}",
            class_name="text-[10px] text-gray-500 dark:text-gray-400",
        ),
        class_name="flex items-center gap-1.5 px-2 py-1 rounded-md bg-white dark:bg-gray-800 border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-300 max-w-full",
    )


def confidence_bar(confidence: rx.Var[int]) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon("shield-check", class_name="h-3 w-3"),
            rx.el.span(
                f"{confidence}% confidence",
                class_name="text-[10px] font-semibold",
            ),
            class_name="flex items-center gap-1 text-emerald-700 dark:text-emerald-400",
        ),
        rx.el.div(
            rx.el.div(
                class_name="h-1 rounded-full bg-gradient-to-r from-emerald-400 to-emerald-600",
                style={"width": f"{confidence}%"},
            ),
            class_name="h-1 w-24 bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
        ),
        class_name="flex items-center gap-2",
    )


def twin_message(msg: TwinMessage) -> rx.Component:
    is_agent = msg["role"] == "agent"
    return rx.cond(
        is_agent,
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "bot",
                    class_name="h-4 w-4 text-violet-600 dark:text-violet-400",
                ),
                class_name="h-9 w-9 rounded-full bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        f"{TwinState.selected_twin} Twin",
                        class_name="text-xs font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.span(msg["time"], class_name="text-xs text-gray-400"),
                    class_name="flex items-center gap-2 mb-1.5",
                ),
                rx.el.div(
                    rx.el.p(
                        msg["content"],
                        class_name="text-sm text-gray-700 dark:text-gray-200 leading-relaxed",
                    ),
                    rx.cond(
                        msg["sources"].length() > 0,
                        rx.el.div(
                            rx.el.div(
                                confidence_bar(msg["confidence"]),
                                class_name="mb-2",
                            ),
                            rx.el.p(
                                "Sources",
                                class_name="text-[10px] font-semibold uppercase tracking-wide text-gray-500 dark:text-gray-400 mb-1.5",
                            ),
                            rx.el.div(
                                rx.foreach(msg["sources"], source_chip),
                                class_name="flex flex-wrap gap-1.5",
                            ),
                            class_name="mt-3 pt-3 border-t border-gray-200 dark:border-gray-700",
                        ),
                        rx.fragment(),
                    ),
                    class_name="bg-gray-50 dark:bg-gray-800 border border-gray-200 dark:border-gray-700 rounded-2xl rounded-tl-sm px-4 py-3",
                ),
                class_name="flex-1 min-w-0",
            ),
            class_name="flex items-start gap-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "You",
                        class_name="text-xs font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.span(
                        msg["time"], class_name="text-xs text-violet-200"
                    ),
                    class_name="flex items-center gap-2 mb-1 justify-end",
                ),
                rx.el.div(
                    rx.el.p(
                        msg["content"],
                        class_name="text-sm text-white leading-relaxed",
                    ),
                    class_name="bg-gradient-to-br from-violet-600 to-blue-600 rounded-2xl rounded-tr-sm px-4 py-3",
                ),
                class_name="flex-1 min-w-0",
            ),
            rx.el.div(
                rx.el.span("SC", class_name="text-xs font-semibold text-white"),
                class_name="h-9 w-9 rounded-full bg-gradient-to-br from-violet-500 to-blue-500 flex items-center justify-center shrink-0",
            ),
            class_name="flex items-start gap-3",
        ),
    )


def prompt_chip(prompt: str) -> rx.Component:
    return rx.el.button(
        rx.icon("sparkles", class_name="h-3.5 w-3.5 text-violet-500"),
        rx.el.span(prompt, class_name="text-xs font-medium text-left"),
        on_click=lambda: TwinState.use_prompt(prompt),
        class_name="flex items-start gap-2 px-3 py-2 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900 text-gray-700 dark:text-gray-300 hover:border-violet-300 dark:hover:border-violet-700 hover:bg-violet-50/40 dark:hover:bg-violet-500/5 transition-colors text-left",
    )


def twin_info_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "bot",
                    class_name="h-5 w-5 text-violet-600 dark:text-violet-400",
                ),
                class_name="h-10 w-10 rounded-xl bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    f"{TwinState.selected_twin} Twin",
                    class_name="text-sm font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    "Department-level AI assistant",
                    class_name="text-xs text-gray-500 dark:text-gray-400",
                ),
            ),
            class_name="flex items-center gap-3 mb-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Trained on",
                    class_name="text-[10px] uppercase tracking-wide font-semibold text-gray-500 dark:text-gray-400",
                ),
                rx.el.p(
                    "12 interviews · 28 SOPs",
                    class_name="text-sm font-semibold text-gray-900 dark:text-white mt-1",
                ),
            ),
            rx.el.div(
                rx.el.p(
                    "Avg. confidence",
                    class_name="text-[10px] uppercase tracking-wide font-semibold text-gray-500 dark:text-gray-400",
                ),
                rx.el.p(
                    "92%",
                    class_name="text-sm font-semibold text-emerald-600 dark:text-emerald-400 mt-1",
                ),
            ),
            class_name="grid grid-cols-2 gap-3 pb-4 border-b border-gray-100 dark:border-gray-800",
        ),
        rx.el.div(
            rx.el.p(
                "Suggested prompts",
                class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-2",
            ),
            rx.el.div(
                rx.foreach(TwinState.current_prompts, prompt_chip),
                class_name="flex flex-col gap-2",
            ),
            class_name="pt-4",
        ),
        rx.el.button(
            rx.icon("rotate-ccw", class_name="h-3.5 w-3.5"),
            rx.el.span(
                "Reset conversation", class_name="text-xs font-semibold"
            ),
            on_click=TwinState.reset_conversation,
            class_name="mt-4 w-full flex items-center justify-center gap-1.5 px-3 py-2 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def chat_panel() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "messages-square",
                    class_name="h-4 w-4 text-violet-600 dark:text-violet-400",
                ),
                rx.el.p(
                    "Conversation",
                    class_name="text-sm font-semibold text-gray-900 dark:text-white",
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.div(
                rx.el.span(class_name="h-2 w-2 rounded-full bg-emerald-500"),
                rx.el.span(
                    "Online",
                    class_name="text-xs font-medium text-emerald-700 dark:text-emerald-400",
                ),
                class_name="flex items-center gap-1.5 px-2.5 py-1 rounded-md bg-emerald-50 dark:bg-emerald-500/10",
            ),
            class_name="flex items-center justify-between px-5 py-4 border-b border-gray-200 dark:border-gray-800",
        ),
        rx.el.div(
            rx.el.div(
                rx.foreach(TwinState.current_messages, twin_message),
                class_name="flex flex-col gap-5",
            ),
            class_name="px-5 py-5 max-h-[560px] overflow-y-auto",
        ),
        rx.el.form(
            rx.el.div(
                rx.el.input(
                    placeholder=f"Ask the {TwinState.selected_twin} twin anything...",
                    name="message",
                    default_value="",
                    key=TwinState.selected_twin,
                    class_name="flex-1 px-3.5 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                ),
                rx.el.button(
                    rx.icon("send", class_name="h-4 w-4"),
                    type="submit",
                    class_name="h-10 w-10 flex items-center justify-center rounded-lg bg-gradient-to-br from-violet-600 to-blue-600 text-white hover:from-violet-700 hover:to-blue-700 transition-colors shrink-0",
                ),
                class_name="flex items-center gap-2",
            ),
            on_submit=TwinState.send_message,
            reset_on_submit=True,
            class_name="px-5 py-4 border-t border-gray-200 dark:border-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl flex flex-col",
    )


def twin_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.foreach(TwinState.twins, twin_tab),
            class_name="flex items-center gap-2 mb-5 flex-wrap",
        ),
        rx.el.div(
            rx.el.div(
                twin_info_card(),
                class_name="lg:col-span-1",
            ),
            rx.el.div(
                chat_panel(),
                class_name="lg:col-span-2",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-4",
        ),
    )