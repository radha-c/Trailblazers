import reflex as rx
from orgbrain_ai_development.states.interview_state import InterviewState, Employee, Message


def department_tab(dept: str) -> rx.Component:
    is_active = InterviewState.selected_department == dept
    return rx.el.button(
        dept,
        on_click=lambda: InterviewState.select_department(dept),
        class_name=rx.cond(
            is_active,
            "px-3 py-1.5 rounded-lg text-xs font-semibold bg-violet-600 text-white",
            "px-3 py-1.5 rounded-lg text-xs font-medium bg-gray-100 dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-200 dark:hover:bg-gray-700",
        ),
    )


def employee_card(emp: Employee) -> rx.Component:
    is_selected = InterviewState.selected_employee_id == emp["id"]
    return rx.el.button(
        rx.el.div(
            rx.el.span(
                emp["avatar_initials"],
                class_name="text-sm font-semibold text-white",
            ),
            class_name="h-10 w-10 rounded-full bg-gradient-to-br from-violet-500 to-blue-500 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                emp["name"],
                class_name="text-sm font-medium text-gray-900 dark:text-white text-left truncate",
            ),
            rx.el.p(
                emp["role"],
                class_name="text-xs text-gray-500 dark:text-gray-400 text-left truncate",
            ),
            class_name="flex-1 min-w-0",
        ),
        on_click=lambda: InterviewState.select_employee(emp["id"]),
        class_name=rx.cond(
            is_selected,
            "flex items-center gap-3 w-full px-3 py-2.5 rounded-lg bg-violet-50 dark:bg-violet-500/10 border border-violet-200 dark:border-violet-500/30",
            "flex items-center gap-3 w-full px-3 py-2.5 rounded-lg hover:bg-gray-50 dark:hover:bg-gray-800 border border-transparent",
        ),
    )


def employee_panel() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.h3(
                "Employees",
                class_name="text-sm font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.span(
                InterviewState.filtered_employees.length().to_string(),
                class_name="text-xs font-medium px-2 py-0.5 rounded-md bg-gray-100 dark:bg-gray-800 text-gray-600 dark:text-gray-400",
            ),
            class_name="flex items-center justify-between mb-3",
        ),
        rx.el.div(
            rx.foreach(InterviewState.filtered_employees, employee_card),
            class_name="flex flex-col gap-1",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-4",
    )


def skill_pill(skill: str) -> rx.Component:
    return rx.el.span(
        skill,
        class_name="text-xs font-medium px-2 py-1 rounded-md bg-violet-50 dark:bg-violet-500/10 text-violet-700 dark:text-violet-300 w-fit",
    )


def profile_card() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    InterviewState.selected_employee["avatar_initials"],
                    class_name="text-lg font-semibold text-white",
                ),
                class_name="h-14 w-14 rounded-full bg-gradient-to-br from-violet-500 to-blue-500 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.p(
                    InterviewState.selected_employee["name"],
                    class_name="text-base font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    InterviewState.selected_employee["role"],
                    class_name="text-sm text-gray-600 dark:text-gray-400",
                ),
                rx.el.div(
                    rx.icon("mail", class_name="h-3 w-3"),
                    rx.el.span(
                        InterviewState.selected_employee["email"],
                        class_name="text-xs",
                    ),
                    class_name="flex items-center gap-1 text-gray-500 dark:text-gray-400 mt-1",
                ),
                class_name="flex-1 min-w-0",
            ),
            rx.el.div(
                rx.el.p(
                    "Tenure",
                    class_name="text-xs text-gray-500 dark:text-gray-400",
                ),
                rx.el.p(
                    InterviewState.selected_employee["tenure"],
                    class_name="text-sm font-semibold text-gray-900 dark:text-white",
                ),
                class_name="text-right",
            ),
            class_name="flex items-start gap-4",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.span(
                    "Interview progress",
                    class_name="text-xs font-medium text-gray-600 dark:text-gray-400",
                ),
                rx.el.span(
                    f"{InterviewState.progress}%",
                    class_name="text-xs font-semibold text-violet-700 dark:text-violet-300",
                ),
                class_name="flex items-center justify-between mb-1.5",
            ),
            rx.el.div(
                rx.el.div(
                    class_name="h-1.5 rounded-full bg-gradient-to-r from-violet-500 to-blue-500",
                    style={"width": f"{InterviewState.progress}%"},
                ),
                class_name="h-1.5 w-full bg-gray-100 dark:bg-gray-800 rounded-full overflow-hidden",
            ),
            rx.el.div(
                rx.el.div(
                    rx.icon("message-circle", class_name="h-3 w-3"),
                    rx.el.span(
                        f"{InterviewState.question_count} questions asked",
                        class_name="text-xs",
                    ),
                    class_name="flex items-center gap-1 text-gray-500 dark:text-gray-400",
                ),
                rx.el.div(
                    rx.icon("clock", class_name="h-3 w-3"),
                    rx.el.span("Active session", class_name="text-xs"),
                    class_name="flex items-center gap-1 text-gray-500 dark:text-gray-400",
                ),
                class_name="flex items-center gap-4 mt-2",
            ),
            class_name="mt-4 pt-4 border-t border-gray-100 dark:border-gray-800",
        ),
        rx.el.div(
            rx.el.p(
                "Expertise",
                class_name="text-xs font-medium text-gray-600 dark:text-gray-400 mb-2",
            ),
            rx.el.div(
                rx.foreach(
                    InterviewState.selected_employee["skills"], skill_pill
                ),
                class_name="flex flex-wrap gap-1.5",
            ),
            class_name="mt-4 pt-4 border-t border-gray-100 dark:border-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-5",
    )


