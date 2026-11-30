# Introduction-to-Software-Development-TB-project


--------------------------------------------------------------------------
--------------------------------------------------------------------------
                           WELCOME TO ROAD RUNNER

ABOUT PROJECT

Road Runner is a Taxi Booking System that was created using Python and SQLITE. It allows users to register, log in, book trips, view trips, assign trips and cancel trips. Each user has a specific role with different features in the app. 

CUSTOMERS
- Register / create account
- log in 
- book a trip
- view their bookings
- cancel a requested trip

DRIVERS (only as functions for now)
- Log in (driver accounts are registered by admins)
- view assigned bookings
- start trips
- complete trips
- update their status (available / unavailable)

ADMINS (only as functions for now)
- Log in
- create/ register new drivers
- view all bookings
- assign trips to available drivers with no overlaps

Structure/File order

1. draftmenu.py - text menu (only customer so far)
2. draftfunct.py- rules and checks that will be called by the menu /gui
3. draftdb.py - database code + starter accounts
4. draftmodel.py- the classes
5. customer.py (gui in progress)
6. drafttests.py (can be ignored)

GUI (in progress)
1. main_draft.py(completed for now)
2. cust_login.py(contains registration page aswell)
3. admin_login.py (completed)
4. driver_login.py(completed)
5. customer.py(in progress)
6. admin.py(needs to be made)
7. driver.py(needs to be made)
