import sqlite3

connection = sqlite3.connect('draft_taxi.db')
cursor = connection.cursor()

cursor.execute("SELECT * FROM users")

users = cursor.fetchall()

for user in users:
    print(user)


connection.close()



#functions 
import sqlite3

def register_customer(first_name, last_name, username, role,  email, password, address, phone_number):
    connection = sqlite3.connect('draft_taxi.db')
    cursor = connection.cursor()

    cursor.execute("INSERT INTO users (first_name, last_name, username, role, email, password, address, phone_number) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                   (first_name, last_name, username, role, email, password, address, phone_number))

    connection.commit()
    connection.close()  



#test function 


from database import register_customer

register_customer(
    "Rick",
    "Morty",
    "rickandmorty",
    "customer",
    "rickymorty@gmail.com",
    "picklerick",
    "123 Main St",
    "555-1234"

)
