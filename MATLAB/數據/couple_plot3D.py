import numpy as np
import matplotlib.pyplot as plt

time_max=10
tstep=1000

xa=np.zeros(tstep)
ya=np.zeros(tstep)
xb=np.zeros(tstep)
yb=np.zeros(tstep)
time=np.linspace(0,time_max,tstep)

#dimesions: kg, cm, s

k=0.2 #彈簧常數
k12=0.6
m1=0.2 #擺錘質量
m2=0.2
l=20 #彈簧在裝置上的初始長度
l0=20 #彈簧自己的原長
L=30 #擺長
xa_init=2 #初始位移
xb_init=2.2 #初始位移

A=(xa_init+xb_init)/2
B=(xa_init-xb_init)/2
C=0
theta=0
damped_factor=0
gravity_factor=0

dt=time_max/tstep
grav=980

def Couple_x(time,k,k12, m1, m2, A, B,C, theta, damped_factor, gravity_factor):
    
    freqa=( (k+k12)*(m1+m2)+np.sqrt( (-(k+k12)*(m1+m2))**2-4*m1*m2*((k+k12)**2-k12**2) ) )/(2*m1*m2)
    freqb=( (k+k12)*(m1+m2)-np.sqrt( (-(k+k12)*(m1+m2))**2-4*m1*m2*((k+k12)**2-k12**2) ) )/(2*m1*m2)
        
    Decay=np.exp(-damped_factor*time)
  
    position_axis_xa_the=(A*np.cos(freqa*time+theta)+B*np.cos(freqb*time+theta)+C)*Decay
    position_axis_xb_the=(A*np.cos(freqa*time+theta)-B*np.cos(freqb*time+theta)+C)*Decay
    return position_axis_xa_the, position_axis_xb_the

 

xa,xb=Couple_x(time,k,k12, m1, m2, A, B,C, theta, damped_factor, gravity_factor)
ya=L-np.sqrt(L**2-xa**2)    
yb=L-np.sqrt(L**2-xb**2)  

# plt.plot(time,xa,time,ya)
# plt.show()
# plt.close()
# plt.plot(time,xb,time,yb)
# plt.show()
# plt.close()

from vpython import *
scene = canvas(title="Couple Oscillation", width=1000, height=400, center=vec(0.5*l, 10, 0), background=vec(1, 1, 1))

cube_a=box(pos=vec(0, 0, 0),length=4, width=4, height=5 , background=vec(0.9, 0.9, 0.9))
cube_b=box(pos=vec(l, 0, 0),length=4, width=4, height=5 , background=vec(0.9, 0.9, 0.9))
spring_left=helix(pos=vec(-l,0,0), axis=vec(1,0,0),length=l,radius=1,coils=10,thickness=0.1)
spring_right=helix(pos=vec(2*l,0,0), axis=vec(-1,0,0),length=l,radius=1,coils=10,thickness=0.1)
spring_middle=helix(pos=cube_a.pos, axis=vec(1,0,0),length=l,radius=1,coils=10,thickness=0.1)
rod_a=cylinder(pos=vec(0,L,0), axis=vec(0,-1,0), length=L,radius=0.1)
rod_b=cylinder(pos=vec(l,L,0), axis=vec(0,-1,0), length=L,radius=0.1)

graph_motion = graph(title="motion", x=0, y=0, width=1000, height=400, xtitle="<i>t</i> (s)", ytitle="red: <i>xa</i>, blue: <i>xb</i> (cm)")
xat = gcurve(graph=graph_motion, color=color.red)
xbt = gcurve(graph=graph_motion, color=color.blue)

for n in range(0,2000):
      rate(100)
      cube_a.pos=vec(xa[n], ya[n], 0)
      cube_b.pos=vec(l+xb[n], yb[n], 0)
      spring_left.axis=cube_a.pos-vec(-l,0,0)
      spring_right.axis=vec(2*l,0,0)-cube_b.pos
      spring_middle.pos=cube_a.pos
      spring_middle.axis=cube_b.pos-cube_a.pos
      rod_a.axis=cube_a.pos-vec(0,L,0)
      rod_b.axis=cube_b.pos-vec(l,L,0)
      xat.plot(pos=(time[n], xa[n]))
      xbt.plot(pos=(time[n], xb[n]))