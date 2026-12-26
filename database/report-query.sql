USE szabist_shuttle;

-- how many students in each bus
SELECT bus_id, COUNT(student_id) AS passengers
FROM Student_Passes
GROUP BY bus_id;
