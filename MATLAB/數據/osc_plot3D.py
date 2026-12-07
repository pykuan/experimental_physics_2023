import numpy as np
import matplotlib.pyplot as plt

time_max=10
tstep=1000

x=np.zeros(tstep)
y=np.zeros(tstep)
t=np.linspace(0,time_max,tstep)

#dimesions: kg, cm, s

k1=5 #彈簧常數
k2=5
m=0.2 #擺錘質量
l=20 #彈簧在裝置上的初始長度
l0=20 #彈簧自己的原長
L=30 #擺長

x[0]=3 #x方向初始位移
y[0]=L-np.sqrt(L**2-x[0]**2)
x[1]=x[0]
y[1]=y[0]
dt=time_max/tstep
grav=980

def diff_central_x(k1,k2,m,l,l0,x,y,x_,dt):
    l1=np.sqrt((l+x)**2+y**2)
    l2=np.sqrt((l-x)**2+y**2)
    F=( (k1/l1)*(l1-l0)*(l+x) - (k2/l2)*(l2-l0)*(l-x) )/m
    Diff=-F*dt**2+2*x-x_
    return(Diff)

for n in range(2,tstep):
    x[n]=diff_central_x(k1,k2,m,l,l0,x[n-1],y[n-1],x[n-2],dt)
    y[n]=L-np.sqrt(L**2-x[n]**2)    

plt.plot(t,x)
plt.plot(t,y)


from vpython import *
scene = canvas(title="SHM Oscillation", width=1000, height=400, center=vec(0, 10, 0), background=vec(1, 1, 1))

#x_axis=arrow(pos=vec(0,0,0),length=5,axis=vec(1,0,0),shaftwidth=0.1,color=color.blue)
#z_axis=arrow(pos=vec(0,0,0),length=5,axis=vec(0,0,1),shaftwidth=0.1,color=color.black)
#floor= box(pos=vec(0, -0.1, 0),length=40, width=40, height=0.1 , background=vec(0.9, 0.9, 0.9))

cube=box(pos=vec(0, 0, 0),length=4, width=4, height=5 , background=vec(0.9, 0.9, 0.9))
spring_left=helix(pos=vec(-l,0,0), axis=vec(1,0,0),length=l,radius=1,coils=10,thickness=0.1)
spring_right=helix(pos=vec(l,0,0), axis=vec(-1,0,0),length=l,radius=1,coils=10,thickness=0.1)
rod=cylinder(pos=vec(0,L,0), axis=vec(0,-1,0), length=L,radius=0.1)

graph_motion = graph(title="motion", x=0, y=0, width=1000, height=400, xtitle="<i>t</i> (s)", ytitle="red: <i>x</i>, blue: <i>y</i> (cm)")
xt = gcurve(graph=graph_motion, color=color.red)
yt = gcurve(graph=graph_motion, color=color.blue)

for n in range(0,2000):
     rate(100)
     cube.pos=vec(x[n], y[n], 0)
     spring_left.axis=cube.pos-vec(-l,0,0)
     spring_right.axis=vec(l,0,0)-cube.pos
     rod.axis=cube.pos-vec(0,L,0)
     
     xt.plot(pos=(t[n], x[n]))
     yt.plot(pos=(t[n], y[n]))