#shuttle portal
import mysql.connector
mypass = input("MySQL password: ")
conn = mysql.connector.connect(host="localhost", user="root", password=mypass,
                               database="szabist_shuttle")
cur=conn.cursor()
while True:
    conn.commit()   #so it shows new changes from workbench also
    print()
    print("1. Search stops")
    print("2. Register for a pass")
    print("3. Change my stop")
    print("4. Cancel my pass")
    print("5. Passengers per bus")
    print("6. Show my pass")
    print("0. Exit")
    choice = input("Choose: ")

    if choice == "0":
        break

    elif choice == "1":
        area = input("Area or landmark (e.g. Johar): ").lower()
        routes = {}
        cur.execute("SELECT route_id, route_code FROM Routes")
        for route_id, code in cur.fetchall():
            routes[route_id] = code

        found = 0
        cur.execute("SELECT stop_id, stop_name, landmark, pickup_time, route_id FROM Stops")
        for stop_id, name, landmark, time, route_id in cur.fetchall():
            if area in name.lower() or area in landmark.lower():
                print(f"{stop_id}. {name} ({landmark}) - route {routes[route_id]}, pickup for 8 AM class {time}")
                found+=1
        if found == 0:
            print("No stop found.")

    elif choice == "2" or choice == "3":
        student_id = input("Student ID (7 digits): ")
        digits = 0
        for character in student_id:
            if character in "0123456789":
                digits+=1
        if len(student_id) != 7 or digits != 7:
            print("The student ID must be 7 digits.")
            continue
        cur.execute("SELECT * FROM Student_Passes WHERE student_id = %s", (student_id,))
        passes = len(cur.fetchall())
        if choice == "2" and passes == 1:
            print("This student already has a pass.")
            continue
        if choice == "3" and passes == 0:
            print("No pass found.")
            continue

        # check which route this stop is on
        stop = input("Stop number (from option 1): ")
        route_id=0
        cur.execute("SELECT stop_id, route_id FROM Stops")
        for stop_id, stop_route in cur.fetchall():
            if str(stop_id) == stop:
                route_id=stop_route
        if route_id == 0:
            print("Wrong stop number.")
            continue
        #pick the van with least students, if its full skip it
        bus_id = 0
        fewest = 0
        cur.execute("SELECT bus_id, bus_number, capacity FROM Buses WHERE route_id = %s", (route_id,))
        for bus, number, capacity in cur.fetchall():
            sql = "SELECT COUNT(student_id) FROM Student_Passes WHERE bus_id = %s AND student_id <> %s"
            cur.execute(sql, (bus, student_id))
            passengers=cur.fetchall()[0][0]
            if passengers < capacity and (bus_id == 0 or passengers < fewest):
                bus_id=bus
                bus_number = number
                fewest = passengers
        if bus_id == 0:
            print("The bus is full.")
            continue

        if choice == "2":
            name = input("Full name: ")
            if len(name.split()) == 0 or len(name) > 60:
                print("Enter a name of 1 to 60 letters.")
                continue
            sql = "INSERT INTO Student_Passes (student_id, student_name, bus_id, stop_id) "
            sql += "VALUES (%s, %s, %s, %s)"
            cur.execute(sql, (student_id, name, bus_id, stop))
            conn.commit()
            print("Registered on bus", bus_number)
        else:
            sql = "UPDATE Student_Passes SET stop_id = %s, bus_id = %s WHERE student_id = %s"
            cur.execute(sql, (stop, bus_id, student_id))
            conn.commit()
            print("Stop changed. Your bus is", bus_number)

    elif choice == "4":
        student_id = input("Student ID: ")
        cur.execute("SELECT * FROM Student_Passes WHERE student_id = %s", (student_id,))
        if len(cur.fetchall()) == 0:
            print("No pass found.")
        else:
            cur.execute("DELETE FROM Student_Passes WHERE student_id = %s", (student_id,))
            conn.commit()
            print("Pass cancelled.")

    elif choice == "5":
        counts={}
        cur.execute("SELECT bus_id, COUNT(student_id) FROM Student_Passes GROUP BY bus_id")
        for bus_id, passengers in cur.fetchall():
            counts[bus_id] = passengers
        cur.execute("SELECT bus_id, bus_number FROM Buses")
        for bus_id, bus_number in cur.fetchall():
            if bus_id in counts:
                print(f"{bus_number}: {counts[bus_id]} passengers")
            else:
                print(f"{bus_number}: 0 passengers")
    elif choice == "6":
        student_id = input("Student ID: ")
        sql = "SELECT student_name, bus_id, stop_id FROM Student_Passes WHERE student_id = %s"
        cur.execute(sql, (student_id,))
        passes = cur.fetchall()
        if len(passes) == 0:
            print("No pass found.")
            continue

        # pass table only has ids so get the names from other tables
        name, bus_id, stop_id = passes[0]
        cur.execute("SELECT bus_number, route_id FROM Buses WHERE bus_id = %s", (bus_id,))
        bus_number, route_id = cur.fetchall()[0]
        cur.execute("SELECT route_name FROM Routes WHERE route_id = %s", (route_id,))
        route=cur.fetchall()[0][0]
        cur.execute("SELECT stop_name, pickup_time FROM Stops WHERE stop_id = %s", (stop_id,))
        stop, time = cur.fetchall()[0]
        print("Name:", name)
        print("Bus:", bus_number)
        print("Route:", route)
        print("Stop:", stop)
        print("Pickup for 8 AM class:", time)
    else:
        print("Invalid choice.")

conn.close()
