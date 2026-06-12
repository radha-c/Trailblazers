import reflex as rx
from orgbrain_ai_development.states.dashboard_state import (
    DashboardState,
    KPI,
    Activity,
    SOPItem,
    InterviewItem,
)


TOOLTIP_PROPS = {
    "content_style": {
        "background": "white",
        "borderColor": "#E8E8E8",
        "borderRadius": "0.75rem",
        "boxShadow": "0 4px 16px rgba(0,0,0,0.08)",
        "fontFamily": "Inter, sans-serif",
        "fontSize": "0.8125rem",
        "padding": "0.5rem 0.75rem",
    },
    "label_style": {
        "color": "#111827",
        "fontWeight": "600",
        "marginBottom": "4px",
    },
    "item_style": {"color": "#374151"},
    "cursor": {"fill": "rgba(139, 92, 246, 0.06)"},
    "separator": ": ",
}


def kpi_card(kpi: KPI) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    kpi["icon"],
                    class_name="h-5 w-5 text-violet-600 dark:text-violet-400",
                ),
                class_name="h-10 w-10 rounded-lg bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center",
            ),
            rx.el.div(
                rx.icon(
                    rx.cond(kpi["trend"] == "up", "trending-up", "minus"),
                    class_name="h-3 w-3",
                ),
                rx.el.span(kpi["change"], class_name="text-xs font-semibold"),
                class_name=rx.cond(
                    kpi["trend"] == "up",
                    "flex items-center gap-1 px-2 py-1 rounded-md bg-emerald-50 dark:bg-emerald-500/10 text-emerald-600 dark:text-emerald-400",
                    "flex items-center gap-1 px-2 py-1 rounded-md bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400",
                ),
            ),
            class_name="flex items-start justify-between mb-4",
        ),
        rx.el.p(
            kpi["value"],
            class_name="text-2xl font-bold text-gray-900 dark:text-white tracking-tight",
        ),
        rx.el.p(
            kpi["label"],
            class_name="text-sm text-gray-500 dark:text-gray-400 mt-1",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5 hover:border-violet-300 dark:hover:border-violet-700 hover:shadow-sm transition-all",
    )


def kpi_section() -> rx.Component:
    return rx.el.div(
        rx.foreach(DashboardState.kpis, kpi_card),
        class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-5 gap-4",
    )


def chart_card(title: str, subtitle: str, chart: rx.Component) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.h3(
                    title,
                    class_name="text-base font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    subtitle,
                    class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
                ),
            ),
            rx.el.button(
                rx.icon(
                    "gallery_horizontal", class_name="h-4 w-4 text-gray-400"
                ),
                class_name="h-7 w-7 rounded-md hover:bg-gray-100 dark:hover:bg-gray-800 flex items-center justify-center",
            ),
            class_name="flex items-start justify-between mb-4",
        ),
        chart,
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def interviews_chart() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.cartesian_grid(
            horizontal=True, vertical=False, class_name="opacity-25"
        ),
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.bar(
            data_key="interviews", fill="#8b5cf6", radius=[6, 6, 0, 0]
        ),
        rx.recharts.x_axis(
            data_key="department",
            axis_line=False,
            tick_line=False,
            tick_size=10,
            custom_attrs={"fontSize": "12px"},
        ),
        rx.recharts.y_axis(
            axis_line=False,
            tick_line=False,
            tick_size=10,
            custom_attrs={"fontSize": "12px"},
        ),
        data=DashboardState.interviews_by_department,
        width="100%",
        height=260,
        bar_size=48,
        margin={"left": 0, "right": 10, "top": 10, "bottom": 0},
    )


def knowledge_chart() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(class_name="w-2.5 h-2.5 rounded-sm bg-violet-500"),
                rx.el.span(
                    "Knowledge",
                    class_name="text-xs text-gray-600 dark:text-gray-400",
                ),
                class_name="flex items-center gap-1.5",
            ),
            rx.el.div(
                rx.el.span(class_name="w-2.5 h-2.5 rounded-sm bg-blue-500"),
                rx.el.span(
                    "SOPs",
                    class_name="text-xs text-gray-600 dark:text-gray-400",
                ),
                class_name="flex items-center gap-1.5",
            ),
            class_name="flex items-center gap-4 mb-2",
        ),
        rx.recharts.line_chart(
            rx.recharts.cartesian_grid(
                horizontal=True, vertical=False, class_name="opacity-25"
            ),
            rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
            rx.recharts.line(
                data_key="records",
                stroke="#8b5cf6",
                stroke_width=2,
                type_="natural",
                dot=False,
            ),
            rx.recharts.line(
                data_key="sops",
                stroke="#3b82f6",
                stroke_width=2,
                type_="natural",
                dot=False,
            ),
            rx.recharts.x_axis(
                data_key="month",
                axis_line=False,
                tick_line=False,
                tick_size=10,
                custom_attrs={"fontSize": "12px"},
            ),
            rx.recharts.y_axis(
                axis_line=False,
                tick_line=False,
                tick_size=10,
                custom_attrs={"fontSize": "12px"},
            ),
            data=DashboardState.knowledge_growth,
            width="100%",
            height=240,
            margin={"left": 0, "right": 10, "top": 10, "bottom": 0},
        ),
    )


def twin_chart() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.cartesian_grid(
            horizontal=True, vertical=False, class_name="opacity-25"
        ),
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.bar(
            data_key="conversations", fill="#3b82f6", radius=[6, 6, 0, 0]
        ),
        rx.recharts.x_axis(
            data_key="day",
            axis_line=False,
            tick_line=False,
            tick_size=10,
            custom_attrs={"fontSize": "12px"},
        ),
        rx.recharts.y_axis(
            axis_line=False,
            tick_line=False,
            tick_size=10,
            custom_attrs={"fontSize": "12px"},
        ),
        data=DashboardState.twin_usage,
        width="100%",
        height=260,
        bar_size=28,
        margin={"left": 0, "right": 10, "top": 10, "bottom": 0},
    )


