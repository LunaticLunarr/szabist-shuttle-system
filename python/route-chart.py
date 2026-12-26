#bar chart of students on each route
import mysql.connector
import matplotlib.pyplot as plt

mypass = input("MySQL password: ")
conn = mysql.connector.connect(host="localhost", user="root", password=mypass,
                               database="szabist_shuttle")
cur=conn.cursor()

# count students in every bus
counts = {}
cur.execute("SELECT bus_id, COUNT(student_id) FROM Student_Passes GROUP BY bus_id")
for bus_id, passengers in cur.fetchall():
    counts[bus_id] = passengers

cur.execute("SELECT bus_id, route_id FROM Buses")
buses = cur.fetchall()

#R1 has 2 vans so add them
routes=[]
students = []
cur.execute("SELECT route_id, route_code, route_name FROM Routes")
for route_id, code, name in cur.fetchall():
    total = 0
    for bus_id, bus_route in buses:
        if bus_route == route_id and bus_id in counts:
            total += counts[bus_id]
    print(f"{code} {name}: {total} students")
    routes.append(code)
    students.append(total)
conn.close()

plt.figure(figsize=(8, 4))
plt.bar(routes, students, color="orange")
plt.title("Registered Students per Bus Route")
plt.xlabel("Route")
plt.ylabel("Number of students")
plt.tight_layout()
plt.show()