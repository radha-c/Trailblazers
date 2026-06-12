import reflex as rx
from orgbrain_ai_development.states.settings_state import SettingsState
from orgbrain_ai_development.states.ui_state import UIState


def section_card(
    icon: str, title: str, subtitle: str, body: rx.Component
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.icon(
                    icon,
                    class_name="h-5 w-5 text-violet-600 dark:text-violet-400",
                ),
                class_name="h-10 w-10 rounded-xl bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center shrink-0",
            ),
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
            class_name="flex items-start gap-3 mb-5",
        ),
        body,
        class_name="bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl p-6",
    )


def text_field(
    label: str,
    value: rx.Var,
    on_change,
    placeholder: str = "",
    field_type: str = "text",
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-1.5 block",
        ),
        rx.el.input(
            type=field_type,
            default_value=value,
            placeholder=placeholder,
            on_change=on_change.debounce(300),
            class_name="w-full px-3.5 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
        ),
        class_name="flex-1",
    )


def select_field(
    label: str,
    value: rx.Var,
    on_change,
    options: list[str],
) -> rx.Component:
    return rx.el.div(
        rx.el.label(
            label,
            class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-1.5 block",
        ),
        rx.el.div(
            rx.el.select(
                rx.foreach(
                    options,
                    lambda opt: rx.el.option(opt, value=opt),
                ),
                default_value=value,
                on_change=on_change,
                class_name="w-full appearance-none px-3.5 py-2.5 pr-9 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
            ),
            rx.icon(
                "chevron-down",
                class_name="h-4 w-4 text-gray-400 absolute right-3 top-1/2 -translate-y-1/2 pointer-events-none",
            ),
            class_name="relative",
        ),
        class_name="flex-1",
    )


def profile_section() -> rx.Component:
    return section_card(
        "circle_user_round",
        "Profile",
        "Your personal information and preferences.",
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.span(
                        "SC",
                        class_name="text-xl font-bold text-white",
                    ),
                    class_name="h-16 w-16 rounded-full bg-gradient-to-br from-violet-600 to-blue-600 flex items-center justify-center shrink-0",
                ),
                rx.el.div(
                    rx.el.p(
                        "Profile picture",
                        class_name="text-sm font-semibold text-gray-900 dark:text-white",
                    ),
                    rx.el.p(
                        "PNG or JPG, max 2MB",
                        class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
                    ),
                    rx.el.div(
                        rx.el.button(
                            "Upload",
                            class_name="px-3 py-1.5 text-xs font-semibold rounded-md bg-violet-600 text-white hover:bg-violet-700",
                        ),
                        rx.el.button(
                            "Remove",
                            class_name="px-3 py-1.5 text-xs font-semibold rounded-md border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800",
                        ),
                        class_name="flex items-center gap-2 mt-2",
                    ),
                    class_name="flex-1",
                ),
                class_name="flex items-start gap-4 pb-5 border-b border-gray-100 dark:border-gray-800",
            ),
            rx.el.div(
                text_field(
                    "Full name",
                    SettingsState.full_name,
                    SettingsState.set_full_name,
                ),
                text_field(
                    "Job title",
                    SettingsState.job_title,
                    SettingsState.set_job_title,
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mt-5",
            ),
            rx.el.div(
                rx.el.label(
                    "Bio",
                    class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-1.5 block",
                ),
                rx.el.textarea(
                    default_value=SettingsState.bio,
                    on_change=SettingsState.set_bio.debounce(300),
                    rows=3,
                    class_name="w-full px-3.5 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-gray-50 dark:bg-gray-800 text-sm text-gray-900 dark:text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent resize-none",
                ),
                class_name="mt-4",
            ),
            rx.el.div(
                select_field(
                    "Timezone",
                    SettingsState.timezone,
                    SettingsState.set_timezone,
                    [
                        "America/Los_Angeles",
                        "America/New_York",
                        "Europe/London",
                        "Europe/Berlin",
                        "Asia/Singapore",
                        "Asia/Tokyo",
                    ],
                ),
                select_field(
                    "Language",
                    SettingsState.language,
                    SettingsState.set_language,
                    ["English", "Spanish", "French", "German", "Japanese"],
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4",
            ),
        ),
    )


def theme_swatch(color: str, label: str, hex_value: str) -> rx.Component:
    is_active = SettingsState.accent_color == color
    return rx.el.button(
        rx.el.div(
            class_name="h-8 w-8 rounded-lg",
            style={"backgroundColor": hex_value},
        ),
        rx.el.span(
            label,
            class_name="text-xs font-medium text-gray-700 dark:text-gray-300",
        ),
        on_click=lambda: SettingsState.set_accent_color(color),
        class_name=rx.cond(
            is_active,
            "flex flex-col items-center gap-2 p-3 rounded-xl border-2 border-violet-500 bg-violet-50/50 dark:bg-violet-500/10",
            "flex flex-col items-center gap-2 p-3 rounded-xl border-2 border-transparent hover:bg-gray-50 dark:hover:bg-gray-800",
        ),
    )


