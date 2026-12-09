import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation as anim

t=np.linspace(0,399,400)/100

#Creating multiple points with given parametrization

x1=5*t       # Particle 1
x2=0.5+t*t   # Particle 2

y=np.sin(t) # Particle 1
z=np.cosh(t) # Particle 2

fig2=plt.figure()  
plt.plot(x1,y, label="sin(t)") 
plt.plot(x2,z, label="cos-1(t)")

p1,=plt.plot([],[], "bo")
p2,=plt.plot([],[], "ro-")

#point update function
def g(n):
    p1.set_data([x1[n]], [y[n]])
    p2.set_data([x2[n]], [z[n]])
    return p1, p2

ani2=anim(fig2, g, frames=len(t), interval=100)

plt.grid()
plt.show()