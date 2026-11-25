import sqlite3

from draftmodel import User, Customer, Driver, Admin,  Vehicle, Booking

#creates a connection to db + enables fk constraints + allows rows to be accessed by column name
def connect_db ():
    connection = sqlite3.connect ('drafttables.db')
    connection.execute("PRAGMA foreign_keys = ON ")
    connection.row_factory = sqlite3.Row
    return connection 


#allows chnages to be made to the database and saves the changes. returns the id of the new row created 
def run(sql, values = ()):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(sql, values)
    connection.commit()
    new_id = cursor.lastrowid
    connection.close()
    return new_id


#reads data from the database and returns it as a list of rows 
def fetch(sql, values = ()):
    connection = connect_db()
    cursor = connection.cursor()
    cursor.execute(sql, values)
    rows = cursor.fetchall()
    connection.close()
    return rows

#creates tables if they dont alr exist (prevents crashes)
def setup():
    run("""CREATE TABLE IF NOT EXISTS users (          
                user_id INTEGER PRIMARY KEY,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL,
                role TEXT NOT NULL,
                address TEXT NOT NULL,
                phone_number TEXT NOT NULL
                )""")

    run("""CREATE TABLE IF NOT EXISTS drivers (
                driver_id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL UNIQUE, 
                drivers_license_number TEXT NOT NULL UNIQUE,
                rating REAL, 
                driver_status TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users (user_id)
                )""")
    run("""CREATE TABLE IF NOT EXISTS vehicles (
                vehicle_id INTEGER PRIMARY KEY,
                driver_id INTEGER NOT NULL,
                vehicle_make TEXT NOT NULL,
                vehicle_model TEXT NOT NULL,
                vehicle_colour TEXT NOT NULL,
                license_plate TEXT NOT NULL UNIQUE,
                FOREIGN KEY (driver_id) REFERENCES drivers (driver_id)
                )""")
    run("""CREATE TABLE IF NOT EXISTS bookings (
                booking_id INTEGER PRIMARY KEY,
                customer_id INTEGER NOT NULL,
                driver_id INTEGER,
                pickup_location TEXT NOT NULL,
                dropoff_location TEXT NOT NULL,
                pickup_time TEXT NOT NULL,
                dropoff_time TEXT,
                fare REAL,
                booking_status TEXT NOT NULL,
                FOREIGN KEY (customer_id) REFERENCES users (user_id),
                FOREIGN KEY (driver_id) REFERENCES drivers (driver_id)
                )""")

    
#registers a new user (by inserting their info into users table)
def register_user(user):
    sql = """
        INSERT INTO users 
        (full_name, email, username, password, role, address, phone_number) 
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """
    values = (
        user.full_name, 
        user.email, 
        user.username, 
        user.password, 
        user.role, 
        user.address, 
        user.phone_number)
    
    return run(sql, values)  

    
#cehcks usernames + passwords against db + returns the user object  if login is successful
def login_user(username, password):
    sql = "SELECT * FROM users WHERE username = ?"
    rows = fetch(sql, (username,))

    if len(rows) == 0:
        return None 
    
    user_row = rows[0]
    if user_row['password'] != password:
        return None

    if user_row['role'] == 'Customer':
        return Customer(
            user_row['user_id'],
            user_row['full_name'],
            user_row['email'],
            user_row['username'],
            user_row['password'],
            user_row['address'],
            user_row['phone_number']
        )
    elif user_row['role'] == 'Admin':
        return Admin(
            user_row['user_id'],
            user_row['full_name'],
            user_row['email'],
            user_row['username'],
            user_row['password'],
            user_row['address'],
            user_row['phone_number']
        )
    elif user_row['role'] == 'Driver':
        driver_rows = fetch("SELECT * FROM drivers WHERE user_id = ?", (user_row['user_id'],))
        if not driver_rows:
            return None
        driver_row = driver_rows[0]
        return Driver(
                user_row['user_id'],
                driver_row['driver_id'],
                user_row['full_name'],
                user_row['email'],
                user_row['username'],
                user_row['password'],
                user_row['address'],
                user_row['phone_number'],
                driver_row['drivers_license_number'],
                driver_row['rating'],
                driver_row['driver_status']
            )
    else:
        return None      #admins create drivers so None is temporary
    

#if __name__ == "__main__":
    #setup()

# new_user = Customer(None, "Rick Morty", "picklerick@gmail.com", "rick_morty", "pickles", "Lavender Ave", "676767")
    #print("saved user:", register_user(new_user))

