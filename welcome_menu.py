# customer welcome screen/ menu
print('Welcome to Road Runner, Where the service is fast and meeping reliable')

print('menu:')
print('1. log in')
print('2. book ride')
print('3. view ride')
print('4. cancel ride')

choice = input('please select an action:')


if choice == '1':
    print("welcome back") 

elif choice == '2':
    print('Booking a ride')
elif choice == '3': 
    print(" viewing ride service")
elif choice == '4':
    print("cancelling your booking")
else:
    print('An error occurred')



