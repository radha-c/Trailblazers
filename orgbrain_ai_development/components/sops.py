import reflex as rx
from orgbrain_ai_development.states.sop_state import SOPState, SOP


def status_pill(status: rx.Var[str]) -> rx.Component:
    return rx.el.span(
        status,
        class_name=rx.match(
            status,
            (
                "Published",
                "px-2 py-0.5 text-[10px] font-semibold rounded-md bg-emerald-50 dark:bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 w-fit",
            ),
            (
                "Draft",
                "px-2 py-0.5 text-[10px] font-semibold rounded-md bg-amber-50 dark:bg-amber-500/10 text-amber-700 dark:text-amber-400 w-fit",
            ),
            "px-2 py-0.5 text-[10px] font-semibold rounded-md bg-blue-50 dark:bg-blue-500/10 text-blue-700 dark:text-blue-400 w-fit",
        ),
    )


def sop_list_item(sop: SOP) -> rx.Component:
    is_selected = SOPState.selected_id == sop["id"]
    return rx.el.button(
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    sop["title"],
                    class_name="text-sm font-semibold text-gray-900 dark:text-white text-left truncate",
                ),
                status_pill(sop["status"]),
                class_name="flex items-center justify-between gap-2 mb-1",
            ),
            rx.el.p(
                rx.el.span(sop["department"]),
                rx.el.span(" · ", class_name="text-gray-400"),
                rx.el.span(f"v{sop['version']}"),
                rx.el.span(" · ", class_name="text-gray-400"),
                rx.el.span(sop["updated"]),
                class_name="text-xs text-gray-500 dark:text-gray-400 text-left truncate",
            ),
            class_name="flex-1 min-w-0",
        ),
        on_click=lambda: SOPState.select_sop(sop["id"]),
        class_name=rx.cond(
            is_selected,
            "w-full px-3.5 py-3 rounded-lg bg-violet-50 dark:bg-violet-500/10 border border-violet-200 dark:border-violet-500/30 text-left",
            "w-full px-3.5 py-3 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-800 border border-transparent text-left",
        ),
    )


def department_chip(dept: str) -> rx.Component:
    is_active = SOPState.selected_department == dept
    return rx.el.button(
        dept,
        on_click=lambda: SOPState.set_department(dept),
        class_name=rx.cond(
            is_active,
            "px-2.5 py-1 rounded-md text-[11px] font-semibold bg-violet-600 text-white whitespace-nowrap",
            "px-2.5 py-1 rounded-md text-[11px] font-medium bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700 whitespace-nowrap",
        ),
    )


def sop_list_panel() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "search",
                    class_name="h-4 w-4 text-gray-400 absolute left-3 top-1/2 -translate-y-1/2",
                ),
                rx.el.input(
                    placeholder="Search SOPs...",
                    default_value=SOPState.search_query,
                    on_change=SOPState.set_search.debounce(300),
                    class_name="w-full pl-9 pr-3 py-2 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                ),
                class_name="relative",
            ),
            rx.el.div(
                rx.foreach(SOPState.departments, department_chip),
                class_name="flex items-center gap-1.5 mt-3 flex-wrap",
            ),
            class_name="px-4 pt-4 pb-3 border-b border-gray-200 dark:border-gray-800",
        ),
        rx.el.div(
            rx.cond(
                SOPState.filtered_sops.length() > 0,
                rx.el.div(
                    rx.foreach(SOPState.filtered_sops, sop_list_item),
                    class_name="flex flex-col gap-1 p-2",
                ),
                rx.el.div(
                    rx.el.p(
                        "No SOPs match your filters.",
                        class_name="text-xs text-gray-500 dark:text-gray-400",
                    ),
                    class_name="p-6 text-center",
                ),
            ),
            class_name="overflow-y-auto max-h-[640px]",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl flex flex-col",
    )


def section_header(icon: str, title: str) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                icon, class_name="h-4 w-4 text-violet-600 dark:text-violet-400"
            ),
            class_name="h-7 w-7 rounded-lg bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center",
        ),
        rx.el.h3(
            title,
            class_name="text-sm font-semibold text-gray-900 dark:text-white",
        ),
        class_name="flex items-center gap-2 mb-2",
    )


def numbered_item(text: str, index: int) -> rx.Component:
    return rx.el.li(
        rx.el.div(
            (index + 1).to_string(),
            class_name="h-5 w-5 rounded-full bg-violet-100 dark:bg-violet-500/20 text-violet-700 dark:text-violet-300 text-[10px] font-bold flex items-center justify-center shrink-0 mt-0.5",
        ),
        rx.el.span(
            text,
            class_name="text-sm text-gray-700 dark:text-gray-300 leading-relaxed",
        ),
        class_name="flex items-start gap-3",
    )


