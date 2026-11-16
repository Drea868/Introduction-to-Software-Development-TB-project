# userclass containing name, email, phone and password
class user:
    def __init__(self, user_id, username, first_name, last_name, email, phone, password):
        self.user_id= user_id
        self.username= username
        self.first_name= first_name
        self.last_name= last_name 
        self.email= email
        self.phone= phone 
        self.password= password

    def customer(self):
      return f"User_Id: {self.user_id} |Username: {self.username} | First Name: {self.first_name} | Last Name: {self.last_name} | email: {self.email} | phone: {self.phone} | password: {self.password}"

class customer(user):
   def __init__(self, user_id, username,first_name, last_name,email, password, phone):
      super().__init__( user_id, username,first_name, last_name, email, phone, password)
      self.prof= "passenger"
      print("Welcome" + self.username + "|" + self.prof + "|" + self.prof)


class driver(user):
 def __init__(self, user_id,username, first_name, last_name, email, phone, password):
    super().__init__(user_id, username, first_name, last_name, email, password)
    self.prof= "driver"
    print("Welcome" + self.usernname + "|" + self.prof)

class admin(user):
   def __init__(self, user_id, username, first_name, last_name, email, phone, password):
      super().__init__(user_id, username, first_name, last_name, email, password)
      self.prof= "admin" 
      print("Welcome" + self.username + "|" + self.prof + "|" + self.prof)

class Vehicle: 
    def __init__(self, vehicle_id, driver_id, vehicle_make, vehicle_model, vehicle_colour, vehicle_plate):
       self.vehicle_id= vehicle_id
       self.driver_id= driver_id
       self.vehicle_make= vehicle_make 
       self.vehicle_model= vehicle_model
       self.vehicle_colour= vehicle_colour
       self.vehicle_plate= vehicle_plate

    def vehicle(self):
       return f"vehicle_id: {self.vehicle_id} | Driver_id: {self.driver_id} | Vehicle_make: {self.vehicle_make} | Vehicle_Model: {self.vehicle_model} | Vehicle_colour: {self.vehicle_colour} | Vehicle_plate: {self.vehicle_plate}"
    
    def vehic(self):
       print("Vehicle id" + self.vehicle_id + "|" + "Driver_id" + self.driver_id + "|" + "Vehicle_make" + self.vehicle_make + "|" + "Vehicle_model" + self.vehicle_model + "|" "Vehicle_colour" + self.vehicle_colour + "|" + "Vehicle_plate:" + self.vehicle_plate) # add more to this 
   
class Booking():
   def __init__(self, booking_id, customer_id, driver_id, pickup_location, dropoff_location, pickup_time, dropoff_time,booking_status):
      self.booking_id= booking_id
      self.customer_id= customer_id
      self.driver_id= driver_id
      self.pickup_location= pickup_location
      self.dropoff_location= dropoff_location 
      self.pickup_time= pickup_time 
      self.dropoff_time= dropoff_time 
      self.booking_status= booking_status

   def book(self):
    return f"Booking_id: {self.booking_id} | Customer_id: {self.customer_id} | Driver_id: {self.driver_id} | Pickup_Location: {self.pickup_location} | Dropoff_location: {self.dropoff_location} | Booking_status: {self.booking_status}"

   def booking(self):
      print("Booking_id:" + self.booking_id + "|" + "Customer_id:" + self.customer_id + "|" + "Driver_id:" + self.driver_id + "|" + "Pickup_location:" + self.pickup_location + "|" + "Dropoff_location:" + self.dropoff_location + "|" + "Booking_status:" + self.booking_status + "|")


