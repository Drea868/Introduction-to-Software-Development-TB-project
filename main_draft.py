import tkinter as tk 
from cust_login import Customer
from admin_login import Admin
from driver_login import Driver

class RR(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Road Runner")
        self.geometry("300x300")
        self.config(bg="lightblue")
       
        self.pages = {}
        for page in {welcomewidget, cust_Login}:
         self.pages[page.__name__] = page(self)

        self.current_page= None
        self.switch_page("welcomewidget")

    def switch_page(self, name):
        if self.current_page is not None:
            self.current_page.grid_forget()

        self.current_page= self.pages[name]
        self.current_page.grid(row=0, column=1, sticky="nsew")

class welcomewidget(tk.Frame):
    def __init__(self, app):
        super().__init__(app)
        self.config(bg="lightblue")
        self.app= app
        wel_label= tk.Label(self,text='Welcome to Road Runner',
                              font=("Times New Roman",13), 
                              bg="lightblue")
        wel_label.grid(row=1, column=1, pady=5)

        wel_slog= tk.Label(self,
                           text="Where the service is fast and beeping reliable",
                                bg="lightblue")
        wel_slog.grid(row=2,column=1,padx=12, pady=5)


class cust_Login(tk.Frame):
     def __init__(self, app):
         super().__init__(app)
         self.app= app
        
# =============== Customer side ==================================
         customer_label=tk.Label(text="Customer Portal",
                                 font=("Times New Roman",12),
                                    bg="lightblue")
         customer_label.grid(row=1,column=1)
            # work on that file first 
         customer_btn= tk.Button(text="Customer ",
                                        activebackground="orange",
                                        command=self.open_login
                                        )
         customer_btn.grid(row=2, column=1, pady=5)

#=============== Admin side ======================================
         admin_label= tk.Label(text="Admin portal", 
                               font=("Times New Roman",12),
                               bg="lightblue")
         admin_label.grid(row=3, column=1, pady=5)

         admin_btn= tk.Button(text="Admin", 
                              activebackground="orange",
                              command=self.admin_open 
                              )
         admin_btn.grid(row=4, column=1)

    # =========== Driver side ===========================
         driver_label= tk.Label(text="Driver portal",
                                font=("Times New Roman",12),
                                bg="lightblue")
         driver_label.grid(row=5, column=1)
         driver_btn= tk.Button(text="Driver ",
                               activebackground="orange", 
                               command=self.driver_open)
         driver_btn.grid(row=6, column=1)

# opens the customer login page and hides the main window when login is opened 
     def open_login(self):
        self.app.withdraw()
        Customer(self.app)

# opens the admin login page when button is clicked and hides the main window
     def admin_open(self):
         self.app.withdraw()
         Admin(self.app)

#opens the driver login page when button is clicked also hides the main window
     def driver_open(self):
         self.app.withdraw()
         Driver(self.app)
    

if __name__ == "__main__":
    app= RR()
    app.mainloop()

