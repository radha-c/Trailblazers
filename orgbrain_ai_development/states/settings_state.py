import reflex as rx


class SettingsState(rx.State):
    full_name: str = "Sarah Chen"
    job_title: str = "Head of Knowledge Operations"
    bio: str = (
        "Building OrgBrain so nothing critical lives in just one person's head."
    )
    timezone: str = "America/Los_Angeles"
    language: str = "English"

    organization_name: str = "OrgBrain AI"
    organization_domain: str = "orgbrain.ai"
    organization_size: str = "51-200"
    default_department: str = "Software Development"

    accent_color: str = "violet"
    density: str = "comfortable"

    notify_new_interview: bool = True
    notify_sop_published: bool = True
    notify_twin_mentions: bool = True
    notify_weekly_digest: bool = False
    notify_product_updates: bool = True

    saved_message: str = ""

    @rx.event
    def set_full_name(self, value: str):
        self.full_name = value

    @rx.event
    def set_job_title(self, value: str):
        self.job_title = value

    @rx.event
    def set_bio(self, value: str):
        self.bio = value

    @rx.event
    def set_timezone(self, value: str):
        self.timezone = value

    @rx.event
    def set_language(self, value: str):
        self.language = value

    @rx.event
    def set_organization_name(self, value: str):
        self.organization_name = value

    @rx.event
    def set_organization_domain(self, value: str):
        self.organization_domain = value

    @rx.event
    def set_organization_size(self, value: str):
        self.organization_size = value

    @rx.event
    def set_default_department(self, value: str):
        self.default_department = value

    @rx.event
    def set_accent_color(self, value: str):
        self.accent_color = value

    @rx.event
    def set_density(self, value: str):
        self.density = value

    @rx.event
    def toggle_notify(self, key: str):
        if key == "new_interview":
            self.notify_new_interview = not self.notify_new_interview
        elif key == "sop_published":
            self.notify_sop_published = not self.notify_sop_published
        elif key == "twin_mentions":
            self.notify_twin_mentions = not self.notify_twin_mentions
        elif key == "weekly_digest":
            self.notify_weekly_digest = not self.notify_weekly_digest
        elif key == "product_updates":
            self.notify_product_updates = not self.notify_product_updates

    @rx.event
    def save_settings(self, form_data: dict):
        self.saved_message = "Settings saved successfully."
        return rx.toast("Settings saved successfully.", duration=3000)