import tkinter as tk 
#Will upload updated version and take down this draft main.py


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Road Runner")
        self.geometry("300x300")
        self.config(bg="lightblue")
       
        self.pages = {}
        for page in {welcomewidget, cust_Login}:
         self.pages[page.__name__] = page(self)

        self.current_page= None
        self.show_page("welcomewidget")

    def show_page(self, name):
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
                              font=("Times New Roman",13), bg="lightblue")
        wel_label.grid(row=1, column=1, pady=5)

        wel_slog= tk.Label(self,text="Where the service is fast and beeping reliable",
                                bg="lightblue")
        wel_slog.grid(row=2,column=1,padx=12, pady=5)

class cust_Login(tk.Frame):
     def __init__(self, app):
         super().__init__(app)
         self.app= app
        
        
         customer_label=tk.Label(text="Customer Portal",
                                 font=("Times New Roman",12),
                                    bg="lightblue")
         customer_label.grid(row=1,column=1)
            # work on that file first 
         customer_btn= tk.Button(text="Customer ",
                                        activebackground="orange")
         customer_btn.grid(row=2, column=1, pady=5)

         admin_label= tk.Label(text="Admin portal", 
                               font=("Times New Roman",12),
                               bg="lightblue")
         admin_label.grid(row=3, column=1, pady=5)

         admin_btn= tk.Button(text="Admin", 
                              activebackground="orange")
         admin_btn.grid(row=4, column=1)

         driver_label= tk.Label(text="Driver portal",
                                font=("Times New Roman",12),
                                bg="lightblue")
         driver_label.grid(row=5, column=1)
         driver_btn= tk.Button(text="Driver ",
                               activebackground="orange")
         driver_btn.grid(row=6, column=1)
        
if __name__ == "__main__":
    app= App()
    app.mainloop()
