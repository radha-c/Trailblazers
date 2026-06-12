import reflex as rx


class UIState(rx.State):
    sidebar_collapsed: bool = False
    dark_mode: bool = False

    @rx.event
    def toggle_sidebar(self):
        self.sidebar_collapsed = not self.sidebar_collapsed

    @rx.event
    def toggle_dark_mode(self):
        self.dark_mode = not self.dark_mode