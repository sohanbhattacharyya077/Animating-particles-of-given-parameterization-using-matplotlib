import numpy as np
import matplotlib.pyplot as p
from matplotlib.animation import FuncAnimation as anim

l=[]
for i in range(-800,800,2):
    l.append(i/800)
t=np.array(l)
x=t*5
y=t*3-t*t


figure, axes = p.subplots(2,2, figsize=(6,6)) #unpacking tuple, axes- 2D numpy array
#axes array consist of pyplott objects
#so each function is called using axes[i][j], not p
#axes[1][1].plot(t, 3*t-7*np.sin(t), color="blue")
#axes[1][1].set_title("random")

axes[0][0].plot(t,x, color="pink")
axes[0][0].set_title("x(t) vs t")
axes[0][0].grid()
axes[0][1].plot(t,y, color="red")
axes[0][1].set_title("y(t) vs t")
axes[0][1].grid()
axes[1][0].plot(x,y, color="gray")
axes[1][0].set_title("y(t) vs x(t)")
axes[1][0].grid()

pt,=axes[0][1].plot([],[],"ro")
def g(n):
    pt.set_data([t[n]],[y[n]])
    return pt,
a=anim(figure, g, frames=range(0,len(t),10), interval=5)  # to reduce video size

p.tight_layout()

#a.save("results/(subplot)Par_Animation.gif", writer="pillow", fps=30, dpi=100)
p.show()