def bullet_item(text: str) -> rx.Component:
    return rx.el.li(
        rx.icon(
            "check",
            class_name="h-4 w-4 text-emerald-600 dark:text-emerald-400 shrink-0 mt-0.5",
        ),
        rx.el.span(
            text,
            class_name="text-sm text-gray-700 dark:text-gray-300 leading-relaxed",
        ),
        class_name="flex items-start gap-3",
    )


def rollback_item(text: str) -> rx.Component:
    return rx.el.li(
        rx.icon(
            "rotate-ccw",
            class_name="h-4 w-4 text-amber-600 dark:text-amber-400 shrink-0 mt-0.5",
        ),
        rx.el.span(
            text,
            class_name="text-sm text-gray-700 dark:text-gray-300 leading-relaxed",
        ),
        class_name="flex items-start gap-3",
    )


def sop_detail() -> rx.Component:
    sop = SOPState.selected_sop
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        sop["department"],
                        class_name="text-xs font-medium px-2 py-1 rounded-md bg-blue-50 dark:bg-blue-500/10 text-blue-700 dark:text-blue-300 w-fit",
                    ),
                    rx.el.span(
                        f"v{sop['version']}",
                        class_name="text-xs font-medium px-2 py-1 rounded-md bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400 w-fit",
                    ),
                    status_pill(sop["status"]),
                    class_name="flex items-center gap-2 flex-wrap mb-3",
                ),
                rx.el.h2(
                    sop["title"],
                    class_name="text-2xl font-bold text-gray-900 dark:text-white tracking-tight",
                ),
                rx.el.div(
                    rx.el.div(
                        rx.icon("user", class_name="h-3.5 w-3.5"),
                        rx.el.span(sop["author"], class_name="text-xs"),
                        class_name="flex items-center gap-1 text-gray-500 dark:text-gray-400",
                    ),
                    rx.el.div(
                        rx.icon("clock", class_name="h-3.5 w-3.5"),
                        rx.el.span(
                            f"Updated {sop['updated']}", class_name="text-xs"
                        ),
                        class_name="flex items-center gap-1 text-gray-500 dark:text-gray-400",
                    ),
                    class_name="flex items-center gap-4 mt-3",
                ),
            ),
            rx.el.div(
                rx.el.button(
                    rx.icon("share-2", class_name="h-3.5 w-3.5"),
                    rx.el.span("Share", class_name="text-xs font-semibold"),
                    class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700",
                ),
                rx.el.button(
                    rx.icon("pencil", class_name="h-3.5 w-3.5"),
                    rx.el.span("Edit", class_name="text-xs font-semibold"),
                    class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-violet-600 text-white hover:bg-violet-700",
                ),
                class_name="flex items-center gap-2",
            ),
            class_name="flex items-start justify-between gap-4 pb-5 border-b border-gray-200 dark:border-gray-800",
        ),
        rx.el.div(
            rx.el.div(
                section_header("target", "Purpose"),
                rx.el.p(
                    sop["purpose"],
                    class_name="text-sm text-gray-700 dark:text-gray-300 leading-relaxed",
                ),
            ),
            rx.el.div(
                section_header("scan", "Scope"),
                rx.el.p(
                    sop["scope"],
                    class_name="text-sm text-gray-700 dark:text-gray-300 leading-relaxed",
                ),
            ),
            rx.el.div(
                section_header("clipboard-list", "Prerequisites"),
                rx.el.ul(
                    rx.foreach(sop["prerequisites"], bullet_item),
                    class_name="flex flex-col gap-2",
                ),
            ),
            rx.el.div(
                section_header("list-ordered", "Procedure"),
                rx.el.ol(
                    rx.foreach(
                        sop["procedure"],
                        lambda step, idx: numbered_item(step, idx),
                    ),
                    class_name="flex flex-col gap-3",
                ),
            ),
            rx.el.div(
                section_header("circle-check", "Validation"),
                rx.el.ul(
                    rx.foreach(sop["validation"], bullet_item),
                    class_name="flex flex-col gap-2",
                ),
            ),
            rx.el.div(
                section_header("rotate-ccw", "Rollback Plan"),
                rx.el.ul(
                    rx.foreach(sop["rollback"], rollback_item),
                    class_name="flex flex-col gap-2",
                ),
                class_name="bg-amber-50/40 dark:bg-amber-500/5 border border-amber-200/60 dark:border-amber-500/20 rounded-xl p-4 -mx-1",
            ),
            class_name="flex flex-col gap-6 pt-5",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-6",
    )


def sop_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            sop_list_panel(),
            class_name="lg:col-span-1",
        ),
        rx.el.div(
            sop_detail(),
            class_name="lg:col-span-2",
        ),
        class_name="grid grid-cols-1 lg:grid-cols-3 gap-4",
    )