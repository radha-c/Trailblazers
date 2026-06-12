import reflex as rx
from typing import TypedDict


class AnalyticsKPI(TypedDict):
    label: str
    value: str
    change: str
    icon: str
    trend: str


class CoverageItem(TypedDict):
    department: str
    coverage: int
    interviewed: int
    total: int


class AnalyticsState(rx.State):
    timeframe: str = "30d"
    timeframes: list[str] = ["7d", "30d", "90d", "12mo"]

    kpis: list[AnalyticsKPI] = [
        {
            "label": "Knowledge Coverage",
            "value": "78%",
            "change": "+6.2%",
            "icon": "shield-check",
            "trend": "up",
        },
        {
            "label": "Active Contributors",
            "value": "47",
            "change": "+12",
            "icon": "users",
            "trend": "up",
        },
        {
            "label": "SOPs Published",
            "value": "186",
            "change": "+18",
            "icon": "file-check-2",
            "trend": "up",
        },
        {
            "label": "Twin Conversations",
            "value": "5,621",
            "change": "+24.1%",
            "icon": "messages-square",
            "trend": "up",
        },
    ]

    coverage_by_department: list[CoverageItem] = [
        {
            "department": "Software Development",
            "coverage": 84,
            "interviewed": 21,
            "total": 25,
        },
        {
            "department": "Software Testing",
            "coverage": 76,
            "interviewed": 13,
            "total": 17,
        },
        {
            "department": "IT Marketing",
            "coverage": 72,
            "interviewed": 13,
            "total": 18,
        },
    ]

    participation: list[dict[str, str | int]] = [
        {"department": "Software Dev", "completed": 21, "in_progress": 4},
        {"department": "Software Test", "completed": 13, "in_progress": 4},
        {"department": "IT Marketing", "completed": 13, "in_progress": 5},
    ]

    sop_growth: list[dict[str, str | int]] = [
        {"month": "Jan", "published": 90, "drafts": 14},
        {"month": "Feb", "published": 110, "drafts": 18},
        {"month": "Mar", "published": 128, "drafts": 22},
        {"month": "Apr", "published": 142, "drafts": 19},
        {"month": "May", "published": 162, "drafts": 24},
        {"month": "Jun", "published": 186, "drafts": 27},
    ]

    twin_usage: list[dict[str, str | int]] = [
        {"day": "Mon", "dev": 320, "test": 220, "mkt": 180},
        {"day": "Tue", "dev": 410, "test": 280, "mkt": 200},
        {"day": "Wed", "dev": 480, "test": 310, "mkt": 230},
        {"day": "Thu", "dev": 440, "test": 290, "mkt": 220},
        {"day": "Fri", "dev": 510, "test": 340, "mkt": 270},
        {"day": "Sat", "dev": 220, "test": 140, "mkt": 120},
        {"day": "Sun", "dev": 200, "test": 130, "mkt": 111},
    ]

    top_topics: list[dict[str, str | int]] = [
        {"topic": "Release Management", "queries": 412},
        {"topic": "Bug Triage", "queries": 358},
        {"topic": "Incident Response", "queries": 289},
        {"topic": "Campaign Launch", "queries": 241},
        {"topic": "Editorial Workflow", "queries": 198},
        {"topic": "Test Environments", "queries": 174},
    ]

    @rx.event
    def set_timeframe(self, timeframe: str):
        self.timeframe = timeframe