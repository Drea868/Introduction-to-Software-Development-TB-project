import sqlite3
import tkinter as tk 
from tkinter import ttk, messagebox 
#general idea but login registration and homepage are split from eachother and will link back using import 


# change grid to pack and use frames 
class TB_App:
    def __init__(self):

        self.login()

    def login(self):
        self.root= tk.Tk()
        self.root.title("Login Screen")
        self.root.geometry("250x300")
        self.root.config(bg="lightblue")
        #login frame
        self.login_frame= tk.Frame(self.root)
        self.Label= tk.Label(self.login_frame,
                             text="Login",
                             font=("Times New Roman",13))#Label for the login at the top of the screen
       # Allows user to input their username
        self.User_label= tk.Label(self.login_frame,
                                  text="Username:")
        self.User_ent= tk.Entry(self.login_frame) 
        #Allows user to input their password 
        self.password_label= tk.Label(self.login_frame,
                                      text="Password:")
        self.pass_entry= tk.Entry(self.login_frame)
        #roles select with a comboBox 

        #button to login to taxi booking system 
        self.log_btn= tk.Button(self.login_frame,
                                text="Login",
                                command=lambda:self.welcome())
        #option to register consisting of labels and a button for registration 
        self.or_label= tk.Label(self.login_frame,
                                text="OR") 
        self.create_acc= tk.Label(self.login_frame,
                                  text="Create Account")
        self.reg_btn= tk.Button(self.login_frame, 
                                text="Register",
                                command=lambda: self.register())

        #All grid closes to make cose look neater  
        self.login_frame.grid(sticky="nsew")
        self.Label.grid(row=0, column=1, padx=5, pady=9)
        self.User_label.grid(row=1, column=0, padx=9, pady=9)
        self.User_ent.grid(row=1, column=1, padx=9, pady=9)
        self.password_label.grid(row=2, column=0, padx=9, pady=9)
        self.pass_entry.grid(row=2, column=1, padx=9, pady=9)   
        self.log_btn.grid(row=3, column=1, padx=5, pady=5)
        self.or_label.grid(row=4, column=1)
        self.create_acc.grid(row=5, column=0)
        self.reg_btn.grid(row=5, column=1, padx=5, pady=5)

        self.root.mainloop()

        #Create account/ register 
    def register(self):
        self.root.destroy()
        self.reg_wind= tk.Tk()
        self.reg_wind.title("Registration Window")
        self.reg_wind.geometry("250x300")

        #frame for registration window
        self.reg_frame= tk.Frame(self.reg_wind)
       
        #registration label register user 
        self.reg_lab= tk.Label(self.reg_frame,
                               text="Register Here",
                               font=("Times New Roman",13))
        self.reg_user= tk.Label(self.reg_frame,
                                text="Name:")
        self.reg_ent= tk.Entry(self.reg_frame)

        #register email label and entry
        self.reg_email= tk.Label(self.reg_frame,
                                 text="Email:")
        self.email_reg= tk.Entry(self.reg_frame)

        #register phone number label and entry
        self.reg_phone= tk.Label(self.reg_frame,
                                 text="Phone Number:")
        self.phone_ent= tk.Entry(self.reg_frame)

        #register address label and entry 
        self.reg_add= tk.Label(self.reg_frame,
                               text="Address:")
        self.address_ent= tk.Entry(self.reg_frame)

        #register username label and entry 
        self.reg_username= tk.Label(self.reg_frame,
                                     text="Username:")
        self.user_ent= tk.Entry(self.reg_frame)

        #register password label and entry
        self.reg_pass= tk.Label(self.reg_frame,
                                text="Password:")
        self.pass_ent= tk.Entry(self.reg_frame)
        #registration button 
        self.reg_btn= tk.Button(self.reg_frame,
                                text="Register",
                                command=lambda: self.login())
        #all grid closes
        self.reg_frame.grid(row=0, column=0)
        self.reg_lab.grid(row=0, column=1,padx=5, pady=5)
        self.reg_user.grid(row=1, column=0, padx=5, pady=6)
        self.reg_ent.grid(row=1, column=1)
        self.reg_email.grid(row=2, column=0, padx=5, pady=5)
        self.email_reg.grid(row=2, column=1)
        self.reg_phone.grid(row=3, column=0, padx=5, pady=5)
        self.phone_ent.grid(row=3, column=1)
        self.reg_add.grid(row=4, column=0, padx=5, pady=5)
        self.address_ent.grid(row=4, column=1)
        self.reg_username.grid(row=5, column=0, padx=5, pady=5)
        self.user_ent.grid(row=5, column=1)
        self.reg_pass.grid(row=6, column=0, padx=5, pady=5)
        self.pass_ent.grid(row=6, column=1)
        self.reg_btn.grid(row=7, column=1)

        #will link to a function 
        self.root.mainloop()

        """
        #links to database (ignore for now this is an example)
        def Login(self):
            conn= sqlite3.connect('draftdb.py')
            cursor = conn.cursor 

            username= self.User_ent.get()
            password= self.pass_ent.get()

            cursor.execute("SELECT * FROM users WHERE username= ?")
            login_user= cursor.fetchone()

            if login_user: 
                self.show(login_user)

            else:
                messagebox.show(title="Failed to Login", message="invalid username")

            conn.close()
       """ 

    def welcome(self):#change wel to login to connect the definitions(ignore)
            self.root.destroy()
            self.welcome_wind= tk.Tk()
            self.welcome_wind.title("Welcome back")
            self.welcome_wind.geometry("500x300")
            self.welcome_wind.config(bg="Lightblue")

            # frame acts as a container for the buttons
            self.wel_frame= tk.Frame(self.welcome_wind,
                                     bd=2, 
                                     padx=5, 
                                     pady=5, 
                                     bg="darkblue")
            self.wel_frame.grid(row=1, column=0)
            #make booking buttton 
            self.book_btn= tk.Button(self.wel_frame, 
                                    text="Make Booking",
                                    font=("Times New Roman",13),
                                    activebackground="orange", 
                                    command=lambda:make_booking())
            self.book_btn.grid(row=1, column=1)

            #view booking button 
            self.view_book_btn= tk.Button(self.wel_frame,
                                          text="View Booking",
                                          font=("Times New Roman",13),
                                          activebackground="orange",
                                          command=lambda:view_booking())
            self.view_book_btn.grid(row=1, column=2)

            #My Profile button 
            self.view_profile_btn= tk.Button(self.wel_frame,
                                             text="View Profile", 
                                             font=("Times New Roman",13),
                                             activebackground="orange")
            self.view_profile_btn.grid(row=1, column=3)

            #pages frame that contains the forms, treeview(display) and profile
            self.pages=tk.Frame(self.welcome_wind, bg="lightblue")
            self.pages.grid(row=4, column=0,)
         
            #make booking frame and page 
            def make_booking():
                self.booking_frame= tk.Frame(self.pages, padx=120, pady=5)
                self.booking_lb= tk.Label(self.booking_frame,
                                          text="Make a Booking",
                                          font=("Times New Roman",12))
                self.booking_lb.grid(row=3, column=1,padx=20, pady=5)

                #booking labels for user and entry
                self.booking_user_lab= tk.Label(self.booking_frame,
                                                text="Username:")
                self.booking_user_ent= tk.Entry(self.booking_frame)
                #pickup location label and entry 
                self.pickup_locat= tk.Label(self.booking_frame,
                                            text="Pickup Location:")
                self.pickup_ent= tk.Entry(self.booking_frame)
                #dropoff location label and entry 
                self.dropoff_locat= tk.Label(self.booking_frame,
                                             text="Pickup Location:")
                self.dropoff_ent= tk.Entry(self.booking_frame)
                #pickup time label and entry
                self.pickup_time= tk.Label(self.booking_frame,
                                           text="Pickup Time")
                self.pickupT_ent= tk.Entry(self.booking_frame)
                #date label and entry 
                self.date= tk.Label(self.booking_frame,
                                    text="Date:")
                self.date_ent= tk.Entry(self.booking_frame)
                #confirmation button 
                self.confirm_btn= tk.Button(self.booking_frame,
                                            text="Confirm",
                                            font=("Times New Roman",12))

                #grid closes for all functions
                self.booking_user_lab.grid(row=4, column=0, padx=6, pady=5)
                self.booking_user_ent.grid(row=4, column=1, padx=6, pady=5, sticky="ew")
                self.pickup_locat.grid(row=5, column=0)
                self.pickup_ent.grid(row=5, column=1,padx=6, pady=5,sticky="ew")
                self.dropoff_locat.grid(row=6, column=0)
                self.dropoff_ent.grid(row=6, column=1,padx=6, pady=5,sticky="ew" )
                self.pickup_time.grid(row=7, column=0)
                self.pickupT_ent.grid(row=7, column=1, padx=6, pady=5,sticky="ew")
                self.date.grid(row=8,column=0)
                self.date_ent.grid(row=8, column=1, padx=6, pady=5, sticky="ew")
                self.confirm_btn.grid(row=9, column=1)
                self.booking_frame.grid()

            def view_booking():
             
             self.viewB_frame= tk.Frame(self.pages, padx=120,pady=5)
             self.viewB_label= tk.Label(self.viewB_frame,
                                        text="View Booking",
                                        font=("Times New Roman",12))
             
             self.display= ttk.Treeview(self.viewB_frame)
             self.display["column"]= ("booking ID", "User ID", "driver ID", "Pickup Location", "Dropoff Location", "Pickup time", "Date")

            




             
             self.viewB_label.grid(row=3, column=1, padx=20, pady=5)
             self.viewB_frame.grid()
             self.root.mainloop()

if __name__ == "__main__":
    TB_App()