def activity_item(item: Activity) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(item["icon"], class_name="h-4 w-4"),
            class_name="h-9 w-9 rounded-full bg-violet-50 dark:bg-violet-500/10 text-violet-600 dark:text-violet-400 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                rx.el.span(
                    item["user"],
                    class_name="font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.span(
                    f" {item['action']} ",
                    class_name="text-gray-600 dark:text-gray-400",
                ),
                rx.el.span(
                    item["target"],
                    class_name="font-medium text-violet-600 dark:text-violet-400",
                ),
                class_name="text-sm",
            ),
            rx.el.p(
                item["time"],
                class_name="text-xs text-gray-500 dark:text-gray-500 mt-0.5",
            ),
            class_name="flex-1 min-w-0",
        ),
        class_name="flex items-start gap-3 py-3",
    )


def recent_activity_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Recent Activity",
                class_name="text-base font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.button(
                "View all",
                class_name="text-xs font-medium text-violet-600 hover:text-violet-700",
            ),
            class_name="flex items-center justify-between mb-2",
        ),
        rx.el.div(
            rx.foreach(DashboardState.recent_activity, activity_item),
            class_name="divide-y divide-gray-100 dark:divide-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def sop_row(sop: SOPItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                "file-text",
                class_name="h-4 w-4 text-blue-600 dark:text-blue-400",
            ),
            class_name="h-9 w-9 rounded-lg bg-blue-50 dark:bg-blue-500/10 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                sop["title"],
                class_name="text-sm font-medium text-gray-900 dark:text-white truncate",
            ),
            rx.el.p(
                rx.el.span(sop["department"]),
                rx.el.span(" · ", class_name="text-gray-400"),
                rx.el.span(sop["author"]),
                rx.el.span(" · ", class_name="text-gray-400"),
                rx.el.span(sop["updated"]),
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5 truncate",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.el.span(
            sop["status"],
            class_name=rx.match(
                sop["status"],
                (
                    "Published",
                    "px-2 py-1 text-xs font-medium rounded-md bg-emerald-50 dark:bg-emerald-500/10 text-emerald-700 dark:text-emerald-400 w-fit",
                ),
                (
                    "Draft",
                    "px-2 py-1 text-xs font-medium rounded-md bg-amber-50 dark:bg-amber-500/10 text-amber-700 dark:text-amber-400 w-fit",
                ),
                "px-2 py-1 text-xs font-medium rounded-md bg-blue-50 dark:bg-blue-500/10 text-blue-700 dark:text-blue-400 w-fit",
            ),
        ),
        class_name="flex items-center gap-3 py-3",
    )


def recent_sops_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Recent SOPs",
                class_name="text-base font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.a(
                "Browse all",
                href="/sops",
                class_name="text-xs font-medium text-violet-600 hover:text-violet-700",
            ),
            class_name="flex items-center justify-between mb-2",
        ),
        rx.el.div(
            rx.foreach(DashboardState.recent_sops, sop_row),
            class_name="divide-y divide-gray-100 dark:divide-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def interview_row(item: InterviewItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    item["employee"][0],
                    class_name="text-sm font-semibold text-white",
                ),
                class_name="h-9 w-9 rounded-full bg-gradient-to-br from-violet-500 to-blue-500 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    item["employee"],
                    class_name="text-sm font-medium text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    rx.el.span(item["role"]),
                    rx.el.span(" · ", class_name="text-gray-400"),
                    rx.el.span(item["department"]),
                    class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
                ),
                class_name="flex-1 min-w-0",
            ),
            rx.el.span(
                f"{item['progress']}%",
                class_name="text-xs font-semibold text-gray-700 dark:text-gray-300",
            ),
            class_name="flex items-center gap-3",
        ),
        rx.el.div(
            rx.el.div(
                class_name="h-1.5 rounded-full bg-gradient-to-r from-violet-500 to-blue-500",
                style={"width": f"{item['progress']}%"},
            ),
            class_name="h-1.5 w-full bg-gray-100 dark:bg-gray-800 rounded-full mt-3 overflow-hidden",
        ),
        class_name="py-3",
    )


def recent_interviews_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Recent Interviews",
                class_name="text-base font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.a(
                "View all",
                href="/interviews",
                class_name="text-xs font-medium text-violet-600 hover:text-violet-700",
            ),
            class_name="flex items-center justify-between mb-2",
        ),
        rx.el.div(
            rx.foreach(DashboardState.recent_interviews, interview_row),
            class_name="divide-y divide-gray-100 dark:divide-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def dashboard_page() -> rx.Component:
    return rx.el.div(
        kpi_section(),
        rx.el.div(
            chart_card(
                "Interviews by Department",
                "Total captured interviews per team",
                interviews_chart(),
            ),
            chart_card(
                "AI Twin Usage",
                "Conversations across the last 7 days",
                twin_chart(),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4",
        ),
        rx.el.div(
            chart_card(
                "Knowledge Growth",
                "Knowledge records and SOPs growth over time",
                knowledge_chart(),
            ),
            recent_activity_card(),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-4 mt-4 [&>*:first-child]:lg:col-span-2",
        ),
        rx.el.div(
            recent_sops_card(),
            recent_interviews_card(),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4",
        ),
        class_name="space-y-0",
    )