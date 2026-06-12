import reflex as rx
from typing import TypedDict


class TwinSource(TypedDict):
    title: str
    type: str
    author: str


class TwinMessage(TypedDict):
    role: str
    content: str
    time: str
    confidence: int
    sources: list[TwinSource]


class TwinState(rx.State):
    selected_twin: str = "Software Development"
    twins: list[str] = [
        "Software Development",
        "Software Testing",
        "IT Marketing",
    ]
    suggested_prompts: dict[str, list[str]] = {
        "Software Development": [
            "How do we handle release rollbacks?",
            "Walk me through our event contract for the order service.",
            "What's our incident response process for Sev-1?",
            "How is our Kubernetes infrastructure organized?",
        ],
        "Software Testing": [
            "How do we triage a Sev-1 regression?",
            "What's the test pyramid we use for new features?",
            "How do we provision a test environment?",
            "How do we run performance tests?",
        ],
        "IT Marketing": [
            "Walk me through a six-week launch runway.",
            "How do we measure campaign success?",
            "What's our editorial publishing workflow?",
            "How do we plan a customer webinar?",
        ],
    }

    conversations: dict[str, list[TwinMessage]] = {
        "Software Development": [
            {
                "role": "agent",
                "content": "Hi — I'm the Software Development twin. I've been trained on interviews with James, Tom, and Priya, plus all published engineering SOPs. Ask me anything about how we build, ship, and operate.",
                "time": "now",
                "confidence": 100,
                "sources": [],
            }
        ],
        "Software Testing": [
            {
                "role": "agent",
                "content": "Hi — I'm the Software Testing twin. I've been trained on interviews with Marcus and Linh, plus our QA SOPs. Ask me about test strategy, bug triage, environments, or performance testing.",
                "time": "now",
                "confidence": 100,
                "sources": [],
            }
        ],
        "IT Marketing": [
            {
                "role": "agent",
                "content": "Hi — I'm the IT Marketing twin. I've been trained on interviews with Aisha and Elena, plus our campaign and editorial SOPs. Ask me about launches, attribution, or content workflows.",
                "time": "now",
                "confidence": 100,
                "sources": [],
            }
        ],
    }

    canned_responses: dict[str, list[TwinMessage]] = {
        "Software Development": [
            {
                "role": "agent",
                "content": "Our rollback playbook is part of Release Management v3. The short version: page on-call and announce intent in #releases, re-pin Argo CD to the previous tagged release for the affected service, drain canary traffic to 0%, then verify all golden-signal dashboards return to baseline within 10 minutes. A post-incident ticket is filed within 24 hours.",
                "time": "now",
                "confidence": 94,
                "sources": [
                    {
                        "title": "Release Management v3",
                        "type": "SOP",
                        "author": "Priya Patel",
                    },
                    {
                        "title": "Production Incident Response",
                        "type": "SOP",
                        "author": "Tom Becker",
                    },
                ],
            },
            {
                "role": "agent",
                "content": "The order service publishes every mutation through a versioned Kafka topic — no exceptions. Each external write must carry an idempotency key, and consumers are expected to be replay-safe. We have a runbook for replaying from the dead-letter queue and per-partition lag alerts after the September 2024 incident.",
                "time": "now",
                "confidence": 91,
                "sources": [
                    {
                        "title": "Order Service Event Contract",
                        "type": "Knowledge",
                        "author": "James Wong",
                    },
                    {
                        "title": "Production Incident Playbook — Consumer Lag",
                        "type": "Knowledge",
                        "author": "James Wong",
                    },
                ],
            },
            {
                "role": "agent",
                "content": "For a Sev-1, acknowledge the page within 5 minutes and declare in #incidents. Assign an incident commander, scribe, and comms lead. Open the war-room channel, link dashboards, and post a status-page update within 15 minutes of confirmed customer impact. Mitigate first; root cause comes after.",
                "time": "now",
                "confidence": 96,
                "sources": [
                    {
                        "title": "Production Incident Response",
                        "type": "SOP",
                        "author": "Tom Becker",
                    }
                ],
            },
            {
                "role": "agent",
                "content": "We run three EKS clusters: staging, prod-us, and prod-eu. Argo CD syncs them all from a single GitOps repo, gated by network policies. Tom has flagged consolidating staging/dev and tightening the network-policy baseline as next steps.",
                "time": "now",
                "confidence": 88,
                "sources": [
                    {
                        "title": "GitOps Cluster Topology",
                        "type": "Knowledge",
                        "author": "Tom Becker",
                    }
                ],
            },
        ],
        "Software Testing": [
            {
                "role": "agent",
                "content": "Sev-1 regressions block the next release train until a failing test is in place. We aim to reproduce within 30 minutes, classify against the Sev-1 to Sev-4 rubric, file in Linear with logs and impact, then tag the owning squad and notify the squad lead.",
                "time": "now",
                "confidence": 95,
                "sources": [
                    {
                        "title": "Bug Triage Workflow",
                        "type": "SOP",
                        "author": "Marcus Lee",
                    },
                    {
                        "title": "Regression Testing Playbook",
                        "type": "Knowledge",
                        "author": "Marcus Lee",
                    },
                ],
            },
            {
                "role": "agent",
                "content": "We start contract-first: Playwright covers UI happy paths, Pact handles service contracts, and unit tests fill the gaps. We avoid mocking anything we can integration-test cheaply.",
                "time": "now",
                "confidence": 92,
                "sources": [
                    {
                        "title": "Test Pyramid for New Features",
                        "type": "Knowledge",
                        "author": "Marcus Lee",
                    }
                ],
            },
            {
                "role": "agent",
                "content": "Test environments are provisioned via the 'qa-env' Terraform module against an anonymized Postgres snapshot no older than 7 days. Smoke tests must pass within 10 minutes; credentials are handed off through the secrets vault, never plain text.",
                "time": "now",
                "confidence": 90,
                "sources": [
                    {
                        "title": "Test Environment Provisioning",
                        "type": "SOP",
                        "author": "Linh Tran",
                    }
                ],
            },
            {
                "role": "agent",
                "content": "Performance runs use our K6 fleet against a production-like, anonymized dataset. Marcus has flagged this as a bus-factor risk — only two engineers know how to spin up the fleet, so it's on the documentation backlog.",
                "time": "now",
                "confidence": 84,
                "sources": [
                    {
                        "title": "Performance Test Harness Setup",
                        "type": "Knowledge",
                        "author": "Marcus Lee",
                    }
                ],
            },
        ],
        "IT Marketing": [
            {
                "role": "agent",
                "content": "Our standard launch runs six weeks: positioning brief in week 1, pre-launch teasers in week 2, customer webinar in week 3, landing/pricing/demo QA in week 4, coordinated press push in week 5, and a customer story drop plus retro in week 6. Everything maps to one launch hypothesis.",
                "time": "now",
                "confidence": 93,
                "sources": [
                    {
                        "title": "Six-Week Launch Runway",
                        "type": "Knowledge",
                        "author": "Aisha Khan",
                    },
                    {
                        "title": "Campaign Launch Checklist",
                        "type": "SOP",
                        "author": "Aisha Khan",
                    },
                ],
            },
            {
                "role": "agent",
                "content": "Pipeline-influenced revenue is the north star, tracked weekly for 60 days post-launch. Underneath: MQL volume, demo-request rate, and brand search lift. Vanity metrics like impressions only matter if they correlate with pipeline.",
                "time": "now",
                "confidence": 91,
                "sources": [
                    {
                        "title": "Pipeline-Influenced Revenue Model",
                        "type": "Knowledge",
                        "author": "Aisha Khan",
                    }
                ],
            },
            {
                "role": "agent",
                "content": "Every published asset goes brief → outline → draft → SME review → copy edit → SEO pass → publish. SME review is non-negotiable — that's where our credibility comes from. Post-publish performance is reviewed at 30 days against an organic-traffic baseline.",
                "time": "now",
                "confidence": 95,
                "sources": [
                    {
                        "title": "Editorial Publishing Standard",
                        "type": "SOP",
                        "author": "Elena Rossi",
                    },
                    {
                        "title": "Editorial Workflow Standard",
                        "type": "Knowledge",
                        "author": "Elena Rossi",
                    },
                ],
            },
            {
                "role": "agent",
                "content": "A 45-minute customer webinar runs through a fixed checklist: confirm speakers and rehearsal, prep Q&A handling, and wire up follow-up automation before going live. Elena owns the editorial polish on slides and registration copy.",
                "time": "now",
                "confidence": 87,
                "sources": [
                    {
                        "title": "Webinar Production Checklist",
                        "type": "Knowledge",
                        "author": "Elena Rossi",
                    }
                ],
            },
        ],
    }

    response_index: dict[str, int] = {
        "Software Development": 0,
        "Software Testing": 0,
        "IT Marketing": 0,
    }

    is_thinking: bool = False

    @rx.var
    def current_messages(self) -> list[TwinMessage]:
        return self.conversations.get(self.selected_twin, [])

    @rx.var
    def current_prompts(self) -> list[str]:
        return self.suggested_prompts.get(self.selected_twin, [])

    @rx.event
    def select_twin(self, twin: str):
        self.selected_twin = twin

    @rx.event
    def use_prompt(self, prompt: str):
        return TwinState.send_message({"message": prompt})

    @rx.event
    def send_message(self, form_data: dict):
        msg = form_data.get("message", "").strip()
        if not msg:
            return
        twin = self.selected_twin
        msgs = list(self.conversations.get(twin, []))
        msgs.append(
            {
                "role": "user",
                "content": msg,
                "time": "now",
                "confidence": 0,
                "sources": [],
            }
        )
        responses = self.canned_responses.get(twin, [])
        if responses:
            idx = self.response_index.get(twin, 0) % len(responses)
            response = responses[idx]
            msgs.append(response)
            self.response_index[twin] = idx + 1
        self.conversations[twin] = msgs

    @rx.event
    def reset_conversation(self):
        twin = self.selected_twin
        intro = self.conversations.get(twin, [])[:1]
        self.conversations[twin] = intro
        self.response_index[twin] = 0