# print("login user:", login_user("rick_morty", "pickles"))
# print("login user:", login_user("rick_morty", "wrongpassword"))
# print("login user:", login_user("nonexistent_user", "password"))



    #user = login_user("rick_morty", "pickles")
    #print("Logged in user:", user.full_name, "- role:", user.role)


    #new_user = Admin(None, "Adam Sandler", "adamsandler@gmail.com", "adam_sandler", "gangnamstyle", "Lincoln Street", "18000")
    #print("saved user:", register_user(new_user))

    #print("login user:", login_user("adam_sandler", "gangnamstyle"))
    #print("login user:", login_user("adam_sandler", "wrongpassword"))
    #print("login user:", login_user("nonexistent_user", "password"))

# user = login_user("adam_sandler", "gangnamstyle")
    #print("Logged in user:", user.full_name, "- role:", user.role)


#registers driver (by creating a user account first) + stores driver details in drivers table
def register_driver(driver):
    connection = connect_db()  #connection for both table inserts (because driver is a user and driver)
    try:
        with connection:       #joins the inserts together(if one fails the other wont run) + commits changes to the database 
            cursor = connection.execute(
                """
                INSERT INTO users (full_name, email, username, password, role, address, phone_number)
                VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    driver.full_name,
                    driver.email,
                    driver.username,
                    driver.password,
                    driver.role,
                    driver.address,
                    driver.phone_number
                )
            )
            new_user_id = cursor.lastrowid   #created from driver values in user table. 

            cursor = connection.execute(
                """
                INSERT INTO drivers (user_id, drivers_license_number, rating, driver_status)
                VALUES (?, ?, ?, ?)
                """,
                (
                    new_user_id,
                    driver.drivers_license_number,
                    driver.rating,
                    driver.driver_status
                )
            )
            return cursor.lastrowid 
    except sqlite3.IntegrityError:
        return None  
    finally:
        connection.close()

#new_driver = Driver(None, None, "John Pork", "johnpork@gmail.com", "john_pork", "porky", "Calling Road", "555-1234", "D1890", 5.0, "Available")
#print("saved driver:", register_driver(new_driver))

#print("login driver:", login_user("john_pork", "porky"))
#print("login driver:", login_user("john_pork", "wrongpassword"))
#print("login driver:", login_user("nonexistent_driver", "password"))

#user = login_user("john_pork", "porky")
#print("Logged in user:", user.full_name, "- role:", user.role)


#adds a vehicle to the db and links it with a driver
def add_vehicle(vehicle):
    sql = """
        INSERT INTO vehicles 
        (vehicle_id, driver_id, vehicle_make, vehicle_model, vehicle_colour, license_plate) 
        VALUES (?, ?, ?, ?, ?, ?)
        """
    values = (
        vehicle.vehicle_id,
        vehicle.driver_id,
        vehicle.vehicle_make,
        vehicle.vehicle_model,
        vehicle.vehicle_colour,
        vehicle.license_plate
    )
    return run(sql, values)
    
#if __name__ == "__main__":
    #setup()

    #new_vehicle = Vehicle(None, 2, "Suzuki", "Swift", "blue", "PE456")
    #print("saved vehicle:", add_vehicle(new_vehicle))

# print("vehicle added:" , new_vehicle.license_plate, "-", new_vehicle.vehicle_colour)


#gets all vehicles stored in db and changes them into vehicle objects
def get_vehicles():
    sql = "SELECT * FROM vehicles"
    rows = fetch(sql)

    vehicles = []

    for vehicle_row in rows:
        vehicle = Vehicle(
            vehicle_row['vehicle_id'],
            vehicle_row['driver_id'],
            vehicle_row['vehicle_make'],
            vehicle_row['vehicle_model'],
            vehicle_row['vehicle_colour'],
            vehicle_row['license_plate']
        )

        vehicles.append(vehicle)

    return vehicles 

#if __name__ == "__main__":
    #setup()

    #for vehicle in get_vehicles():
        #print("plate:", vehicle.license_plate, "| driver:", vehicle.driver_id, "| make:", vehicle.vehicle_make, "| colour:", vehicle.vehicle_colour, "| model:", vehicle.vehicle_model, " | ID:", vehicle.vehicle_id)


#saves a new booking in the db
def add_booking(booking):
    sql = """
            INSERT INTO bookings
            (booking_id, customer_id, driver_id, pickup_location, dropoff_location, pickup_time, dropoff_time, fare, booking_status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """
    values = (
        booking.booking_id,
        booking.customer_id,
        booking.driver_id,
        booking.pickup_location,
        booking.dropoff_location, 
        booking.pickup_time,
        booking.dropoff_time,
        booking.fare,
        booking.booking_status

    )
    return run(sql, values)

#if __name__ == "__main__":
    #setup()
    #booking = Booking(None, 4, None, "supermarket", "library", "2026-11-01 09:00", None, None, "In Progress"  )
    #print("saved booking:", add_booking(booking))


#changes an assigned booking to 'in progress' when driver starts the trip
def start_booking(booking_id, driver_id):
    sql = """
        UPDATE bookings
        SET booking_status = 'In Progress'
        WHERE booking_id = ?
        AND driver_id = ?
        AND booking_status = 'Assigned'
        """
    connection = connect_db()

    with connection:
        cursor = connection.execute(sql, (booking_id, driver_id))
        changed = cursor.rowcount

    connection.close()

    if changed == 1:
        return True, "Trip started."
    return False, "Booking not found or not assigned."
#start booking test
#if __name__ == "__main__":
    ##robbie = login_user("robarazzi", "rexsucks")
    #cat = login_user("catty", "meow123")
    #beck = login_user("beckaroo", "ilovejade")

    #assigned = add_booking(
        #Booking(
            #None,
            #robbie.user_id,
            #cat.driver_id,
            #"Easter",
            #"Halloween",
            #"2030-03-01 09:00",
            #None,
            #None,
            #"Assigned"
        #)
    #)
    #requested = add_booking(
        #Booking(
            #None,
            #robbie.user_id,
            #cat.driver_id,
            #"Mother's Day",
            #"Father's Day",
            #"2030-03-01 11:00",
            #None,
            #None,
            #"Requested"
        #)
    #)
    #cancelled = add_booking(
    #     Booking(
    #         None,
    #         robbie.user_id,
    #         cat.driver_id,
    #         "Fall",
    #         "Winter",
    #         "2030-03-01 13:00",
    #         None,
    #         None,
    #         "Cancelled"
    #     )
    #  )
    # wrong_driver_test = add_booking(
    # Booking(
    #     None,
    #     robbie.user_id,
    #     cat.driver_id,
    #     "Beach",
    #     "Mall",
    #     "2030-03-01 15:00",
    #     None,
    #     None,
    #     "Assigned"
    # )
# )
# print("1 start assigned booking:", start_booking(assigned, cat.driver_id))  #prints True, 'Trip started' 
# print("2 start booking again:", start_booking(assigned, cat.driver_id))   #prints false, "booking not found pr not assigned to you"
# print("3 start requested booking:", start_booking(requested, cat.driver_id))  #prints false 
# print("4 start cancelled booking:", start_booking(cancelled, cat.driver_id))  #prints false
# print("5 start nonexistent booking:", start_booking(999, cat.driver_id))  #prints false 
# print("6 wrong driver starts booking:", start_booking(wrong_driver_test, beck.driver_id))  #prints false 


#gets all bookings belonging to a customer + converts each db record into a booking object 
def get_customer_bookings(customer_id):
    sql = "SELECT * FROM bookings WHERE customer_id = ?"
    rows = fetch(sql, (customer_id,))

    bookings = []

    for bookings_row in rows:
        booking = Booking(
            bookings_row['booking_id'],
            bookings_row['customer_id'],
            bookings_row['driver_id'],
            bookings_row['pickup_location'],
            bookings_row['dropoff_location'],
            bookings_row['pickup_time'],
            bookings_row['dropoff_time'],
            bookings_row['fare'],
            bookings_row['booking_status']

        )
        bookings.append(booking)
    return bookings

#if __name__ == "__main__":   
    #setup()
    #for booking in get_customer_bookings(4):
        #print("booking:", booking.booking_id, "| pickup:", booking.pickup_location, "| dropoff:", booking.dropoff_location, "| time:", booking.pickup_time, "| status:", booking.booking_status )



#gets all bookings assigned to a driver + converts each db record into a booking object
def get_driver_bookings(driver_id):
    sql = "SELECT * FROM bookings WHERE driver_id = ?"
    rows = fetch(sql, (driver_id,))

    bookings = []

    for bookings_row in rows:
        booking = Booking(
            bookings_row['booking_id'],
            bookings_row['customer_id'],
            bookings_row['driver_id'],
            bookings_row['pickup_location'],
            bookings_row['dropoff_location'],
            bookings_row['pickup_time'],
            bookings_row['dropoff_time'],
            bookings_row['fare'],
            bookings_row['booking_status']

        )
        bookings.append(booking)
    return bookings

#if __name__ == "__main__":   
    #setup()
    #for booking in get_driver_bookings(1):
        #print("booking:", booking.booking_id, "| pickup:", booking.pickup_location, "| dropoff:", booking.dropoff_location, "| time:", booking.pickup_time, "| status:", booking.booking_status )



#gets every booking in the system (for admins to view all bookings)
def get_all_bookings():
    sql = "SELECT * FROM bookings"

    rows = fetch(sql)

    bookings = []
    for bookings_row in rows:
        booking = Booking(
            bookings_row['booking_id'],
            bookings_row['customer_id'],
            bookings_row['driver_id'],
            bookings_row['pickup_location'],
            bookings_row['dropoff_location'],
            bookings_row['pickup_time'],
            bookings_row['dropoff_time'],
            bookings_row['fare'],
            bookings_row['booking_status']
        )
        bookings.append(booking)

    return bookings 



#records the dropofff time + changes booking status to 'completed'(a booking must be in progress and assigned)
def complete_booking(driver, booking_id, dropoff_time):
    connection = connect_db()

    with connection:
        cursor = connection.execute(
            """
            UPDATE bookings
            SET dropoff_time = ?, booking_status = 'Completed'
            WHERE booking_id = ? AND booking_status = 'In Progress' AND driver_id = ?
            """,
            (dropoff_time, booking_id, driver.driver_id)
        )
        changed = cursor.rowcount

    connection.close()

    if changed == 1:
        return True, "Booking completed successfully."
    
    return False, "Booking not found, not in progress or not assigned to you."

#completed booking test
#if __name__ == "__main__":
    #setup()

    #robbie = login_user("robarazzi", "rexsucks")
    #cat = login_user("catty", "meow123")
    #beck = login_user("beckaroo", "ilovejade")
    
    #in_progress = add_booking(Booking(None, robbie.user_id, cat.driver_id, "Easter", "Halloween","2030-03-01 09:00", None, None, "In Progress" ))
    #requested = add_booking(Booking(None, robbie.user_id, cat.driver_id, "Mother's Day", "Father's Day","2030-03-01 11:00", None, None, "Requested" ))
    #cancelled = add_booking(Booking(None, robbie.user_id, cat.driver_id, "Fall", "Winter","2030-03-01 13:00", None, None, "Cancelled" ))

    #print("1 complete the in progess booking:", complete_booking(cat, in_progress, "2030-03-01 10:00" ))  #prints True with completed 
    #print("2 test completion:", complete_booking(cat, in_progress, "2030-03-01 10:30"))    #prints false because no longer in progress + no change in dropoff time
    #print("3 complete a requested booking:", complete_booking(cat, requested, "2030-03-01 12:00"))   #prints false 
    #print("4 complete a cancelled booking:", complete_booking(cat, cancelled, "2030-03-01 14:00") )  #prints false 
    #print("5 complete a booking that wasnt made:", complete_booking(beck, 999, "2030-03-01 15:00")) #prints false 



#changes booking status to cancelled (needs customer_id)
def cancel_booking(booking_id):
    sql = """
        UPDATE bookings
        SET booking_status = ?
        WHERE booking_id = ?
        """
    values = ("Cancelled", booking_id)   #this cancels the booking id only. add customer id later

    run(sql, values)

#cancellation test
#if __name__ == "__main__":
    #setup()
    #booking = Booking(None, 4, None, "bar", "home", "2026-12-01 08:00", None, None, "Requested" )
    #new_id = add_booking(booking)
    #print("saved booking:", new_id)

    #for cb in get_customer_bookings(4):
        #print("status:", cb.booking_id, cb.booking_status)

    #cancel_booking(new_id)

    #for cb in get_customer_bookings(4):
        #print("current status:", cb.booking_id, cb.booking_status)



#updates a drivers status in db(only driver can change this)
def set_driver_status(driver, new_driver_status):
    if new_driver_status not in ("Available", "Unavailable"):
        return False

    connection = connect_db()
    with connection:
        cursor = connection.execute(
            "UPDATE drivers SET driver_status = ? WHERE driver_id = ? ", 
            (new_driver_status, driver.driver_id)
        )
        changed = cursor.rowcount
    connection.close()

    if changed == 1:
        driver.driver_status = new_driver_status
        return True 
    return False 



#checks whether a driver has a booking at the same pickup time (might change this)
def driver_overlap_check(driver_id, pickup_time):
    sql = """
        SELECT * FROM bookings
        WHERE driver_id = ? AND pickup_time = ? AND booking_status IN ('Assigned', 'In Progress')
        """
    rows = fetch(sql, (driver_id, pickup_time))
    return len(rows) > 0



#assigns an available driver to a requested booking + checks if both driver and bookings exist before updating 
def assign_driver(booking_id, driver_id):

    bookings_row = fetch("SELECT pickup_time FROM bookings WHERE booking_id = ?", (booking_id,))
    if not bookings_row:
        return False, "Booking not found."

    driver_rows = fetch("SELECT driver_status FROM drivers WHERE driver_id = ?", (driver_id,))
    if not driver_rows:
        return False, "Driver not found."
    if driver_rows[0]['driver_status'] != 'Available':
        return False, "This driver is not available."
    
    pickup_time = bookings_row[0]['pickup_time']

    if driver_overlap_check(driver_id, pickup_time):
        return False, "Driver has a booking at this time."
    connection = connect_db()
    with connection:
        cursor = connection.execute(
            """
            UPDATE bookings
            SET driver_id = ?, booking_status = 'Assigned'
            WHERE booking_id = ? AND booking_status = 'Requested'
            """,
            (driver_id, booking_id))
        changed = cursor.rowcount
    connection.close()

    if changed == 1:
        return True, "Driver assigned."
    return False, "This booking can no longer be assigned to a driver."

#assign driver + overlap test 
#if __name__ == "__main__":
    #setup()

    #customer_id = register_user(Customer(None,"Robbie Shapiro", "theslap.com", "robarazzi", "rexsucks", "Nickelodeon Street", "123-666" ))
    #cat_id = register_driver(Driver(None, None,"Cat Valentine", "redheadcat.com", "catty", "meow123", "Hollywood Arts", "888-000", "G222", None, "Available" ))
    #beck_id = register_driver(Driver(None, None,"Beck Oliver", "canadianguy.com", "beckaroo", "ilovejade", "Hollywood Arts", "333-000", "H333", None, "Available" ))


    #booking_a = add_booking(Booking(None, customer_id, None, "67 Park","Church", "2026-12-01 09:00", None, None, "Requested" ))
    #booking_b = add_booking(Booking(None, customer_id, None, "45 Grill","Daycare", "2026-12-01 09:00", None, None, "Requested" ))
    #booking_c = add_booking(Booking(None, customer_id, None, "Parking Lot","Cafe", "2026-12-01 09:30", None, None, "Requested" ))
    #booking_d = add_booking(Booking(None, customer_id, None, "KFC","Dominoes", "2026-12-01 11:00", None, None, "Requested" ))
    #cancel_booking(booking_d)

    #print("ids:", customer_id, cat_id, beck_id, booking_a, booking_b, booking_c,booking_d )

    #print("1 A to Cat:", assign_driver(booking_a, cat_id))  #prints True, 'driver assigned'.
    #print("2 B to Cat:", assign_driver(booking_b, cat_id))  #prints false 'driver has a booking at this time'
    #print("3 B to Beck:", assign_driver(booking_b, beck_id)) #prints true 'driver assigned'
    #print("4 booking 999:", assign_driver(999, cat_id))  #prints false 'booking not found' (check for no booking id)
    #print("5 cancelled booking D to Cat:", assign_driver(booking_d, cat_id))  #prints false 'this booking can no longer be assigned to a driver'
    #print("6 C at 09:30 to Cat:", assign_driver(booking_c, cat_id))  #prints true 'driver assigned'

#driver status toggle test
#if __name__ == "__main__":
    #setup()

    #robbie = login_user("robarazzi", "rexsucks")
    #cat = login_user("catty", "meow123")
    #beck = login_user("beckaroo", "ilovejade")

    #booking_e = add_booking(Booking(None, robbie.user_id, None, "Christmas", "New Years", "2030-02-01 13:00", None, None, "Requested" ))
    #booking_f = add_booking(Booking(None, robbie.user_id, None, "New Years", "Valentine's Day", "2030-02-01 15:00", None, None, "Requested" ))

    #print("1 Cat to Unavailable:", set_driver_status(cat, "Unavailable" ))  #prints True
    #print("2 Cat's status:", cat.driver_status)        #prints unavailable
    #print("3 Beck's current status:", login_user("beckaroo", "ilovejade").driver_status)  #prints available
    #print("4 booking e to Cat:", assign_driver(booking_e, cat.driver_id))  #prints false "this driver is not available"
    #print("5 Cat new status:", set_driver_status(cat, "Available"))       #prints True
    #print("6 booking e to Cat:", assign_driver(booking_e, cat.driver_id))  #prints True "driver assigned"
    #print("7 booking f to driver 999:", assign_driver(booking_f, 999))  #prints false "driver not found"
    #print("8 random status 'Away':", set_driver_status(cat, "Away"))  #prints false
    #print("9 Cat's current status:", cat.driver_status)  #prints available 
