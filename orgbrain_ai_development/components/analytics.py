import reflex as rx
from orgbrain_ai_development.states.analytics_state import (
    AnalyticsState,
    AnalyticsKPI,
    CoverageItem,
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


def kpi_card(kpi: AnalyticsKPI) -> rx.Component:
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
                rx.icon("trending-up", class_name="h-3 w-3"),
                rx.el.span(kpi["change"], class_name="text-xs font-semibold"),
                class_name="flex items-center gap-1 px-2 py-1 rounded-md bg-emerald-50 dark:bg-emerald-500/10 text-emerald-600 dark:text-emerald-400",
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
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def timeframe_button(tf: str) -> rx.Component:
    is_active = AnalyticsState.timeframe == tf
    return rx.el.button(
        tf,
        on_click=lambda: AnalyticsState.set_timeframe(tf),
        class_name=rx.cond(
            is_active,
            "px-3 py-1.5 rounded-md text-xs font-semibold bg-violet-600 text-white",
            "px-3 py-1.5 rounded-md text-xs font-medium text-gray-600 dark:text-gray-400 hover:bg-gray-100 dark:hover:bg-gray-800",
        ),
    )


def chart_card(
    title: str, subtitle: str, chart: rx.Component, legend: rx.Component = None
) -> rx.Component:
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
            rx.cond(legend is not None, legend, rx.fragment()),
            class_name="flex items-start justify-between mb-4",
        ),
        chart,
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def coverage_row(item: CoverageItem) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "building-2",
                    class_name="h-4 w-4 text-violet-600 dark:text-violet-400",
                ),
                class_name="h-8 w-8 rounded-lg bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center",
            ),
            rx.el.div(
                rx.el.p(
                    item["department"],
                    class_name="text-sm font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    f"{item['interviewed']} of {item['total']} interviewed",
                    class_name="text-xs text-gray-500 dark:text-gray-400",
                ),
            ),
            class_name="flex items-center gap-3 flex-1 min-w-0",
        ),
        rx.el.div(
            rx.el.span(
                f"{item['coverage']}%",
                class_name="text-sm font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="h-1.5 rounded-full bg-gradient-to-r from-violet-500 to-blue-500",
                    style={"width": f"{item['coverage']}%"},
                ),
                class_name="h-1.5 w-32 bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden mt-1.5",
            ),
            class_name="text-right",
        ),
        class_name="flex items-center justify-between py-3",
    )


def coverage_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Knowledge Coverage by Department",
                class_name="text-base font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                "Percentage of team members with completed interviews",
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
            ),
            class_name="mb-2",
        ),
        rx.el.div(
            rx.foreach(AnalyticsState.coverage_by_department, coverage_row),
            class_name="divide-y divide-gray-100 dark:divide-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def participation_chart() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.cartesian_grid(
            horizontal=True, vertical=False, class_name="opacity-25"
        ),
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.bar(
            data_key="completed",
            stack_id="a",
            fill="#8b5cf6",
            radius=[0, 0, 0, 0],
        ),
        rx.recharts.bar(
            data_key="in_progress",
            stack_id="a",
            fill="#c4b5fd",
            radius=[6, 6, 0, 0],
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
        data=AnalyticsState.participation,
        width="100%",
        height=260,
        bar_size=48,
        margin={"left": 0, "right": 10, "top": 10, "bottom": 0},
    )


