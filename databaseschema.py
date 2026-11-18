import sqlite3

#db connection + cursor

connection = sqlite3.connect('draft_taxi.db')
connection.execute("PRAGMA foreign_keys = 1")
cursor = connection.cursor()


# create user tables(login info for admins, drivers and customers )
create_users_table = """ 
        CREATE TABLE  IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                first_name TEXT NOT NULL,
                last_name TEXT NOT NULL,
                role TEXT NOT NULL,
                address TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone_number TEXT NOT NULL
                ) """

cursor.execute(create_users_table)

#create drivers table (driver details + link to users table )
create_drivers_table = """ 
            CREATE TABLE IF NOT EXISTS drivers (
            driver_id INTEGER PRIMARY KEY,
            user_id INTEGER REFERENCES users (user_id) NOT NULL UNIQUE,
            drivers_license_number TEXT NOT NULL UNIQUE,
            driver_status TEXT NOT NULL
            )""" 

cursor.execute(create_drivers_table)


#create vehicles table (vehicle details + link to drivers table )
create_vehicles_table = """
            CREATE TABLE IF NOT EXISTS vehicles (
            vehicle_id INTEGER PRIMARY KEY,
            driver_id INTEGER REFERENCES drivers (driver_id) NOT NULL,
            vehicle_make TEXT NOT NULL,
            vehicle_model TEXT NOT NULL,
            vehicle_colour TEXT NOT NULL,
            license_plate TEXT NOT NULL UNIQUE
            )"""

cursor.execute(create_vehicles_table)


#create bookings table (connects customers & drivers w time + locations)
create_bookings_table = """ 
            CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY,
            customer_id INTEGER REFERENCES users (user_id) NOT NULL,
            driver_id INTEGER REFERENCES drivers (driver_id),
            pickup_location TEXT NOT NULL, 
            dropoff_location TEXT NOT NULL,
            pickup_time DATETIME NOT NULL,
            dropoff_time DATETIME NOT NULL,
            booking_status TEXT NOT NULL
            ) """

cursor.execute(create_bookings_table)


cursor.execute( """ 
        INSERT  INTO users (username, password, first_name, last_name, role, address, email, phone_number)
        VALUES ('boss_admin', 'adminpass123', 'Rose', 'Paul', 'admin', 'Monrose Ave', 'adminrose@gmail.com', '111-222-333');
""")



connection.commit()
connection.close()

print("we did it joe ")
