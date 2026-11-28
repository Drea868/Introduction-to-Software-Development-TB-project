import sqlite3

#db connection + cursor

connection = sqlite3.connect('drafttables.db')
connection.execute("PRAGMA foreign_keys = ON")
cursor = connection.cursor()


# create user tables(login info for admins, drivers and customers )
create_users_table = """ 
        CREATE TABLE users (
                user_id INTEGER PRIMARY KEY,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                address TEXT NOT NULL,
                phone_number TEXT NOT NULL
                ) """

cursor.execute(create_users_table)

#create drivers table (driver details + link to users table )
create_drivers_table = """ 
            CREATE TABLE drivers (
            driver_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL UNIQUE, 
            drivers_license_number TEXT NOT NULL UNIQUE,
            rating REAL, 
            driver_status TEXT NOT NULL,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
            )""" 

cursor.execute(create_drivers_table)


#create vehicles table (vehicle details + link to drivers table )
create_vehicles_table = """
            CREATE TABLE vehicles (
            vehicle_id INTEGER PRIMARY KEY,
            driver_id INTEGER NOT NULL,
            vehicle_make TEXT NOT NULL,
            vehicle_model TEXT NOT NULL,
            vehicle_colour TEXT NOT NULL,
            license_plate TEXT NOT NULL UNIQUE,
            FOREIGN KEY (driver_id) REFERENCES drivers (driver_id)
            )"""

cursor.execute(create_vehicles_table)


#create bookings table (connects customers & drivers w time + locations)
create_bookings_table = """ 
            CREATE TABLE bookings (
            booking_id INTEGER PRIMARY KEY,
            customer_id INTEGER NOT NULL,
            driver_id INTEGER,
            pickup_location TEXT NOT NULL, 
            dropoff_location TEXT NOT NULL,
            pickup_time DATETIME NOT NULL,
            dropoff_time DATETIME,
            fare REAL,
            booking_status TEXT NOT NULL,
            FOREIGN KEY (customer_id) REFERENCES users (user_id),
            FOREIGN KEY (driver_id) REFERENCES drivers (driver_id)
            ) """

cursor.execute(create_bookings_table)

#inserting first admin 
cursor.execute( """ 
        INSERT INTO users (full_name, email, username, password, role, address, phone_number)
        VALUES ('Rose Paul', 'adminrose@gmail.com', 'boss_admin', 'adminpass123', 'Admin', 'Monrose Ave', '111-222-333');
""")



connection.commit()
connection.close()

print("we did it joe ")
