import sqlite3, unittest
from pathlib import Path
ROOT=Path(__file__).parent
class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        for name in ('schema.sql','sample.sql'): self.db.executescript((ROOT/name).read_text())
    def tearDown(self): self.db.close()
    def invalid(self,sql):
        with self.assertRaises(sqlite3.IntegrityError): self.db.execute(sql)
    def test_foreign_keys(self): self.assertEqual(self.db.execute('PRAGMA foreign_keys').fetchone()[0],1)
    def test_appointment_join(self): self.assertEqual(self.db.execute('SELECT p.name FROM appointment a JOIN patient p ON p.id=a.patient_id').fetchone()[0],'Example Patient')
    def test_missing_patient(self): self.invalid("INSERT INTO appointment VALUES(2,999,1,'2027-01-11T09:00','scheduled')")
    def test_missing_staff(self): self.invalid("INSERT INTO appointment VALUES(2,1,999,'2027-01-11T09:00','scheduled')")
    def test_negative_inventory(self): self.invalid('UPDATE inventory SET quantity=-1')
    def test_staff_double_booking(self): self.invalid("INSERT INTO appointment VALUES(2,1,1,'2027-01-10T09:00','scheduled')")
    def test_bad_status(self): self.invalid("UPDATE appointment SET status='unknown'")
    def test_duplicate_department(self): self.invalid("INSERT INTO department VALUES(3,'Cardiology')")
    def test_missing_medication(self): self.invalid("INSERT INTO prescription VALUES(1,1,999,'example only')")
    def test_prescription_uniqueness(self):
        self.db.execute("INSERT INTO prescription VALUES(1,1,1,'example only')"); self.invalid("INSERT INTO prescription VALUES(2,1,1,'example only')")
    def test_index(self): self.assertIn('appointment_patient_idx', [x[1] for x in self.db.execute('PRAGMA index_list(appointment)')])
    def test_integrity(self): self.assertEqual(self.db.execute('PRAGMA integrity_check').fetchone()[0],'ok')
    def test_patient_double_booking(self):
        self.db.execute("INSERT INTO staff VALUES(99,1,'Example staff','Doctor')")
        self.invalid("INSERT INTO appointment VALUES(2,1,99,'2027-01-10T09:00','scheduled')")
    def test_cancelled_slot_reusable(self):
        self.db.execute("UPDATE appointment SET status='cancelled' WHERE id=1")
        self.db.execute("INSERT INTO appointment VALUES(2,1,1,'2027-01-10T09:00','scheduled')")
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM appointment WHERE status='scheduled'").fetchone()[0],1)
    def test_reactivation_conflict(self):
        self.db.execute("UPDATE appointment SET status='cancelled' WHERE id=1")
        self.db.execute("INSERT INTO appointment VALUES(2,1,1,'2027-01-10T09:00','scheduled')")
        self.invalid("UPDATE appointment SET status='scheduled' WHERE id=1")
if __name__=='__main__' : unittest.main(verbosity=2)
