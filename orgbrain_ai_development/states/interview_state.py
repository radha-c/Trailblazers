import reflex as rx
from typing import TypedDict


class Employee(TypedDict):
    id: str
    name: str
    role: str
    department: str
    email: str
    tenure: str
    skills: list[str]
    avatar_initials: str


class Message(TypedDict):
    role: str
    content: str
    time: str


class InterviewState(rx.State):
    departments: list[str] = [
        "Software Development",
        "Software Testing",
        "IT Marketing",
    ]
    selected_department: str = "Software Development"
    selected_employee_id: str = "emp_1"
    user_input: str = ""

    employees: list[Employee] = [
        {
            "id": "emp_1",
            "name": "James Wong",
            "role": "Senior Backend Engineer",
            "department": "Software Development",
            "email": "james.wong@orgbrain.ai",
            "tenure": "4 yrs 2 mo",
            "skills": ["Python", "PostgreSQL", "Microservices", "Kafka", "AWS"],
            "avatar_initials": "JW",
        },
        {
            "id": "emp_2",
            "name": "Tom Becker",
            "role": "DevOps Engineer",
            "department": "Software Development",
            "email": "tom.becker@orgbrain.ai",
            "tenure": "3 yrs 6 mo",
            "skills": ["Kubernetes", "Terraform", "CI/CD", "Observability"],
            "avatar_initials": "TB",
        },
        {
            "id": "emp_3",
            "name": "Priya Patel",
            "role": "Engineering Lead",
            "department": "Software Development",
            "email": "priya.patel@orgbrain.ai",
            "tenure": "6 yrs 1 mo",
            "skills": ["System Design", "Mentoring", "Release Mgmt", "Go"],
            "avatar_initials": "PP",
        },
        {
            "id": "emp_4",
            "name": "Marcus Lee",
            "role": "Senior QA Engineer",
            "department": "Software Testing",
            "email": "marcus.lee@orgbrain.ai",
            "tenure": "5 yrs 3 mo",
            "skills": [
                "Test Automation",
                "Playwright",
                "Performance",
                "API Testing",
            ],
            "avatar_initials": "ML",
        },
        {
            "id": "emp_5",
            "name": "Linh Tran",
            "role": "Test Architect",
            "department": "Software Testing",
            "email": "linh.tran@orgbrain.ai",
            "tenure": "7 yrs",
            "skills": ["Test Strategy", "Selenium Grid", "Chaos Engineering"],
            "avatar_initials": "LT",
        },
        {
            "id": "emp_6",
            "name": "Aisha Khan",
            "role": "Marketing Lead",
            "department": "IT Marketing",
            "email": "aisha.khan@orgbrain.ai",
            "tenure": "3 yrs 9 mo",
            "skills": ["Campaign Strategy", "SEO", "Brand", "Analytics"],
            "avatar_initials": "AK",
        },
        {
            "id": "emp_7",
            "name": "Elena Rossi",
            "role": "Content Strategist",
            "department": "IT Marketing",
            "email": "elena.rossi@orgbrain.ai",
            "tenure": "2 yrs 4 mo",
            "skills": ["Content Ops", "Copywriting", "Webinars"],
            "avatar_initials": "ER",
        },
    ]

    transcripts: dict[str, list[Message]] = {
        "emp_1": [
            {
                "role": "agent",
                "content": "Hi James — thanks for joining today's knowledge interview. Let's start broad: how would you describe your day-to-day responsibilities on the backend team?",
                "time": "10:02 AM",
            },
            {
                "role": "user",
                "content": "I own the order-processing service end-to-end. That includes API design, our PostgreSQL schema, the Kafka event pipeline that fans out to fulfillment, and the on-call rotation for anything in that domain.",
                "time": "10:03 AM",
            },
            {
                "role": "agent",
                "content": "Great. When a new engineer joins your squad, what are the three things they need to learn first to be productive?",
                "time": "10:04 AM",
            },
            {
                "role": "user",
                "content": "First, our event contract — every order mutation goes through a versioned Kafka topic, no exceptions. Second, the idempotency keys: every external write must carry one. Third, the runbook for replaying events from the dead-letter queue.",
                "time": "10:06 AM",
            },
            {
                "role": "agent",
                "content": "Can you walk me through the most painful incident you've handled in the last year and what you learned?",
                "time": "10:07 AM",
            },
            {
                "role": "user",
                "content": "Last September we had a partial outage when a downstream service silently dropped messages. We didn't catch it for 40 minutes because our consumer-lag alert was scoped to the wrong partition. We added per-partition lag alerts and a synthetic canary order every 60 seconds.",
                "time": "10:09 AM",
            },
            {
                "role": "agent",
                "content": "What knowledge do you think is at risk if you were unavailable for two weeks?",
                "time": "10:10 AM",
            },
            {
                "role": "user",
                "content": "Honestly, the migration plan from our legacy invoice service. It lives mostly in my head and a Notion doc that's six months stale. I should pair with Tom to get that documented.",
                "time": "10:11 AM",
            },
        ],
        "emp_2": [
            {
                "role": "agent",
                "content": "Hi Tom — let's talk about platform reliability. What does a healthy production environment look like to you?",
                "time": "9:30 AM",
            },
            {
                "role": "user",
                "content": "Green SLOs across the four golden signals, no manual interventions overnight, and deploys flowing through CI without a human approver for non-prod stages.",
                "time": "9:31 AM",
            },
            {
                "role": "agent",
                "content": "How is our Kubernetes infrastructure organized today, and what would you change?",
                "time": "9:32 AM",
            },
            {
                "role": "user",
                "content": "Three EKS clusters — staging, prod-us, prod-eu. Argo CD syncs from a single GitOps repo. I'd consolidate the staging/dev clusters and add a tighter network policy baseline.",
                "time": "9:34 AM",
            },
        ],
        "emp_3": [
            {
                "role": "agent",
                "content": "Priya, you've led three major releases this year. How do you decide when something is ready to ship?",
                "time": "2:15 PM",
            },
            {
                "role": "user",
                "content": "I look at four signals: test coverage above 85% on the critical path, error budget healthy, no open Sev-1 or Sev-2 bugs, and the rollback plan rehearsed end-to-end.",
                "time": "2:16 PM",
            },
        ],
        "emp_4": [
            {
                "role": "agent",
                "content": "Marcus, how do you approach test automation for a new feature?",
                "time": "11:00 AM",
            },
            {
                "role": "user",
                "content": "I start at the contract level — Playwright for the UI happy paths, Pact for service contracts, then unit tests fill the gaps. I avoid mocking what I can integration-test cheaply.",
                "time": "11:01 AM",
            },
            {
                "role": "agent",
                "content": "What's your bug triage process when a regression lands in main?",
                "time": "11:02 AM",
            },
            {
                "role": "user",
                "content": "Reproduce within 30 minutes, classify Sev-1 through Sev-4, file with logs and a failing test, and tag the owning squad. Anything Sev-1 or Sev-2 blocks the next release train.",
                "time": "11:03 AM",
            },
            {
                "role": "agent",
                "content": "What testing knowledge do you wish was better documented?",
                "time": "11:05 AM",
            },
            {
                "role": "user",
                "content": "Our performance test harness — only two of us know how to spin up the K6 fleet against a production-like dataset. That's a real bus-factor risk.",
                "time": "11:06 AM",
            },
        ],
        "emp_5": [
            {
                "role": "agent",
                "content": "Linh, how do you set test strategy across multiple squads?",
                "time": "3:00 PM",
            },
            {
                "role": "user",
                "content": "I publish a quarterly quality charter — risk areas, coverage targets, and tooling investments. Each squad commits to one or two items and we review monthly.",
                "time": "3:01 PM",
            },
        ],
        "emp_6": [
            {
                "role": "agent",
                "content": "Aisha, how do you plan a product launch campaign at OrgBrain?",
                "time": "1:00 PM",
            },
            {
                "role": "user",
                "content": "I start with a positioning brief, then build a 6-week runway: pre-launch teasers, a webinar at week 3, a press push at week 5, and a customer story drop at week 6. Everything maps to one launch hypothesis.",
                "time": "1:01 PM",
            },
            {
                "role": "agent",
                "content": "How do you measure whether a campaign worked?",
                "time": "1:02 PM",
            },
            {
                "role": "user",
                "content": "Pipeline-influenced revenue is the north star. Beneath it: MQL volume, demo-request rate, and brand search lift. Vanity metrics like impressions only matter if they correlate with pipeline.",
                "time": "1:03 PM",
            },
        ],
        "emp_7": [
            {
                "role": "agent",
                "content": "Elena, talk me through your editorial workflow.",
                "time": "4:00 PM",
            },
            {
                "role": "user",
                "content": "Every piece passes brief → outline → draft → SME review → copy edit → SEO pass → publish. Nothing skips the SME review — that's where our credibility comes from.",
                "time": "4:01 PM",
            },
        ],
    }

    @rx.var
    def filtered_employees(self) -> list[Employee]:
        return [
            e
            for e in self.employees
            if e["department"] == self.selected_department
        ]

    @rx.var
    def selected_employee(self) -> Employee:
        for e in self.employees:
            if e["id"] == self.selected_employee_id:
                return e
        return self.employees[0]

    @rx.var
    def current_transcript(self) -> list[Message]:
        return self.transcripts.get(self.selected_employee_id, [])

    @rx.var
    def progress(self) -> int:
        n = len(self.transcripts.get(self.selected_employee_id, []))
        target = 12
        pct = int(min(100, (n / target) * 100))
        return pct

    @rx.var
    def question_count(self) -> int:
        return sum(
            1
            for m in self.transcripts.get(self.selected_employee_id, [])
            if m["role"] == "agent"
        )

    @rx.event
    def select_department(self, dept: str):
        self.selected_department = dept
        for e in self.employees:
            if e["department"] == dept:
                self.selected_employee_id = e["id"]
                return

    @rx.event
    def select_employee(self, emp_id: str):
        self.selected_employee_id = emp_id

    @rx.event
    def set_user_input(self, value: str):
        self.user_input = value

    @rx.event
    def send_message(self, form_data: dict):
        msg = form_data.get("message", "").strip()
        if not msg:
            return
        emp_id = self.selected_employee_id
        current = list(self.transcripts.get(emp_id, []))
        current.append({"role": "user", "content": msg, "time": "now"})
        current.append(
            {
                "role": "agent",
                "content": "Thanks — that's really helpful. Can you give me a concrete example of when that approach paid off, and what you'd do differently next time?",
                "time": "now",
            }
        )
        self.transcripts[emp_id] = current
        self.user_input = ""