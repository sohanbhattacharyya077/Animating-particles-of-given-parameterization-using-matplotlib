import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation as anim

t=np.linspace(-200,200,400)/100
x=0.5-t*t
fig1=plt.figure(figsize=(8,5), #size in inches
               facecolor="#99e8f2", dpi=50, #no of pixels in each inch
               num="Parabola anim"
               ) #obj of Figure class (like fig=Figure() -->creates a new figure

#Line2D(class) object: 
""" plt.plot() returns a list containing a line2D obj
thus p=plt.plot() ---> [obj], thus we do p,=plt.plot() to get the only element
also, its a line object, so input is two ARRAYS not numbers, point is a special case
where the line contains only 1 pt.
"""
point,=plt.plot([],[],"ro-") #this does'nt execute the function
point.set_data([2],[4.5])
plt.plot([3],[2],"ro")

#func to update the point object, it returns a tuple containing all updated objects
def f(frame):                   
    point.set_data([t[frame]], [x[frame]]) #not (t[frame], x[frame]) as input is array
    return point,    #returning tuple as in some cases we want to update more than one object, so we make a tuple out of all the objects to change
#ani-->obj of FuncAnimation: if not used, ie anim(...) only, the object is destroyed
ani=anim(fig1, f, frames=range(0,len(t),5), interval=50) #interval=time b/w 2 frames in ms, skipping every 5 frame

plt.plot(t,x, label="parab.") #to track particle
plt.legend()
plt.grid()

ani.save("results/Projectile_anim.gif", writer="pillow", fps=30, dpi=100)
plt.show()