def sop_growth_chart() -> rx.Component:
    return rx.recharts.line_chart(
        rx.recharts.cartesian_grid(
            horizontal=True, vertical=False, class_name="opacity-25"
        ),
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.line(
            data_key="published",
            stroke="#8b5cf6",
            stroke_width=2,
            type_="natural",
            dot=False,
        ),
        rx.recharts.line(
            data_key="drafts",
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
        data=AnalyticsState.sop_growth,
        width="100%",
        height=260,
        margin={"left": 0, "right": 10, "top": 10, "bottom": 0},
    )


def twin_usage_chart() -> rx.Component:
    return rx.recharts.bar_chart(
        rx.recharts.cartesian_grid(
            horizontal=True, vertical=False, class_name="opacity-25"
        ),
        rx.recharts.graphing_tooltip(**TOOLTIP_PROPS),
        rx.recharts.bar(
            data_key="dev", stack_id="a", fill="#8b5cf6", radius=[0, 0, 0, 0]
        ),
        rx.recharts.bar(
            data_key="test", stack_id="a", fill="#3b82f6", radius=[0, 0, 0, 0]
        ),
        rx.recharts.bar(
            data_key="mkt", stack_id="a", fill="#10b981", radius=[6, 6, 0, 0]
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
        data=AnalyticsState.twin_usage,
        width="100%",
        height=260,
        bar_size=28,
        margin={"left": 0, "right": 10, "top": 10, "bottom": 0},
    )


def legend_dot(color: str, label: str) -> rx.Component:
    return rx.el.div(
        rx.el.span(
            class_name="w-2.5 h-2.5 rounded-sm",
            style={"backgroundColor": color},
        ),
        rx.el.span(
            label,
            class_name="text-xs text-gray-600 dark:text-gray-400",
        ),
        class_name="flex items-center gap-1.5",
    )


def topic_row(item: dict, index: int) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.span(
                (index + 1).to_string(),
                class_name="text-xs font-semibold text-violet-700 dark:text-violet-300",
            ),
            class_name="h-7 w-7 rounded-md bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                item["topic"],
                class_name="text-sm font-medium text-gray-900 dark:text-white truncate",
            ),
            rx.el.p(
                f"{item['queries']} queries",
                class_name="text-xs text-gray-500 dark:text-gray-400",
            ),
            class_name="flex-1 min-w-0",
        ),
        rx.icon("chevron-right", class_name="h-4 w-4 text-gray-400 shrink-0"),
        class_name="flex items-center gap-3 py-2.5 hover:bg-gray-50 dark:hover:bg-gray-800 rounded-lg px-2 -mx-2 cursor-pointer",
    )


def top_topics_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Top Twin Topics",
                class_name="text-base font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                "Most frequently asked subjects across all twins",
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
            ),
            class_name="mb-2",
        ),
        rx.el.div(
            rx.foreach(
                AnalyticsState.top_topics,
                lambda item, idx: topic_row(item, idx),
            ),
            class_name="divide-y divide-gray-100 dark:divide-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def analytics_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.foreach(AnalyticsState.timeframes, timeframe_button),
                class_name="inline-flex items-center gap-1 p-1 rounded-lg bg-gray-100 dark:bg-gray-800",
            ),
            rx.el.button(
                rx.icon("download", class_name="h-3.5 w-3.5"),
                rx.el.span("Export report", class_name="text-xs font-semibold"),
                class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-700",
            ),
            class_name="flex items-center justify-between mb-5",
        ),
        rx.el.div(
            rx.foreach(AnalyticsState.kpis, kpi_card),
            class_name="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-4",
        ),
        rx.el.div(
            chart_card(
                "Department Participation",
                "Completed vs in-progress interviews",
                participation_chart(),
                rx.el.div(
                    legend_dot("#8b5cf6", "Completed"),
                    legend_dot("#c4b5fd", "In progress"),
                    class_name="flex items-center gap-3",
                ),
            ),
            chart_card(
                "SOP Growth",
                "Published and draft SOPs over time",
                sop_growth_chart(),
                rx.el.div(
                    legend_dot("#8b5cf6", "Published"),
                    legend_dot("#3b82f6", "Drafts"),
                    class_name="flex items-center gap-3",
                ),
            ),
            class_name="grid grid-cols-1 lg:grid-cols-2 gap-4 mt-4",
        ),
        rx.el.div(
            chart_card(
                "Twin Usage by Department",
                "Daily conversations across all department twins",
                twin_usage_chart(),
                rx.el.div(
                    legend_dot("#8b5cf6", "Development"),
                    legend_dot("#3b82f6", "Testing"),
                    legend_dot("#10b981", "Marketing"),
                    class_name="flex items-center gap-3",
                ),
            ),
            top_topics_card(),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-4 mt-4 [&>*:first-child]:lg:col-span-2",
        ),
        coverage_card_wrapper(),
    )


def coverage_card_wrapper() -> rx.Component:
    return rx.el.div(
        coverage_card(),
        class_name="mt-4",
    )