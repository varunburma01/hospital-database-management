# Hospital Database Management System

**Status:** New, AI-assisted reconstruction for review; not the original coursework or prior benchmark source. No historical metric is implied.

Reconstructed academic 3NF-oriented relational design using fictional data.
Department has many staff and patients have many appointments. An appointment references
one patient and one staff member; prescriptions connect an appointment and medication.
Inventory is stored separately. No real patient data or production clinical functionality.

Run `python -m unittest test_schema.py` (Python standard library only).
Load schema.sql and sample.sql into SQLite. See queries.sql for example reporting.
This is a fresh reconstruction, not the original course submission.
