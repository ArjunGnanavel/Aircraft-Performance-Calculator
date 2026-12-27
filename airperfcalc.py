import math

fuel_capacity=1000 #gallons
fuel_cons_rate=50 #gallons per hour
true_air_speed=150 #knots
payload=5000 #pounds
fuel_weight=6000 #pounds
moment_list=[1000,250] #pounds-feet
total_weight=1500 #pounds
cl=1.5
rho=1.225 #kg/m^3
v=100 #m/s
s=20 #m^2
cd=.02
mass=5000 #kg
g=9.81
thrust=6000 #Newtons
drag=5000 #Newtons
in_vel=50 #initial velocity in m/s
acceleration=2 #m/s^2
time=10 #seconds

def pretty_print(range,endurance,totalWeight,gc_position,lift,drag,weight,acceleration,velocity,distance):
    return (
    f"The range of the aircraft is {range:.2f} miles.\n"
    f"The endurance of the aircraft is {endurance:.2f} hours.\n"
    f"The total weight of everything in the aircraft is {totalWeight} pounds.\n"
    f"The center of gravity of the aircraft is at {gc_position:.3f} feet.\n"
    f"The lift force of the aircraft is {lift:.3f} Newtons.\n"
    f"The drag force of the aircraft is {drag:.3f} Newtons.\n"
    f"The weight of the aircraft is {weight:.3f} Newtons.\n"
    f"The acceleration of the aircraft is {acceleration:.3f} m/s^2.\n"
    f"The velocity of the aircraft is {velocity:.3f} m/s.\n"
    f"The distance traveled by the aircraft is {distance:.3f} meters.\n")

def calc_endurance(fuel_capacity,fuel_cons_rate):
    endurance=fuel_capacity/fuel_cons_rate
    return endurance
def calc_range(endurance,true_air_speed):
    range=endurance*true_air_speed
    return range
def calc_totalWeight(fuel_weight,payload,total_weight):
    totalWeight=fuel_weight+payload+total_weight
    return totalWeight
def calc_gc(moment_list,total_weight):
    total_Moment = sum(moment_list)
    gc_position=total_Moment / total_weight
    return gc_position
def calc_weight(mass,g):
    weight=mass*g
    return weight
def calc_acc(lift,thrust,weight,drag,mass):
    forcesx=thrust-drag
    forcesy=lift-weight
    accx=forcesx/mass
    accy=forcesy/mass
    acceleration=math.sqrt(accx**2+accy**2)
    return acceleration
def calc_vel(in_vel,acceleration,time):
    velocity=in_vel+acceleration*time
    return velocity
def calc_lift(rho,velocity,s,cl):
    lift=.5*rho*velocity**2*s*cl
    return lift
def calc_drag(rho,velocity,s,cd):
    drag=.5*rho*velocity**2*s*cd
    return drag
def calc_dist(initial_velocity,time,acceleration):
    distance=initial_velocity*time+.5*acceleration*time**2
    return distance

endurance=calc_endurance(fuel_capacity,fuel_cons_rate)
range=calc_range(endurance,true_air_speed)
totalWeight=calc_totalWeight(fuel_weight,payload,total_weight)
gc=calc_gc(moment_list,total_weight)
weight=calc_weight(mass,g)
lift=calc_lift(rho,in_vel,s,cl)
drag=calc_drag(rho,in_vel,s,cd)

acc=calc_acc(lift,thrust,weight,drag,mass)
vel=calc_vel(in_vel,acc,time)
dist=calc_dist(in_vel,time,acc)

hi=pretty_print(range,endurance,totalWeight,gc,lift,drag,weight,acc,vel,dist)

with open('Aircraft_Performance.txt','w') as file:
    file.write(hi)
