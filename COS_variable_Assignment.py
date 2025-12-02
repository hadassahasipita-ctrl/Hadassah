def force():
    mass = int(input("Enter the mass of the object: "))
    acceleration = float(input("Enter the acceleration of the object: "))
    force = mass * acceleration
    print(force)

def volume():
    num = 1.33
    pi = 3.142
    radius = int(input("Enter a value for radius: "))
    height = float(input("Enter a value for height: "))
    volume = num * pi* radius * radius* height* volume
    print(volume)

def density():
    mass = int(input("Enter a value for mass: "))
    volume = int(input("Enter a value for volume: "))
    density = mass / volume
    print(density)

def momentum():
    mass = int(input("Enter a value for mass: "))
    volume = int(input("Enter a value for volume: "))
    momentum = mass * volume
    print(momentum)

def impulse():
    force = int(input("Enter a value for force(N): "))
    time = float(input("Enter a value for time(s): "))  
    impulse = force * time
    print(impulse) 


def choice():
    user_name = input("Please enter your name:" )
    print(f"Hi {user_name} please pick a choice:  \n 1 = force \n 2= volume\n 3= density \n 4= momentum \n 5= impulse")  
    choice = int(input("Enter an integer:")) 
    if choice == 1:
       force()
    elif choice == 2:
       volume()
    elif choice == 3:
       density()
    elif choice == 4:
       momentum()
    elif choice == 5:
       impulse()
    else:
       print('Invalid choice')

choice()    