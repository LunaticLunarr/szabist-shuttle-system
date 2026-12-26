CREATE DATABASE szabist_shuttle;
USE szabist_shuttle;
-- routes table
CREATE TABLE Routes (
   route_id INT PRIMARY KEY,
   route_code VARCHAR(5) NOT NULL,
    route_name VARCHAR(60) NOT NULL
);

-- vans, every van has 1 route
CREATE TABLE Buses (
bus_id INT PRIMARY KEY,
 bus_number VARCHAR(10) NOT NULL,
    capacity INT NOT NULL,
   route_id INT NOT NULL,
    FOREIGN KEY (route_id) REFERENCES Routes(route_id)
);

--  stops with pickup time of 8am class
CREATE TABLE Stops (
   stop_id INT PRIMARY KEY,
    stop_name VARCHAR(60) NOT NULL,
    landmark VARCHAR(80) NOT NULL,
 pickup_time VARCHAR(8) NOT NULL,
    route_id INT NOT NULL,
    FOREIGN KEY (route_id) REFERENCES Routes(route_id)
);
-- 1 student can only have 1 pass thats why student_id is primary key
CREATE TABLE Student_Passes (
       student_id VARCHAR(7) PRIMARY KEY,
     student_name VARCHAR(60) NOT NULL,
    bus_id INT NOT NULL,
    stop_id INT NOT NULL,
    FOREIGN KEY (bus_id) REFERENCES Buses(bus_id),
    FOREIGN KEY (stop_id) REFERENCES Stops(stop_id)
);
