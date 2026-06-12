import reflex as rx
from typing import TypedDict


class KnowledgeRecord(TypedDict):
    id: str
    title: str
    summary: str
    department: str
    author: str
    skills: list[str]
    updated: str
    source: str
    reads: int


class KnowledgeState(rx.State):
    search_query: str = ""
    selected_department: str = "All"
    departments: list[str] = [
        "All",
        "Software Development",
        "Software Testing",
        "IT Marketing",
    ]
    records: list[KnowledgeRecord] = [
        {
            "id": "k1",
            "title": "Order Service Event Contract",
            "summary": "Versioned Kafka topic schema for every order mutation, including idempotency rules and replay-safe consumer patterns.",
            "department": "Software Development",
            "author": "James Wong",
            "skills": ["Kafka", "Event-driven", "PostgreSQL"],
            "updated": "2 days ago",
            "source": "Interview",
            "reads": 184,
        },
        {
            "id": "k2",
            "title": "Production Incident Playbook — Consumer Lag",
            "summary": "Step-by-step diagnosis for partition-level Kafka lag, including synthetic canary checks and DLQ replay procedure.",
            "department": "Software Development",
            "author": "James Wong",
            "skills": ["Incident Response", "Observability", "Kafka"],
            "updated": "1 week ago",
            "source": "Interview",
            "reads": 312,
        },
        {
            "id": "k3",
            "title": "GitOps Cluster Topology",
            "summary": "How staging, prod-us, and prod-eu EKS clusters are organized, synced via Argo CD, and gated by network policies.",
            "department": "Software Development",
            "author": "Tom Becker",
            "skills": ["Kubernetes", "Argo CD", "Terraform"],
            "updated": "3 days ago",
            "source": "Interview",
            "reads": 221,
        },
        {
            "id": "k4",
            "title": "Release Readiness Signals",
            "summary": "The four-signal model used to greenlight every release: coverage, error budget, severity backlog, rehearsed rollback.",
            "department": "Software Development",
            "author": "Priya Patel",
            "skills": ["Release Mgmt", "Quality", "SRE"],
            "updated": "5 days ago",
            "source": "Interview",
            "reads": 267,
        },
        {
            "id": "k5",
            "title": "Test Pyramid for New Features",
            "summary": "Contract-first testing approach combining Playwright UI checks, Pact contracts, and targeted unit coverage.",
            "department": "Software Testing",
            "author": "Marcus Lee",
            "skills": ["Playwright", "Pact", "Test Strategy"],
            "updated": "Yesterday",
            "source": "Interview",
            "reads": 198,
        },
        {
            "id": "k6",
            "title": "Bug Severity Classification Guide",
            "summary": "Definitions and examples for Sev-1 through Sev-4, plus the 30-minute reproduction rule and release-train blocking criteria.",
            "department": "Software Testing",
            "author": "Marcus Lee",
            "skills": ["Triage", "QA Process"],
            "updated": "4 days ago",
            "source": "Interview",
            "reads": 421,
        },
        {
            "id": "k7",
            "title": "Performance Test Harness Setup",
            "summary": "How to provision the K6 load fleet against a production-like dataset, including data anonymization and result archival.",
            "department": "Software Testing",
            "author": "Marcus Lee",
            "skills": ["K6", "Performance", "Load Testing"],
            "updated": "1 week ago",
            "source": "Interview",
            "reads": 142,
        },
        {
            "id": "k7b",
            "title": "Regression Testing Playbook",
            "summary": "End-to-end regression strategy: how Marcus and the QA squad detect regressions on main, escalate them through the bug triage workflow, and block release trains for any Sev-1 or Sev-2 regression until a failing test is in place.",
            "department": "Software Testing",
            "author": "Marcus Lee",
            "skills": ["Regression", "Triage", "Playwright", "Release Trains"],
            "updated": "Yesterday",
            "source": "Interview",
            "reads": 256,
        },
        {
            "id": "k7c",
            "title": "Test Environment Provisioning Notes",
            "summary": "Companion notes to SOP-QA Test Environment Provisioning: hydrating Postgres from anonymized snapshots, validating smoke tests, and catching regression risks before staging promotion.",
            "department": "Software Testing",
            "author": "Linh Tran",
            "skills": ["Test Environments", "Terraform", "Regression"],
            "updated": "3 days ago",
            "source": "SOP",
            "reads": 118,
        },
        {
            "id": "k8",
            "title": "Quarterly Quality Charter Template",
            "summary": "How squads align on coverage targets, risk areas, and tooling investments through a published quarterly charter.",
            "department": "Software Testing",
            "author": "Linh Tran",
            "skills": ["Test Strategy", "Planning"],
            "updated": "2 weeks ago",
            "source": "Interview",
            "reads": 96,
        },
        {
            "id": "k9",
            "title": "Six-Week Launch Runway",
            "summary": "Standard launch cadence: pre-launch teasers, mid-cycle webinar, press push, and customer story drop tied to one hypothesis.",
            "department": "IT Marketing",
            "author": "Aisha Khan",
            "skills": ["Campaigns", "GTM", "Brand"],
            "updated": "3 days ago",
            "source": "Interview",
            "reads": 175,
        },
        {
            "id": "k10",
            "title": "Pipeline-Influenced Revenue Model",
            "summary": "How marketing measures campaign success through pipeline-influenced revenue, MQL volume, demo rate, and brand search lift.",
            "department": "IT Marketing",
            "author": "Aisha Khan",
            "skills": ["Analytics", "Attribution"],
            "updated": "1 week ago",
            "source": "Interview",
            "reads": 203,
        },
        {
            "id": "k11",
            "title": "Editorial Workflow Standard",
            "summary": "Brief → outline → draft → SME review → copy edit → SEO pass → publish. SME review is non-negotiable.",
            "department": "IT Marketing",
            "author": "Elena Rossi",
            "skills": ["Content Ops", "Editorial"],
            "updated": "6 days ago",
            "source": "Interview",
            "reads": 88,
        },
        {
            "id": "k12",
            "title": "Webinar Production Checklist",
            "summary": "End-to-end checklist for a 45-minute customer webinar: speakers, rehearsal, Q&A handling, follow-up automation.",
            "department": "IT Marketing",
            "author": "Elena Rossi",
            "skills": ["Webinars", "Events"],
            "updated": "2 weeks ago",
            "source": "Interview",
            "reads": 64,
        },
    ]

    @rx.var
    def filtered_records(self) -> list[KnowledgeRecord]:
        q = self.search_query.lower().strip()
        result = []
        for r in self.records:
            if (
                self.selected_department != "All"
                and r["department"] != self.selected_department
            ):
                continue
            if q:
                hay = (
                    r["title"].lower()
                    + " "
                    + r["summary"].lower()
                    + " "
                    + r["author"].lower()
                    + " "
                    + " ".join(s.lower() for s in r["skills"])
                )
                if q not in hay:
                    continue
            result.append(r)
        return result

    @rx.event
    def set_search(self, value: str):
        self.search_query = value

    @rx.event
    def set_department(self, dept: str):
        self.selected_department = dept

    @rx.event
    def clear_filters(self):
        self.search_query = ""
        self.selected_department = "All"