def theme_section() -> rx.Component:
    return section_card(
        "palette",
        "Appearance",
        "Customize how OrgBrain looks and feels.",
        rx.el.div(
            rx.el.div(
                rx.el.p(
                    "Color mode",
                    class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-2",
                ),
                rx.el.div(
                    rx.el.button(
                        rx.icon("sun", class_name="h-4 w-4"),
                        rx.el.span("Light", class_name="text-sm font-medium"),
                        on_click=rx.cond(
                            UIState.dark_mode,
                            UIState.toggle_dark_mode,
                            rx.noop(),
                        ),
                        class_name=rx.cond(
                            UIState.dark_mode,
                            "flex items-center gap-2 px-4 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-50",
                            "flex items-center gap-2 px-4 py-2.5 rounded-lg border-2 border-violet-500 bg-violet-50 dark:bg-violet-500/10 text-violet-700 dark:text-violet-300",
                        ),
                    ),
                    rx.el.button(
                        rx.icon("moon", class_name="h-4 w-4"),
                        rx.el.span("Dark", class_name="text-sm font-medium"),
                        on_click=rx.cond(
                            UIState.dark_mode,
                            rx.noop(),
                            UIState.toggle_dark_mode,
                        ),
                        class_name=rx.cond(
                            UIState.dark_mode,
                            "flex items-center gap-2 px-4 py-2.5 rounded-lg border-2 border-violet-500 bg-violet-50 dark:bg-violet-500/10 text-violet-700 dark:text-violet-300",
                            "flex items-center gap-2 px-4 py-2.5 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 hover:bg-gray-50",
                        ),
                    ),
                    class_name="flex items-center gap-3",
                ),
                class_name="pb-5 border-b border-gray-100 dark:border-gray-800",
            ),
            rx.el.div(
                rx.el.p(
                    "Accent color",
                    class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-2",
                ),
                rx.el.div(
                    theme_swatch("violet", "Violet", "#8b5cf6"),
                    theme_swatch("blue", "Blue", "#3b82f6"),
                    theme_swatch("emerald", "Emerald", "#10b981"),
                    theme_swatch("amber", "Amber", "#f59e0b"),
                    theme_swatch("rose", "Rose", "#f43f5e"),
                    class_name="grid grid-cols-5 gap-2",
                ),
                class_name="pt-5 pb-5 border-b border-gray-100 dark:border-gray-800",
            ),
            rx.el.div(
                rx.el.p(
                    "Density",
                    class_name="text-xs font-semibold text-gray-700 dark:text-gray-300 mb-2",
                ),
                rx.el.div(
                    rx.el.button(
                        "Comfortable",
                        on_click=lambda: SettingsState.set_density(
                            "comfortable"
                        ),
                        class_name=rx.cond(
                            SettingsState.density == "comfortable",
                            "px-4 py-2 rounded-lg text-xs font-semibold bg-violet-600 text-white",
                            "px-4 py-2 rounded-lg text-xs font-medium border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800",
                        ),
                    ),
                    rx.el.button(
                        "Compact",
                        on_click=lambda: SettingsState.set_density("compact"),
                        class_name=rx.cond(
                            SettingsState.density == "compact",
                            "px-4 py-2 rounded-lg text-xs font-semibold bg-violet-600 text-white",
                            "px-4 py-2 rounded-lg text-xs font-medium border border-gray-200 dark:border-gray-700 text-gray-700 dark:text-gray-300 hover:bg-gray-50 dark:hover:bg-gray-800",
                        ),
                    ),
                    class_name="flex items-center gap-2",
                ),
                class_name="pt-5",
            ),
        ),
    )


