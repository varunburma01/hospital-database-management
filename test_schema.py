import unittest,sqlite3
from pathlib import Path
HERE=Path(__file__).parent
class SchemaTests(unittest.TestCase):
    def setUp(self):
        self.db=sqlite3.connect(":memory:")
        for script in ["schema.sql","sample.sql"]: self.db.executescript((HERE/script).read_text())
    def tearDown(self):self.db.close()
    def test_appointment_join(self):
        self.assertEqual(self.db.execute("SELECT p.name FROM appointment a JOIN patient p ON p.id=a.patient_id").fetchone()[0],"Example Patient")
    def test_foreign_key(self):
        with self.assertRaises(sqlite3.IntegrityError):self.db.execute("INSERT INTO appointment VALUES(2,999,1,'2027-01-11T09:00','scheduled')")
    def test_constraint(self):
        with self.assertRaises(sqlite3.IntegrityError):self.db.execute("UPDATE inventory SET quantity=-1")
if __name__=="__main__":unittest.main()
