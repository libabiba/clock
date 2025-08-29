import time
import math

def sec(r, t):
    a= t*60
    x = r*math.sin(a)
    y = r*math.cos(a)
    return x,y
for i in range(9):
    print(sec(20,i))