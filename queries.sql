-- Report 1: appointment and department context
SELECT a.id,p.name AS patient,s.name AS staff,d.name AS department,a.scheduled_at,a.status FROM appointment a JOIN patient p ON p.id=a.patient_id JOIN staff s ON s.id=a.staff_id JOIN department d ON d.id=s.department_id ORDER BY a.scheduled_at;
-- Report 2: counts including departments without appointments
SELECT d.name,COUNT(a.id) AS appointments FROM department d LEFT JOIN staff s ON s.department_id=d.id LEFT JOIN appointment a ON a.staff_id=s.id GROUP BY d.id ORDER BY d.name;
-- Report 3: current fictional stock
SELECT m.name,i.quantity FROM inventory i JOIN medication m ON m.id=i.medication_id ORDER BY i.quantity;