def organization_section() -> rx.Component:
    return section_card(
        "building-2",
        "Organization",
        "Settings that apply across your entire workspace.",
        rx.el.div(
            rx.el.div(
                text_field(
                    "Organization name",
                    SettingsState.organization_name,
                    SettingsState.set_organization_name,
                ),
                text_field(
                    "Domain",
                    SettingsState.organization_domain,
                    SettingsState.set_organization_domain,
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-4",
            ),
            rx.el.div(
                select_field(
                    "Organization size",
                    SettingsState.organization_size,
                    SettingsState.set_organization_size,
                    ["1-10", "11-50", "51-200", "201-500", "500+"],
                ),
                select_field(
                    "Default department",
                    SettingsState.default_department,
                    SettingsState.set_default_department,
                    [
                        "Software Development",
                        "Software Testing",
                        "IT Marketing",
                    ],
                ),
                class_name="grid grid-cols-1 md:grid-cols-2 gap-4 mt-4",
            ),
        ),
    )


def toggle(value: rx.Var[bool], on_click) -> rx.Component:
    return rx.el.button(
        rx.el.span(
            class_name=rx.cond(
                value,
                "h-4 w-4 rounded-full bg-white shadow-sm transform translate-x-5 transition-transform",
                "h-4 w-4 rounded-full bg-white shadow-sm transform translate-x-0.5 transition-transform",
            ),
        ),
        on_click=on_click,
        type="button",
        class_name=rx.cond(
            value,
            "h-5 w-10 rounded-full bg-violet-600 flex items-center transition-colors shrink-0",
            "h-5 w-10 rounded-full bg-gray-300 dark:bg-gray-700 flex items-center transition-colors shrink-0",
        ),
    )


def notification_row(
    icon: str,
    title: str,
    description: str,
    value: rx.Var[bool],
    on_click,
) -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.icon(
                icon,
                class_name="h-4 w-4 text-violet-600 dark:text-violet-400",
            ),
            class_name="h-9 w-9 rounded-lg bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center shrink-0",
        ),
        rx.el.div(
            rx.el.p(
                title,
                class_name="text-sm font-semibold text-gray-900 dark:text-white",
            ),
            rx.el.p(
                description,
                class_name="text-xs text-gray-500 dark:text-gray-400 mt-0.5",
            ),
            class_name="flex-1 min-w-0",
        ),
        toggle(value, on_click),
        class_name="flex items-center gap-3 py-3.5",
    )


def notifications_section() -> rx.Component:
    return section_card(
        "bell",
        "Notifications",
        "Choose what events should ping you.",
        rx.el.div(
            notification_row(
                "mic",
                "New interview completed",
                "Get notified when a teammate finishes a knowledge interview.",
                SettingsState.notify_new_interview,
                lambda: SettingsState.toggle_notify("new_interview"),
            ),
            notification_row(
                "file-check-2",
                "SOP published",
                "Notify me when a new SOP is published in any department.",
                SettingsState.notify_sop_published,
                lambda: SettingsState.toggle_notify("sop_published"),
            ),
            notification_row(
                "at-sign",
                "Twin mentions",
                "Alert me when an AI twin cites my interviews or SOPs.",
                SettingsState.notify_twin_mentions,
                lambda: SettingsState.toggle_notify("twin_mentions"),
            ),
            notification_row(
                "newspaper",
                "Weekly digest",
                "A summary of organizational knowledge activity each Monday.",
                SettingsState.notify_weekly_digest,
                lambda: SettingsState.toggle_notify("weekly_digest"),
            ),
            notification_row(
                "sparkles",
                "Product updates",
                "Hear about new OrgBrain features as they ship.",
                SettingsState.notify_product_updates,
                lambda: SettingsState.toggle_notify("product_updates"),
            ),
            class_name="divide-y divide-gray-100 dark:divide-gray-800 -my-3.5",
        ),
    )


def settings_page() -> rx.Component:
    return rx.el.div(
        rx.el.form(
            rx.el.div(
                profile_section(),
                theme_section(),
                organization_section(),
                notifications_section(),
                class_name="flex flex-col gap-4",
            ),
            rx.el.div(
                rx.el.div(
                    rx.cond(
                        SettingsState.saved_message != "",
                        rx.el.div(
                            rx.icon(
                                "message_circle_check",
                                class_name="h-4 w-4 text-emerald-600",
                            ),
                            rx.el.span(
                                SettingsState.saved_message,
                                class_name="text-xs font-medium text-emerald-700 dark:text-emerald-400",
                            ),
                            class_name="flex items-center gap-1.5",
                        ),
                        rx.fragment(),
                    ),
                    class_name="flex-1",
                ),
                rx.el.button(
                    "Discard changes",
                    type="button",
                    class_name="px-4 py-2 rounded-lg border border-gray-200 dark:border-gray-700 bg-white dark:bg-gray-800 text-gray-700 dark:text-gray-300 text-sm font-semibold hover:bg-gray-50 dark:hover:bg-gray-700",
                ),
                rx.el.button(
                    rx.icon("check", class_name="h-4 w-4"),
                    rx.el.span(
                        "Save changes", class_name="text-sm font-semibold"
                    ),
                    type="submit",
                    class_name="flex items-center gap-1.5 px-4 py-2 rounded-lg bg-gradient-to-br from-violet-600 to-blue-600 text-white hover:from-violet-700 hover:to-blue-700 shadow-sm",
                ),
                class_name="flex items-center gap-3 mt-6 sticky bottom-4 bg-white dark:bg-gray-900 border border-gray-200 dark:border-gray-800 rounded-xl px-4 py-3 shadow-sm",
            ),
            on_submit=SettingsState.save_settings,
            class_name="max-w-4xl",
        ),
    )