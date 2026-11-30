import tkinter as tk
from customer import Customer_page
#from customer import welcome
class Customer(tk.Toplevel):
      def __init__(self,app):
        super().__init__(app)

        self.app = app
        self.title("Customer Login")
        self.geometry("300x400")
        self.config(bg="lightblue")
        self.Label= tk.Label(self,text="Login",
                             font=("Times New Roman",13),
                             bg= "lightblue")#Label for the login at the top of the screen
        self.Label.grid(row=0, column=1, padx=5, pady=9)
        self.login_page()
        self.register()
# ==============Login============================================

      def login_page(self):
       # Allows user to input their username
        self.User_label= tk.Label(self, text="Username:", bg= "lightblue")
        self.User_label.grid(row=1, column=0, padx=2, pady=2)
        self.User_ent= tk.Entry(self)
        self.User_ent.grid(row=1, column=1, padx=2, pady=2)

        #Allows user to input their password 
        self.password_label= tk.Label(self, text="Password:", bg= "lightblue")
        self.password_label.grid(row=2, column=0, padx=2, pady=2)
        self.pass_entry= tk.Entry(self)
        self.pass_entry.grid(row=2, column=1, padx=2, pady=2)  
       

        #button to login to taxi booking system 
        self.log_btn= tk.Button(self,text="Login", 
                                activebackground="orange",
                                command=self.Cust_page
                                )
        self.log_btn.grid(row=3, column=1, padx=5, pady=5)

      def Cust_page(self):
          self.app.withdraw()
          Customer_page()

# ============ register ==========================================
      def register(self): 
          self.reg_lab= tk.Label(self,
                    text="Register Here",
                    font=("Times New Roman",13),
                      bg= "lightblue")
          self.reg_lab.grid(row=6, column=1,padx=5,pady=9)

          self.reg_user= tk.Label(self,
                            text="Name:", 
                            bg= "lightblue")
          self.reg_user.grid(row=7, column=0, padx=2, pady=2)

          self.reg_ent= tk.Entry(self)
          self.reg_ent.grid(row=7, column=1,padx=2, pady=2)

            #register email label and entry
          self.reg_email= tk.Label(self,
                        text="Email:", 
                        bg= "lightblue")
          self.reg_email.grid(row=8, column=0, padx=2, pady=2)

          self.email_reg= tk.Entry(self)
          self.email_reg.grid(row=8, column=1, padx=2, pady=2)

        #register phone number label and entry
          self.reg_phone= tk.Label(self,
                        text="Phone Number:",
                          bg= "lightblue")
          self.reg_phone.grid(row=9, column=0, padx=2, pady=2)

          self.phone_ent= tk.Entry(self)
          self.phone_ent.grid(row=9, column=1, padx=2, pady=2)

        #register address label and entry 
          self.reg_address= tk.Label(self,
                text="Address:",
                  bg= "lightblue")
          self.reg_address.grid(row=10, column=0, padx=2, pady=2)

          self.address_ent= tk.Entry(self)
          self.address_ent.grid(row=10, column=1, padx=2, pady=2)

        #register username label and entry 
          self.reg_username= tk.Label(self,
                        text="Username:",
                          bg= "lightblue")
          self.reg_username.grid(row=11, column=0, padx=2, pady=2)

          self.user_ent= tk.Entry(self)
          self.user_ent.grid(row=11, column=1, padx=2, pady=2)

        #register password label and entry
          self.reg_pass= tk.Label(self,
                        text="Password:", 
                        bg= "lightblue")
          self.reg_pass.grid(row=12, column=0, padx=2, pady=2)

          self.pass_ent= tk.Entry(self)
          self.pass_ent.grid(row=12, column=1, padx=2, pady=2)

        #registration button 
          self.reg_btn= tk.Button(self, 
                        activebackground="orange",
                        text="Register",)
          self.reg_btn.grid(row=13, column=1, padx=2, pady=2)

# =============== Back components =================================        
          self.back_log=tk.Button(self, text="<- Back",
                                          activebackground="orange",
                                           command=self.back_log)
          self.back_log.grid(row=14, column=1, padx=3, pady=3)
          
      def back_log(self):
          #print("Customer exit works")
          self.destroy()
          self.app.deiconify()
 

      
        

        
       
        
         
       

       

        