import reflex as rx
from orgbrain_ai_development.states.auth_state import AuthState


def login_page() -> rx.Component:
    return rx.el.div(
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "brain-circuit", class_name="h-7 w-7 text-white"
                        ),
                        class_name="h-12 w-12 rounded-xl bg-gradient-to-br from-violet-600 to-blue-600 flex items-center justify-center mb-6",
                    ),
                    rx.el.h1(
                        "Welcome to OrgBrain AI",
                        class_name="text-2xl font-bold text-gray-900 tracking-tight",
                    ),
                    rx.el.p(
                        "Capture institutional knowledge, build AI twins, and turn organizational expertise into a living, queryable brain.",
                        class_name="text-sm text-gray-500 mt-2 leading-relaxed",
                    ),
                ),
                rx.el.form(
                    rx.el.div(
                        rx.el.label(
                            "Work email",
                            class_name="text-xs font-semibold text-gray-700 mb-1.5 block",
                        ),
                        rx.el.input(
                            type="email",
                            name="email",
                            placeholder="you@company.com",
                            default_value="sarah.chen@orgbrain.ai",
                            class_name="w-full px-3.5 py-2.5 rounded-lg border border-gray-200 bg-gray-50 text-sm text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                        ),
                        class_name="mb-4",
                    ),
                    rx.el.div(
                        rx.el.div(
                            rx.el.label(
                                "Password",
                                class_name="text-xs font-semibold text-gray-700",
                            ),
                            rx.el.a(
                                "Forgot?",
                                href="#",
                                class_name="text-xs font-medium text-violet-600 hover:text-violet-700",
                            ),
                            class_name="flex items-center justify-between mb-1.5",
                        ),
                        rx.el.input(
                            type="password",
                            name="password",
                            placeholder="Enter your password",
                            default_value="demo1234",
                            class_name="w-full px-3.5 py-2.5 rounded-lg border border-gray-200 bg-gray-50 text-sm text-gray-900 placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-violet-500 focus:border-transparent",
                        ),
                        class_name="mb-5",
                    ),
                    rx.cond(
                        AuthState.error != "",
                        rx.el.div(
                            rx.icon(
                                "circle_alert", class_name="h-4 w-4 shrink-0"
                            ),
                            rx.el.span(AuthState.error, class_name="text-xs"),
                            class_name="flex items-center gap-2 px-3 py-2 mb-4 rounded-lg bg-red-50 text-red-700",
                        ),
                        rx.fragment(),
                    ),
                    rx.el.button(
                        rx.el.span("Sign in to OrgBrain"),
                        rx.icon("arrow-right", class_name="h-4 w-4"),
                        type="submit",
                        class_name="w-full flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg bg-gradient-to-r from-violet-600 to-blue-600 text-white text-sm font-semibold hover:from-violet-700 hover:to-blue-700 transition-all shadow-sm",
                    ),
                    rx.el.div(
                        rx.el.div(class_name="flex-1 h-px bg-gray-200"),
                        rx.el.span(
                            "or continue with",
                            class_name="text-xs text-gray-400 px-3",
                        ),
                        rx.el.div(class_name="flex-1 h-px bg-gray-200"),
                        class_name="flex items-center my-5",
                    ),
                    rx.el.div(
                        rx.el.button(
                            rx.icon("omega", class_name="h-4 w-4"),
                            rx.el.span(
                                "Google", class_name="text-sm font-medium"
                            ),
                            type="button",
                            class_name="flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg border border-gray-200 bg-white text-gray-700 hover:bg-gray-50",
                        ),
                        rx.el.button(
                            rx.icon("git_fork", class_name="h-4 w-4"),
                            rx.el.span("SSO", class_name="text-sm font-medium"),
                            type="button",
                            class_name="flex items-center justify-center gap-2 px-4 py-2.5 rounded-lg border border-gray-200 bg-white text-gray-700 hover:bg-gray-50",
                        ),
                        class_name="grid grid-cols-2 gap-3",
                    ),
                    on_submit=AuthState.login,
                    reset_on_submit=False,
                    class_name="mt-8",
                ),
                rx.el.p(
                    "By signing in, you agree to OrgBrain's Terms and Privacy Policy.",
                    class_name="text-xs text-gray-400 text-center mt-6",
                ),
                class_name="w-full max-w-md bg-white border border-gray-200 rounded-2xl p-8 shadow-sm",
            ),
            class_name="flex-1 flex items-center justify-center p-6",
        ),
        rx.el.div(
            rx.el.div(
                rx.el.div(
                    rx.el.div(
                        rx.icon(
                            "sparkles", class_name="h-4 w-4 text-violet-300"
                        ),
                        rx.el.span(
                            "Enterprise AI Platform",
                            class_name="text-xs font-medium tracking-wide uppercase text-violet-200",
                        ),
                        class_name="flex items-center gap-2 mb-6",
                    ),
                    rx.el.h2(
                        "Your organization's collective intelligence, instantly accessible.",
                        class_name="text-3xl xl:text-4xl font-bold text-white leading-tight tracking-tight",
                    ),
                    rx.el.p(
                        "OrgBrain AI captures expertise from every team member, builds department-level AI twins, and surfaces SOPs and knowledge on demand — so nothing critical is ever lost.",
                        class_name="text-base text-violet-100/80 mt-4 leading-relaxed max-w-md",
                    ),
                    rx.el.div(
                        feature_pill("mic", "Interview Agent"),
                        feature_pill("book-open", "Knowledge Hub"),
                        feature_pill("file-text", "SOP Center"),
                        feature_pill("bot", "AI Twins"),
                        class_name="flex flex-wrap gap-2 mt-8",
                    ),
                    class_name="max-w-lg",
                ),
                class_name="flex items-center justify-center h-full p-12",
            ),
            class_name="hidden lg:block flex-1 bg-gradient-to-br from-violet-700 via-violet-600 to-blue-700 relative overflow-hidden",
        ),
        class_name="min-h-screen flex bg-gray-50 font-['Inter']",
    )


def feature_pill(icon: str, label: str) -> rx.Component:
    return rx.el.div(
        rx.icon(icon, class_name="h-3.5 w-3.5"),
        rx.el.span(label, class_name="text-xs font-medium"),
        class_name="flex items-center gap-1.5 px-3 py-1.5 rounded-full bg-white/10 backdrop-blur-sm text-white border border-white/20",
    )