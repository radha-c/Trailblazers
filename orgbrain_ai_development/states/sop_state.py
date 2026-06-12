import reflex as rx
from typing import TypedDict


class SOP(TypedDict):
    id: str
    title: str
    department: str
    author: str
    updated: str
    version: str
    status: str
    purpose: str
    scope: str
    prerequisites: list[str]
    procedure: list[str]
    validation: list[str]
    rollback: list[str]


class SOPState(rx.State):
    search_query: str = ""
    selected_department: str = "All"
    selected_id: str = "sop_1"
    departments: list[str] = [
        "All",
        "Software Development",
        "Software Testing",
        "IT Marketing",
    ]
    sops: list[SOP] = [
        {
            "id": "sop_1",
            "title": "Release Management v3",
            "department": "Software Development",
            "author": "Priya Patel",
            "updated": "1 hour ago",
            "version": "3.2",
            "status": "Published",
            "purpose": "Define a repeatable, low-risk process for promoting code from main to production across all customer-facing services, with rehearsed rollback and clear ownership at every stage.",
            "scope": "Applies to every backend, frontend, and infra deployment to prod-us and prod-eu. Excludes internal tooling and one-off data migrations, which follow SOP-DM-02.",
            "prerequisites": [
                "Service has a green CI pipeline on the release commit.",
                "Test coverage on the critical path is at or above 85%.",
                "No open Sev-1 or Sev-2 incidents on the owning squad.",
                "Rollback plan rehearsed in staging within the last 14 days.",
                "On-call engineer paged in and acknowledged on the release channel.",
            ],
            "procedure": [
                "Cut a release branch from main and tag it with the next semver.",
                "Run the full regression suite plus the K6 performance smoke test.",
                "Promote artifact to staging via Argo CD and bake for at least 30 minutes.",
                "Get sign-off from QA owner and product owner in the release channel.",
                "Promote to prod-us with 10% canary, monitor for 15 minutes.",
                "Roll out to 100% in prod-us, then prod-eu with the same canary cadence.",
                "Post a release note to #releases with version, owner, and dashboards.",
            ],
            "validation": [
                "Error rate on the four golden signals stays within steady-state baseline.",
                "P95 latency on the critical path is within 10% of the prior week.",
                "Synthetic canary order completes successfully every 60 seconds.",
                "No Sev-1 or Sev-2 alerts triggered within the first 60 minutes post-release.",
            ],
            "rollback": [
                "Page the on-call engineer and announce rollback intent in #releases.",
                "Re-pin Argo CD to the previous tagged release for the affected service.",
                "Drain canary traffic back to 0% before completing the rollback.",
                "Verify all golden-signal dashboards return to baseline within 10 minutes.",
                "File a post-incident ticket within 24 hours, including a timeline and remediation owner.",
            ],
        },
        {
            "id": "sop_2",
            "title": "Production Incident Response",
            "department": "Software Development",
            "author": "Tom Becker",
            "updated": "2 days ago",
            "version": "2.1",
            "status": "Published",
            "purpose": "Provide an unambiguous response sequence for any Sev-1 or Sev-2 production incident, minimizing customer impact and preserving forensic data.",
            "scope": "All production services owned by Engineering. Internal tooling outages follow SOP-INT-01.",
            "prerequisites": [
                "PagerDuty rotation is active and reachable.",
                "Incident commander has access to the war-room channel and runbooks.",
                "Status-page credentials are stored in the on-call vault.",
            ],
            "procedure": [
                "Acknowledge the page within 5 minutes and declare an incident in #incidents.",
                "Assign an incident commander, scribe, and comms lead.",
                "Open the war-room channel and link the relevant dashboards.",
                "Post a status-page update within 15 minutes of confirming customer impact.",
                "Mitigate first; root cause investigation comes after impact is contained.",
                "Stand down only when error budget is recovering and on-call confirms stability.",
            ],
            "validation": [
                "Customer-impact metrics return to baseline.",
                "Status page is updated to 'Resolved' with a timeline.",
                "Post-incident review scheduled within 5 business days.",
            ],
            "rollback": [
                "If a recent deploy is suspected, follow the Release Management v3 rollback steps.",
                "Disable the offending feature flag before any code rollback.",
                "Snapshot logs and metrics before any environment is reset.",
            ],
        },
        {
            "id": "sop_3",
            "title": "Bug Triage Workflow",
            "department": "Software Testing",
            "author": "Marcus Lee",
            "updated": "Yesterday",
            "version": "1.4",
            "status": "Published",
            "purpose": "Standardize how regressions and customer-reported defects are reproduced, classified, and routed so that severity is assigned consistently and ownership is never ambiguous.",
            "scope": "All bugs filed against customer-facing products. Internal-tool defects use the lighter-weight SOP-INT-02.",
            "prerequisites": [
                "Reporter has captured logs, build version, and reproduction steps.",
                "Triage rotation is staffed during business hours in both US and EU.",
                "Severity rubric is published and current.",
            ],
            "procedure": [
                "Reproduce the issue in a clean environment within 30 minutes of intake.",
                "Classify severity using the rubric (Sev-1 through Sev-4).",
                "File a Linear ticket with logs, failing test, and impact statement.",
                "Tag the owning squad and notify the squad lead for Sev-1/Sev-2.",
                "Add Sev-1 and Sev-2 issues to the next release-train blocker list.",
            ],
            "validation": [
                "Every Sev-1/Sev-2 bug has a failing test attached before it leaves triage.",
                "Average time-from-report-to-classification stays under 4 hours.",
                "No bug remains unowned for more than 24 hours.",
            ],
            "rollback": [
                "If a bug was misclassified upward, re-triage in the next standup with QA lead approval.",
                "If a regression is tied to a recent release, escalate to Release Management v3 rollback.",
            ],
        },
        {
            "id": "sop_4",
            "title": "Test Environment Provisioning",
            "department": "Software Testing",
            "author": "Linh Tran",
            "updated": "4 days ago",
            "version": "1.0",
            "status": "Review",
            "purpose": "Provide a repeatable process for spinning up isolated, production-like test environments with anonymized data for performance and integration testing.",
            "scope": "Applies to staging clones used by QA and SRE. Does not cover developer ephemeral environments.",
            "prerequisites": [
                "Terraform module 'qa-env' is at the latest tagged version.",
                "Anonymized dataset snapshot is no more than 7 days old.",
                "Requestor has a valid environment-lease ticket.",
            ],
            "procedure": [
                "Apply the Terraform module with the requested environment name.",
                "Hydrate Postgres from the anonymized snapshot.",
                "Run the smoke-test suite to verify connectivity.",
                "Hand off credentials via the secrets vault, never plain text.",
            ],
            "validation": [
                "Smoke tests pass within 10 minutes of provisioning.",
                "All PII fields are masked or synthetic in the hydrated dataset.",
            ],
            "rollback": [
                "If provisioning fails, run 'terraform destroy' against the partial environment.",
                "Reset the lease ticket and notify the requestor with the failure log.",
            ],
        },
        {
            "id": "sop_5",
            "title": "Campaign Launch Checklist",
            "department": "IT Marketing",
            "author": "Aisha Khan",
            "updated": "2 days ago",
            "version": "2.0",
            "status": "Draft",
            "purpose": "Ensure every product launch follows a predictable six-week runway with clear owners, deliverables, and measurement criteria tied to a single launch hypothesis.",
            "scope": "Applies to all major product launches and tier-1 feature releases. Tier-2 releases use the lighter-weight checklist in SOP-MKT-04.",
            "prerequisites": [
                "Positioning brief approved by product marketing.",
                "Launch hypothesis documented and measurable.",
                "Budget approved and tracked in the campaign OKR sheet.",
            ],
            "procedure": [
                "Week 1: Publish positioning brief and align cross-functional owners.",
                "Week 2: Ship pre-launch teaser content and brief sales enablement.",
                "Week 3: Run customer webinar with at least one design partner.",
                "Week 4: Final QA on landing pages, pricing, and demo paths.",
                "Week 5: Coordinated press push with embargoed briefings.",
                "Week 6: Customer story drop and post-launch retro within 5 days.",
            ],
            "validation": [
                "Pipeline-influenced revenue tracked weekly for 60 days post-launch.",
                "MQL volume, demo-request rate, and brand search lift measured against baseline.",
                "Sales enablement completion rate above 90% before launch day.",
            ],
            "rollback": [
                "If launch hypothesis is invalidated mid-cycle, pause paid spend within 24 hours.",
                "Communicate updated positioning to sales and CS before resuming any outbound.",
            ],
        },
        {
            "id": "sop_6",
            "title": "Editorial Publishing Standard",
            "department": "IT Marketing",
            "author": "Elena Rossi",
            "updated": "1 week ago",
            "version": "1.3",
            "status": "Published",
            "purpose": "Maintain editorial credibility and SEO performance by enforcing a consistent review chain on every published asset.",
            "scope": "All long-form content, customer stories, and thought-leadership pieces published on owned channels.",
            "prerequisites": [
                "Brief approved by content lead.",
                "Subject-matter expert identified and committed to review.",
                "Target keywords and search intent documented.",
            ],
            "procedure": [
                "Draft outline and circulate to SME for structural feedback.",
                "Write full draft and submit to SME for technical accuracy.",
                "Send to copy editor for tone, grammar, and brand-voice checks.",
                "Run SEO pass: meta, headings, internal links, alt text.",
                "Schedule publish slot and queue social distribution.",
            ],
            "validation": [
                "SME sign-off captured in the asset record.",
                "SEO checklist 100% complete before publish.",
                "Post-publish performance reviewed at 30 days against organic traffic baseline.",
            ],
            "rollback": [
                "If accuracy issue is reported post-publish, unpublish within 2 hours and post a correction note.",
                "Re-route through SME and copy edit before re-publishing.",
            ],
        },
    ]

    @rx.var
    def filtered_sops(self) -> list[SOP]:
        q = self.search_query.lower().strip()
        result = []
        for s in self.sops:
            if (
                self.selected_department != "All"
                and s["department"] != self.selected_department
            ):
                continue
            if (
                q
                and q not in s["title"].lower()
                and q not in s["author"].lower()
                and q not in s["department"].lower()
            ):
                continue
            result.append(s)
        return result

    @rx.var
    def selected_sop(self) -> SOP:
        for s in self.sops:
            if s["id"] == self.selected_id:
                return s
        return self.sops[0]

    @rx.event
    def select_sop(self, sop_id: str):
        self.selected_id = sop_id

    @rx.event
    def set_search(self, value: str):
        self.search_query = value

    @rx.event
    def set_department(self, dept: str):
        self.selected_department = dept