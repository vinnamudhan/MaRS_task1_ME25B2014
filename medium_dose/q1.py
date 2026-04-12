#code for medium dose question 1
#me25b2014

import math

def transform(x, y, z, rx, ry, rz, tx, ty, tz):
   
    # converting the given angle to radians for sin() and cos() in python's math function
    rx = math.radians(rx)
    ry = math.radians(ry)
    rz = math.radians(rz)
    
    #Rotating the coordinate axis along X
    y1 = y*math.cos(rx) - z*math.sin(rx)
    z1 = y*math.sin(rx) + z*math.cos(rx)
    x1 = x
    
    #Rotating the coordinate axis along Y
    x2 = x1*math.cos(ry) + z1*math.sin(ry)
    z2 = -x1*math.sin(ry) + z1*math.cos(ry)
    y2 = y1
    
    #Rotating the coordinate axis along Z
    x3 = x2*math.cos(rz) - y2*math.sin(rz)
    y3 = x2*math.sin(rz) + y2*math.cos(rz)
    z3 = z2
    
    #Translating the coordinate axis 
    x_world = x3 + tx
    y_world = y3 + ty
    z_world = z3 + tz
    
    return (x_world, y_world, z_world)

x,y,z=map(float, input("Enter the object coordinates, seperated by spaces : ").split())
rx,ry,rz=map(float, input("Enter the camera rotation in all three directions, seperated by spaces : ").split())
tx,ty,tz=map(float, input("Enter the rover coordinates in world space, seperated by spaces : ").split())
print("The objects position in world frame is ",transform(x,y,z,rx,ry,rz,tx,ty,tz))