def message_bubble(msg: Message) -> rx.Component:
    is_agent = msg["role"] == "agent"
    return rx.cond(
        is_agent,
        rx.el.div(
            rx.el.div(
                rx.icon(
                    "bot",
                    class_name="h-4 w-4 text-violet-600 dark:text-violet-400",
                ),
                class_name="h-8 w-8 rounded-full bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center shrink-0",
            ),
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "Interview Agent",
                        class_name="text-xs font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.span(
                        msg["time"],
                        class_name="text-xs text-gray-400",
                    ),
                    class_name="flex items-center gap-2 mb-1",
                ),
                rx.el.div(
                    rx.el.p(
                        msg["content"],
                        class_name="text-sm text-gray-700 dark:text-gray-200 leading-relaxed",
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
                        InterviewState.selected_employee["name"],
                        class_name="text-xs font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.span(
                        msg["time"],
                        class_name="text-xs text-violet-200",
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
                rx.el.span(
                    InterviewState.selected_employee["avatar_initials"],
                    class_name="text-xs font-semibold text-white",
                ),
                class_name="h-8 w-8 rounded-full bg-gradient-to-br from-violet-500 to-blue-500 flex items-center justify-center shrink-0",
            ),
            class_name="flex items-start gap-3",
        ),
    )


def transcript_panel() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        "mic",
                        class_name="h-4 w-4 text-violet-600 dark:text-violet-400",
                    ),
                    class_name="h-8 w-8 rounded-lg bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center",
                ),
                rx.el.div(
                    rx.el.p(
                        "Interview transcript",
                        class_name="text-sm font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.p(
                        "Captured live and indexed for AI Twin training",
                        class_name="text-xs text-gray-500 dark:text-gray-400",
                    ),
                ),
                class_name="flex items-center gap-3",
            ),
            rx.el.div(
                rx.el.span(
                    class_name="h-2 w-2 rounded-full bg-emerald-500 animate-pulse"
                ),
                rx.el.span(
                    "Recording",
                    class_name="text-xs font-medium text-emerald-700 dark:text-emerald-400",
                ),
                class_name="flex items-center gap-1.5 px-2.5 py-1 rounded-md bg-emerald-50 dark:bg-emerald-500/10",
            ),
            class_name="flex items-center justify-between px-5 py-4 border-b border-gray-200 dark:border-gray-800",
        ),
        rx.el.div(
            rx.cond(
                InterviewState.current_transcript.length() > 0,
                rx.el.div(
                    rx.foreach(
                        InterviewState.current_transcript, message_bubble
                    ),
                    class_name="flex flex-col gap-5",
                ),
                rx.el.div(
                    rx.icon(
                        "mic-off",
                        class_name="h-10 w-10 text-gray-300 dark:text-gray-700 mx-auto mb-3",
                    ),
                    rx.el.p(
                        "No interview started yet",
                        class_name="text-sm font-semibold text-gray-700 dark:text-gray-300",
                    ),
                    rx.el.p(
                        "Send the first question to begin capturing knowledge.",
                        class_name="text-xs text-gray-500 dark:text-gray-400 mt-1",
                    ),
                    class_name="text-center py-12",
                ),
            ),
            class_name="px-5 py-5 max-h-[520px] overflow-y-auto",
        ),
        rx.el.form(
            rx.el.div(
                rx.el.input(
                    placeholder="Ask a follow-up question...",
                    name="message",
                    default_value=InterviewState.user_input,
                    key=InterviewState.selected_employee_id,
                    class_name="flex-1 px-3.5 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                ),
                rx.el.button(
                    rx.icon("send", class_name="h-4 w-4"),
                    type="submit",
                    class_name="h-10 w-10 flex items-center justify-center rounded-lg bg-gradient-to-br from-violet-600 to-blue-600 text-white hover:from-violet-700 hover:to-blue-700 transition-colors shrink-0",
                ),
                class_name="flex items-center gap-2",
            ),
            on_submit=InterviewState.send_message,
            reset_on_submit=True,
            class_name="px-5 py-4 border-t border-gray-200 dark:border-gray-800",
        ),
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl flex flex-col",
    )


def interview_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.foreach(InterviewState.departments, department_tab),
            class_name="flex items-center gap-2 mb-5 flex-wrap",
        ),
        rx.el.div(
            rx.el.div(
                employee_panel(),
                class_name="lg:col-span-1",
            ),
            rx.el.div(
                profile_card(),
                transcript_panel(),
                class_name="lg:col-span-2 flex flex-col gap-4",
            ),
            class_name="grid grid-cols-1 lg:grid-cols-3 gap-4",
        ),
    )