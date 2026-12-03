import numpy as np
import matplotlib.pyplot as plt

H=1
Hw=[0.18,0.20,0.22,0.255,0.275]      #water height
mb=0.028                              #bottle mass
mwater=[0.083,0.095,0.11,0.135,0.144]    #water mass

def f(i):
    mw=mwater[i]
    h=Hw[i]
    I0=(1/12)*mb*H**2
    hcm= ((H/2)*mb+(h/2)*mw)/(mb+mw)
    I=(1/12)*(mb*H**2+mw*h**2)+mb*((H/2)-hcm)**2+mw*((h/2)-hcm)**2
    return I0/I


################ 18% ########
h=np.linspace(0.18,1,500)
w=f(0)
ww=np.array(w)
wmax=np.amax(ww)
wav18=w/wmax

plt.plot(h,wav18)
plt.show()

'''################# 25% #################
h=np.linspace(Hw[3],1,500)
w=f(h,mwater[3])
ww=list(w)
wmax=np.amax(ww)
wav25=w/wmax

################ 27.5% ########
h1=np.linspace(0.275,1,500)
w=f(h1,mwater[4])
ww=list(w)
wmax=np.amax(ww)
wav27=w/wmax


################ 18% ########
h2=np.linspace(0.18,1,500)
w=f(h2,mwater[0])
ww=list(w)
wmax=np.amax(ww)
wav18=w/wmax

plt.plot(h,wav25,)
plt.plot(h1,wav27)
plt.plot(h2,wav18)
plt.show()'''