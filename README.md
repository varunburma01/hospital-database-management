# Hospital Database Management System

A relational database demonstration inspired by graduate database coursework at Rivier University. The example models departments, staff, appointments, medications and inventory using fictional records only.

## Data model
```mermaid
erDiagram
 DEPARTMENT ||--o{ STAFF : contains
 STAFF ||--o{ APPOINTMENT : attends
 PATIENT ||--o{ APPOINTMENT : books
 APPOINTMENT ||--o{ PRESCRIPTION : has
 MEDICATION ||--o{ PRESCRIPTION : referenced_by
 MEDICATION ||--o| INVENTORY : stocks
```
The schema separates department, staff, patient, appointment, medication, prescription and inventory. 1NF: atomic attributes; 2NF: attributes depend on their row key; 3NF-oriented: department information stored once and connected by foreign key; medication inventory separated from prescribing. This is an illustrative design, not a comprehensive healthcare data model.

## Reproduce
`python -m unittest -v test_schema` requires Python 3 standard library only. `schema.sql` creates seven tables with FK, uniqueness and CHECK constraints and three reporting indexes and two partial unique indexes for active staff/patient slots. `sample.sql` contains fictional records. `queries.sql` includes three reporting queries. See `current_tests.txt` for 12 historical software checks, including invalid foreign keys, double booking, duplicate departments, negative inventory, invalid status, duplicate prescriptions and integrity. No throughput benchmark or clinical validation is claimed.

## Limits
The demo uses SQLite and active staff/time and patient/time constraints, not a general scheduling engine. It doesn't manage real patients, authentication, encryption, clinical decisions or compliance.

## Engineering guide
See [engineering and reproduction guide](ENGINEERING.md) for CI, container usage, and release gates.

## Coursework provenance
This repository is an AI-assisted reconstruction inspired by the coursework. The original submission was not recovered, so the current source must not be presented as the original assignment.

### January 2027 integrity update
15 local tests passed after adding active staff/patient slot uniqueness and cancellation/reactivation cases. The older test log is retained as historical evidence.

Personal reproduction and extension tasks: [contribution record](https://github.com/varunburma01/portfolio-project-roadmap/blob/main/CONTRIBUTIONS.md#hospital-database).
