# AI-Assisted Disaster Report Triage and Verification System

A Python software engineering prototype for organizing disaster reports, suggesting an urgency level, and supporting human review before a simulated handoff.

## Project Goals

- Accept and validate disaster reports.
- Generate a basic urgency suggestion from report descriptions.
- Store reports and workflow information in a SQLite database.
- Allow a human reviewer to record a reviewed urgency.
- Require a reviewed report before approval or decline.
- Create a simulated handoff record only after approval.

## Implemented Features

- Command-line report submission.
- Required-field and urgency validation.
- Rule-based urgency suggestions using report-description keywords.
- SQLite storage for submitted reports.
- Report listing and retrieval by ID.
- Human review and urgency updates.
- Approval or decline workflow.
- Approval guard that requires the report to be in the Reviewed state.
- Simulated handoff record after approval.
- Seven automated unit tests, all passing, for report validation and urgency suggestions.


## How the System Works

1. A user enters a disaster description, location, category, and urgency.
2. The application checks that the required fields are present and that urgency is valid.
3. A keyword-based analyzer suggests an urgency level.
4. The report is saved in the SQLite database.
5. A reviewer selects a report and records a reviewed urgency.
6. An approver can approve or decline the reviewed report.
7. If the report is approved, the application creates a simulated handoff record.

## Architecture

The prototype is organized into three simple layers:

- **Presentation:** The command-line interface in `app/main.py`.
- **Application logic:** Report validation, urgency suggestion, review, and approval workflow.
- **Information storage:** SQLite database operations in `app/database.py`.

These are logical responsibilities within one local Python application, not separately deployed services.

## Technology

- Python 3.13
- SQLite
- Python `dataclasses`
- Python `unittest`
- No third-party Python packages are required.

## Project Structure

```text
disaster-report-triage-system/
├── app/
│   ├── main.py
│   └── database.py
├── tests/
│   └── test_main.py
├── data/
├── README.md
└── .gitignore
```

## Requirements

- Python 3.11 or newer
- Git (if cloning the repository)

## Setup and Run

Clone the repository:

```bash
git clone https://github.com/David653-LAB/disaster-report-triage-system.git
cd disaster-report-triage-system
```

Run the application from the project root:

```bash
python app/main.py
```

Follow the prompts to submit a report, review a report, and approve or decline it.

## Run the Tests

From the project root, run:

```bash
python -m unittest discover -s tests -v
```

The current automated test suite contains seven tests covering valid reports, missing descriptions, invalid urgency values, and the four urgency suggestion outcomes.

## Human Oversight

The urgency suggestion is advisory. A human reviewer records the reviewed urgency, and approval is a separate step. The application does not automatically dispatch emergency services.

## Limitations

- The urgency analyzer is keyword-based. It is not a trained AI model and does not use an external AI service.
- The approver name is collected but is not authenticated.
- The simulated handoff is stored locally in the database; it is not sent to an emergency agency or responder.
- Related-report grouping, duplicate detection, conflict detection, evidence attachments, clarification requests, and a complete audit log are not implemented.
- This is a local command-line prototype and is not intended for operational emergency use.

## AI Assistance

Generative AI tools were used as development assistance for code suggestions, debugging, documentation, and test planning. The implementation and generated suggestions were reviewed and tested as part of the project work.

## Project Status

Implemented command-line prototype. The current scope demonstrates report submission, validation, rule-based urgency suggestions, human review, approval control, and simulated handoff.

## Repository

https://github.com/David653-LAB/disaster-report-triage-system
