import reflex as rx


class AuthState(rx.State):
    is_authenticated: bool = False
    email: str = ""
    password: str = ""
    error: str = ""
    loading: bool = False

    @rx.event
    def login(self, form_data: dict):
        email = form_data.get("email", "").strip()
        password = form_data.get("password", "").strip()
        if not email or not password:
            self.error = "Please enter both email and password."
            return
        self.is_authenticated = True
        self.email = email
        self.error = ""
        return rx.redirect("/dashboard")

    @rx.event
    def logout(self):
        self.is_authenticated = False
        self.email = ""
        return rx.redirect("/")

    @rx.event
    def check_auth(self):
        if not self.is_authenticated:
            return rx.redirect("/")