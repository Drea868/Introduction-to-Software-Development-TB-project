from draftfunct import (login, create_customer_account, create_booking, get_customer_booking_list, cancel_customer_booking, start_app)



#shows welcome message when system starts 
def welcome_menu(): 
    print("\n=============================")
    print("    Welcome to Road Runner!")
    print(" Where the service is fast and beeping reliable.")
    print("==============================")

    account_menu()

#options for user
def account_menu():
    while True:
        print("\n=== Account Menu ===")
        print("1. Log in")
        print("2. Create an account")
        print("3. Exit")
        choice = input("Choose: ")

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")

            valid, account = login(username, password)

            if valid:
                user_menu(account)
            else:
                print(account)

        elif choice == "2":
            full_name = input("Full name: ")
            email = input("Email: ")
            username = input("Username: ")
            password = input("Password: ")
            confirm_password = input("Confirm password: ")
            address = input("Address: ")
            phone_number = input("Phone number: ")

            valid, message = create_customer_account(
                full_name, 
                email, 
                username,
                password,
                confirm_password,
                address,
                phone_number
            )
            print (message)

        elif choice == "3":
            print("Thank you for choosing Road Runner!")
            break #stops loop

        else:
            print("Invalid selection. Please try again")



#options for a logged in customer 
def user_menu(user):
    while True:
        print("\n=== Customer Menu ===")
        print("1. Book a trip.")
        print("2. My bookings")
        print("3. Cancel a booking")
        print("4. Log out")
        choice = input("Choose: ")

        if choice == "1":
            pickup_location = input("Pickup location: ")
            dropoff_location = input("Dropoff location: ")
            pickup_time = input("Time (YYYY-MM-DD HH:MM): ")

            valid, message = create_booking(
                user,
                pickup_location,
                dropoff_location,
                pickup_time
            )

            print(message)

        elif choice == "2":
            valid, bookings = get_customer_booking_list(user)

            if valid:
                if bookings:
                    for booking in bookings:
                        print("\nBooking ID", booking.booking_id)
                        print("Pickup:", booking.pickup_location)
                        print("Dropoff:", booking.dropoff_location)
                        print("Pickup time:", booking.pickup_time)
                        print("Status:", booking.booking_status)
                        print("Fare:", booking.fare)

                else:
                        print("You have no bookings yet.")

            else:
                    print(bookings)


        elif choice == "3":
            booking_id = input("Please enter booking ID to cancel: " )

            valid, message = cancel_customer_booking(user, booking_id)
            print(message)

        elif choice == "4":
            print("Logging out...")
            break

        else:
            print("Invalid selection. Please Try again.")


#starts db setup before 
if __name__ == "__main__":
    start_app()
    welcome_menu()
