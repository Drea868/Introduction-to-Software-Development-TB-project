
# User class is the base class for any user of the app(drivers, customers, admins) so we can have info about them(name, email, username etc)
class User:
    def __init__(self, user_id, full_name, email, username, password, address, phone_number ):                #shows what attributes a user has to fill in. This runs when a user is created 
        self.user_id = user_id
        self.full_name = full_name            # self. stores the values for later use
        self.email = email
        self.username = username
        self.password = password
        self.role = None                      #this is blank because a plain user doesnt have a role yet
        self.address = address
        self.phone_number = phone_number


class Customer(User):                                                      #child class of user. everything a user has a customer has. a customer is a specialized type of user.
    def __init__(self, user_id, full_name, email, username, password, address, phone_number):                #shows what attributes a customer has to fill in. This runs when a customer is created
        super().__init__(user_id, full_name, email, username, password, address, phone_number)
        self.role = "Customer"                       #labels the user as a customer. allows menu check for role later to only show customer features.


class Driver(User):                                                                                          #child class of user. everything a user has a driver has. a driver is a specialized type of user. the driver has a drivers license number, rating and driver status.
    def __init__(self, user_id, driver_id, full_name, email, username, password, address, phone_number, drivers_license_number, rating, driver_status):
        super().__init__(user_id, full_name, email, username, password, address, phone_number)
        self.driver_id = driver_id
        self.drivers_license_number = drivers_license_number
        self.rating = rating
        self.driver_status = driver_status
        self.role = "Driver"


class Admin(User):                                                                                           #the same as driver and customer but the admin has no extra attributes.
    def __init__(self, user_id, full_name, email, username, password, address, phone_number):
        super().__init__(user_id, full_name, email, username, password, address, phone_number)
        self.role = "Admin"


class Vehicle:                                                                                               #this is its own class because it is not a user. it has its own attributes. the vehicle has a vehicle id, driver id, vehicle make, vehicle model, vehicle colour and license plate.
    def __init__(self, vehicle_id, driver_id, vehicle_make, vehicle_model, vehicle_colour, license_plate):
        self.vehicle_id = vehicle_id
        self.driver_id = driver_id
        self.vehicle_make = vehicle_make
        self.vehicle_model = vehicle_model
        self.vehicle_colour = vehicle_colour
        self.license_plate = license_plate


class Booking:                                                                                               #this is its own class because it is not a user. it has its own attributes. the booking has a booking id, customer id, driver id, pickup location, dropoff location, pickup time, dropoff time, fare and booking status.
    def __init__(self, booking_id, customer_id, driver_id, pickup_location, dropoff_location, pickup_time, dropoff_time, fare, booking_status):
        self.booking_id = booking_id
        self.customer_id = customer_id
        self.driver_id = driver_id
        self.pickup_location = pickup_location
        self.dropoff_location = dropoff_location
        self.pickup_time = pickup_time
        self.dropoff_time = dropoff_time
        self.fare = fare
        self.booking_status = booking_status
