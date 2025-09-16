import math
# Function 1 (30): Convert the given polar coordinates (r,θ) to Cartesian coordinates (x,y). 
# This function should take the polar coordinates (r,θ) and return Cartesian coordinates (x,y).
def polar_to_cartesian(r, theta):
# convert to radians
    theta_rad = math.radians(theta)
    x = round(r * math.cos(theta_rad), 5)
    y = round(r * math.sin(theta_rad), 5)
    return (x, y)

# Function 2(30): Convert Cartesian coordinates (x,y) to polar coordinates (r,θ).
# This function should take the Cartesian coordinates (x,y) as input and return the polar coordinates (r,θ).
def cartesian_to_polar(x, y):
    r = round(math.sqrt(x**2 + y**2), 5)
    theta = round(math.degrees(math.atan2(y, x)), 5)
    return (r, theta)

# Function 3 (40): Calculate the position of pendulum for (A, f, ϕ, t).
# This function should take (A, f, ϕ, t) as input and return the position value x.
def pendulum_position(A, f, phi, t):

#conver to radians

    phi_rad = math.radians(phi)

#angular frequency
    
    omega = 2 *math.pi * f 

    x_t = round(A * math.cos(omega * t * + phi_rad), 5)

    return x_t

# input values
r = float(input("Enter the radius (r): "))
theta = float(input("Enter the angle in degress (theta): "))

polar_to_cartesian(r , theta)

print(f"The cartesian coordinates are : {polar_to_cartesian(r, theta)}")

# input values
x = float(input("Enter the x coordinate: "))
y =float(input("Enter the y coordinate: "))

cartesian_to_polar(x, y)

#Ouptu results
print(f" The polar coordinates are : {cartesian_to_polar(x,y)}")

# input values

A = float(input("Enter the amplitude (A): "))
f = float(input("Enter the frequency (f): "))
phi = float(input("Enter the phase (phi) in degrees:"))
t = float(input("Enter the time (t): "))

pendulum_position(A, f, phi, t)

# Output results
print(f"The position of the pendulum is: {pendulum_position(A, f, phi, t)}")




