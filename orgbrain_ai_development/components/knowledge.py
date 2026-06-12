import reflex as rx
from orgbrain_ai_development.states.knowledge_state import KnowledgeState, KnowledgeRecord


def department_chip(dept: str) -> rx.Component:
    is_active = KnowledgeState.selected_department == dept
    return rx.el.button(
        dept,
        on_click=lambda: KnowledgeState.set_department(dept),
        class_name=rx.cond(
            is_active,
            "px-3 py-1.5 rounded-lg text-xs font-semibold bg-violet-600 text-white",
            "px-3 py-1.5 rounded-lg text-xs font-medium bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700",
        ),
    )


def skill_tag(skill: str) -> rx.Component:
    return rx.el.span(
        skill,
        class_name="text-xs font-medium px-2 py-0.5 rounded-md bg-violet-50 dark:bg-violet-500/10 text-violet-700 dark:text-violet-300 w-fit",
    )


def knowledge_card(record: KnowledgeRecord) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    record["department"],
                    class_name="text-xs font-medium px-2 py-1 rounded-md bg-blue-50 dark:bg-blue-500/10 text-blue-700 dark:text-blue-300 w-fit",
                ),
                rx.el.span(
                    record["source"],
                    class_name="text-xs font-medium px-2 py-1 rounded-md bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 w-fit",
                ),
                class_name="flex items-center gap-2 flex-wrap",
            ),
            rx.el.div(
                rx.icon("book-open", class_name="h-4 w-4"),
                class_name="h-8 w-8 rounded-lg bg-violet-50 dark:bg-violet-500/10 text-violet-600 dark:text-violet-400 flex items-center justify-center shrink-0",
            ),
            class_name="flex items-start justify-between gap-3 mb-3",
        ),
        rx.el.h3(
            record["title"],
            class_name="text-sm font-semibold text-gray-900 dark:text-white leading-snug",
        ),
        rx.el.p(
            record["summary"],
            class_name="text-xs text-gray-600 dark:text-gray-400 mt-1.5 leading-relaxed line-clamp-3",
        ),
        rx.el.div(
            rx.foreach(record["skills"], skill_tag),
            class_name="flex flex-wrap gap-1.5 mt-3",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        record["author"][0],
                        class_name="text-[10px] font-semibold text-white",
                    ),
                    class_name="h-6 w-6 rounded-full bg-gradient-to-br from-violet-500 to-blue-500 flex items-center justify-center",
                ),
                rx.el.div(
                    rx.el.p(
                        record["author"],
                        class_name="text-xs font-medium text-gray-900 dark:text-white",
                    ),
                    rx.el.p(
                        record["updated"],
                        class_name="text-[10px] text-gray-500 dark:text-gray-400",
                    ),
                ),
                class_name="flex items-center gap-2",
            ),
            rx.el.div(
                rx.icon("eye", class_name="h-3 w-3"),
                rx.el.span(
                    record["reads"].to_string(),
                    class_name="text-xs",
                ),
                class_name="flex items-center gap-1 text-gray-500 dark:text-gray-400",
            ),
            class_name="flex items-center justify-between mt-4 pt-3 border-t border-gray-100 dark:border-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5 hover:border-violet-300 dark:hover:border-violet-700 hover:shadow-sm transition-all cursor-pointer",
    )


def empty_state() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "search-x",
                class_name="h-7 w-7 text-violet-600 dark:text-violet-400",
            ),
            class_name="h-14 w-14 rounded-2xl bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center mx-auto mb-4",
        ),
        rx.el.h3(
            "No matching knowledge records",
            class_name="text-base font-semibold text-gray-900 dark:text-white",
        ),
        rx.el.p(
            "Try adjusting your search query or department filter.",
            class_name="text-sm text-gray-500 dark:text-gray-400 mt-1 max-w-sm mx-auto",
        ),
        rx.el.button(
            rx.icon("rotate-ccw", class_name="h-3.5 w-3.5"),
            rx.el.span("Reset filters", class_name="text-xs font-semibold"),
            on_click=KnowledgeState.clear_filters,
            class_name="mt-4 inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-violet-600 text-white hover:bg-violet-700",
        ),
        class_name="bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700 rounded-2xl p-12 text-center col-span-full",
    )


def knowledge_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "search",
                    class_name="h-4 w-4 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2",
                ),
                rx.el.input(
                    placeholder="Search by title, author, or skill...",
                    default_value=KnowledgeState.search_query,
                    on_change=KnowledgeState.set_search.debounce(300),
                    class_name="w-full pl-9 pr-3 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-900 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                ),
                class_name="relative flex-1",
            ),
            rx.el.div(
                rx.foreach(KnowledgeState.departments, department_chip),
                class_name="flex items-center gap-2 flex-wrap",
            ),
            class_name="flex flex-col lg:flex-row lg:items-center gap-3 mb-5",
        ),
        rx.el.div(
            rx.el.span(
                f"{KnowledgeState.filtered_records.length()} records",
                class_name="text-xs font-medium text-gray-500 dark:text-gray-400",
            ),
            rx.el.div(
                rx.icon("sparkles", class_name="h-3 w-3"),
                rx.el.span(
                    "AI-summarized from interviews", class_name="text-xs"
                ),
                class_name="flex items-center gap-1 text-violet-600 dark:text-violet-400",
            ),
            class_name="flex items-center justify-between mb-4",
        ),
        rx.cond(
            KnowledgeState.filtered_records.length() > 0,
            rx.el.div(
                rx.foreach(KnowledgeState.filtered_records, knowledge_card),
                class_name="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-3 gap-4",
            ),
            empty_state(),
        ),
    )