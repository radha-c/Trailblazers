import reflex as rx
from typing import TypedDict


class KPI(TypedDict):
    label: str
    value: str
    change: str
    icon: str
    trend: str


class Activity(TypedDict):
    user: str
    action: str
    target: str
    time: str
    icon: str
    color: str


class SOPItem(TypedDict):
    title: str
    department: str
    author: str
    updated: str
    status: str


class InterviewItem(TypedDict):
    employee: str
    role: str
    department: str
    progress: int
    status: str


class DashboardState(rx.State):
    kpis: list[KPI] = [
        {
            "label": "Total Interviews",
            "value": "248",
            "change": "+12.4%",
            "icon": "mic",
            "trend": "up",
        },
        {
            "label": "Knowledge Records",
            "value": "1,432",
            "change": "+8.7%",
            "icon": "book-open",
            "trend": "up",
        },
        {
            "label": "SOP Documents",
            "value": "186",
            "change": "+3.2%",
            "icon": "file-text",
            "trend": "up",
        },
        {
            "label": "Departments",
            "value": "3",
            "change": "+0",
            "icon": "building-2",
            "trend": "neutral",
        },
        {
            "label": "AI Twin Conversations",
            "value": "5,621",
            "change": "+24.1%",
            "icon": "bot",
            "trend": "up",
        },
    ]

    interviews_by_department: list[dict[str, str | int]] = [
        {"department": "Software Dev", "interviews": 112},
        {"department": "Software Test", "interviews": 78},
        {"department": "IT Marketing", "interviews": 58},
    ]

    knowledge_growth: list[dict[str, str | int]] = [
        {"month": "Jan", "records": 420, "sops": 90},
        {"month": "Feb", "records": 580, "sops": 110},
        {"month": "Mar", "records": 720, "sops": 128},
        {"month": "Apr", "records": 910, "sops": 142},
        {"month": "May", "records": 1150, "sops": 162},
        {"month": "Jun", "records": 1432, "sops": 186},
    ]

    twin_usage: list[dict[str, str | int]] = [
        {"day": "Mon", "conversations": 720},
        {"day": "Tue", "conversations": 890},
        {"day": "Wed", "conversations": 1020},
        {"day": "Thu", "conversations": 950},
        {"day": "Fri", "conversations": 1120},
        {"day": "Sat", "conversations": 480},
        {"day": "Sun", "conversations": 441},
    ]

    recent_activity: list[Activity] = [
        {
            "user": "Sarah Chen",
            "action": "completed interview with",
            "target": "Marcus Lee",
            "time": "2 min ago",
            "icon": "check-circle",
            "color": "emerald",
        },
        {
            "user": "AI Twin",
            "action": "answered query in",
            "target": "Software Testing",
            "time": "12 min ago",
            "icon": "bot",
            "color": "violet",
        },
        {
            "user": "Priya Patel",
            "action": "published SOP",
            "target": "Release Management v3",
            "time": "1 hr ago",
            "icon": "file-plus",
            "color": "blue",
        },
        {
            "user": "David Kim",
            "action": "added knowledge record to",
            "target": "IT Marketing",
            "time": "3 hr ago",
            "icon": "book-plus",
            "color": "amber",
        },
        {
            "user": "Elena Rossi",
            "action": "started interview with",
            "target": "James Wong",
            "time": "5 hr ago",
            "icon": "mic",
            "color": "indigo",
        },
    ]

    recent_sops: list[SOPItem] = [
        {
            "title": "Release Management v3",
            "department": "Software Development",
            "author": "Priya Patel",
            "updated": "1 hour ago",
            "status": "Published",
        },
        {
            "title": "Bug Triage Workflow",
            "department": "Software Testing",
            "author": "Marcus Lee",
            "updated": "Yesterday",
            "status": "Published",
        },
        {
            "title": "Campaign Launch Checklist",
            "department": "IT Marketing",
            "author": "Elena Rossi",
            "updated": "2 days ago",
            "status": "Draft",
        },
        {
            "title": "Code Review Standards",
            "department": "Software Development",
            "author": "Sarah Chen",
            "updated": "3 days ago",
            "status": "Published",
        },
        {
            "title": "Test Environment Setup",
            "department": "Software Testing",
            "author": "James Wong",
            "updated": "4 days ago",
            "status": "Review",
        },
    ]

    recent_interviews: list[InterviewItem] = [
        {
            "employee": "Marcus Lee",
            "role": "Senior QA Engineer",
            "department": "Software Testing",
            "progress": 100,
            "status": "Completed",
        },
        {
            "employee": "James Wong",
            "role": "Backend Engineer",
            "department": "Software Development",
            "progress": 72,
            "status": "In Progress",
        },
        {
            "employee": "Aisha Khan",
            "role": "Marketing Lead",
            "department": "IT Marketing",
            "progress": 45,
            "status": "In Progress",
        },
        {
            "employee": "Tom Becker",
            "role": "DevOps Engineer",
            "department": "Software Development",
            "progress": 100,
            "status": "Completed",
        },
        {
            "employee": "Linh Tran",
            "role": "Test Architect",
            "department": "Software Testing",
            "progress": 30,
            "status": "In Progress",
        },
    ]