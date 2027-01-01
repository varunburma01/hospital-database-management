PRAGMA foreign_keys=ON;
CREATE TABLE department(id INTEGER PRIMARY KEY,name TEXT NOT NULL UNIQUE);
CREATE TABLE staff(id INTEGER PRIMARY KEY,department_id INTEGER NOT NULL REFERENCES department(id),name TEXT NOT NULL,role TEXT NOT NULL);
CREATE TABLE patient(id INTEGER PRIMARY KEY,name TEXT NOT NULL,birth_date TEXT);
CREATE TABLE appointment(id INTEGER PRIMARY KEY,patient_id INTEGER NOT NULL REFERENCES patient(id),staff_id INTEGER NOT NULL REFERENCES staff(id),scheduled_at TEXT NOT NULL,status TEXT NOT NULL CHECK(status IN ('scheduled','completed','cancelled')));
CREATE TABLE medication(id INTEGER PRIMARY KEY,name TEXT NOT NULL UNIQUE);
CREATE TABLE prescription(id INTEGER PRIMARY KEY,appointment_id INTEGER NOT NULL REFERENCES appointment(id),medication_id INTEGER NOT NULL REFERENCES medication(id),directions TEXT NOT NULL,UNIQUE(appointment_id,medication_id));
CREATE TABLE inventory(medication_id INTEGER PRIMARY KEY REFERENCES medication(id),quantity INTEGER NOT NULL CHECK(quantity>=0));
CREATE INDEX appointment_patient_idx ON appointment(patient_id);
CREATE INDEX appointment_status_idx ON appointment(status);
CREATE INDEX staff_department_idx ON staff(department_id);

CREATE UNIQUE INDEX active_staff_slot ON appointment(staff_id,scheduled_at) WHERE status='scheduled';
CREATE UNIQUE INDEX active_patient_slot ON appointment(patient_id,scheduled_at) WHERE status='scheduled';
