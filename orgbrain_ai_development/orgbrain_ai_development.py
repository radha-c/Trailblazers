import reflex as rx
from orgbrain_ai_development.components.login import login_page
from orgbrain_ai_development.components.shell import app_shell
from orgbrain_ai_development.components.dashboard import dashboard_page
from orgbrain_ai_development.components.interview import interview_page
from orgbrain_ai_development.components.knowledge import knowledge_page
from orgbrain_ai_development.components.sops import sop_page
from orgbrain_ai_development.components.twin_chat import twin_page
from orgbrain_ai_development.components.analytics import analytics_page
from orgbrain_ai_development.components.settings import settings_page
from orgbrain_ai_development.states.auth_state import AuthState


def index() -> rx.Component:
    return login_page()


def dashboard() -> rx.Component:
    return app_shell(
        dashboard_page(),
        title="Dashboard",
        subtitle="Welcome back — here's a snapshot of your organization's brain.",
    )


def placeholder(title: str, description: str, icon: str):
    def page():
        return app_shell(
            rx.el.div(
                rx.el.div(
                    rx.icon(
                        icon,
                        class_name="h-8 w-8 text-violet-600 dark:text-violet-400",
                    ),
                    class_name="h-16 w-16 rounded-2xl bg-violet-50 dark:bg-violet-500/10 flex items-center justify-center mx-auto mb-4",
                ),
                rx.el.h2(
                    title,
                    class_name="text-xl font-semibold text-gray-900 dark:text-white",
                ),
                rx.el.p(
                    description,
                    class_name="text-sm text-gray-500 dark:text-gray-400 mt-2 max-w-md mx-auto",
                ),
                rx.el.div(
                    rx.el.span(
                        "Coming in next phase",
                        class_name="text-xs font-medium px-3 py-1.5 rounded-full bg-violet-50 dark:bg-violet-500/10 text-violet-700 dark:text-violet-300",
                    ),
                    class_name="mt-4",
                ),
                class_name="bg-white dark:bg-gray-900 border border-dashed border-gray-300 dark:border-gray-700 rounded-2xl p-12 text-center",
            ),
            title=title,
            subtitle=description,
        )

    return page


app = rx.App(
    theme=rx.theme(appearance="light"),
    head_components=[
        rx.el.link(rel="preconnect", href="https://fonts.googleapis.com"),
        rx.el.link(
            rel="preconnect", href="https://fonts.gstatic.com", cross_origin=""
        ),
        rx.el.link(
            href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap",
            rel="stylesheet",
        ),
    ],
)


def interviews() -> rx.Component:
    return app_shell(
        interview_page(),
        title="Interview Agent",
        subtitle="Capture organizational knowledge through guided interviews.",
    )


def knowledge() -> rx.Component:
    return app_shell(
        knowledge_page(),
        title="Knowledge Hub",
        subtitle="Search, browse, and organize your captured organizational knowledge.",
    )


def sops() -> rx.Component:
    return app_shell(
        sop_page(),
        title="SOP Center",
        subtitle="Author, publish, and govern Standard Operating Procedures.",
    )


def twins() -> rx.Component:
    return app_shell(
        twin_page(),
        title="AI Twin Chat",
        subtitle="Converse with department-level AI twins built from your team's expertise.",
    )


def analytics() -> rx.Component:
    return app_shell(
        analytics_page(),
        title="Analytics",
        subtitle="Coverage, participation, SOP growth, and twin usage metrics.",
    )


def settings() -> rx.Component:
    return app_shell(
        settings_page(),
        title="Settings",
        subtitle="Profile, theme, organization, and notification preferences.",
    )


app.add_page(index, route="/")
app.add_page(dashboard, route="/dashboard", on_load=AuthState.check_auth)
app.add_page(interviews, route="/interviews", on_load=AuthState.check_auth)
app.add_page(knowledge, route="/knowledge", on_load=AuthState.check_auth)
app.add_page(sops, route="/sops", on_load=AuthState.check_auth)
app.add_page(twins, route="/twins", on_load=AuthState.check_auth)
app.add_page(analytics, route="/analytics", on_load=AuthState.check_auth)
app.add_page(settings, route="/settings", on_load=AuthState.check_auth)