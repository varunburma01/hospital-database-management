SELECT a.id,p.name AS patient,s.name AS clinician,d.name AS department,a.scheduled_at
FROM appointment a JOIN patient p ON p.id=a.patient_id JOIN staff s ON s.id=a.staff_id
JOIN department d ON d.id=s.department_id ORDER BY a.scheduled_at;
SELECT d.name,COUNT(s.id) AS staff_count FROM department d LEFT JOIN staff s ON s.department_id=d.id GROUP BY d.id;
