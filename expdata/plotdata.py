import numpy as np
import matplotlib.pyplot as plt

def readdata_angle(folder,num,text):
    angle=np.loadtxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/{folder}/test/test_angle_{num}.txt')
    t0=angle[0][0]
    plt.scatter(angle[0]-t0, angle[1]-90, s=5, label=f'{text}')

def readdata_angvelocity(folder,num,text,mw):
    def ω_ω0(h,mw):
        H=17.6
        h=h*H
        mb=0.028
        I0=(1/12)*mb*H**2
        hcm=((H/2)*mb+(h/2)*mw)/(mb+mw)
        I=(1/12)*(mb*H**2+mw*h**2)+mb*((H/2)-hcm)**2+mw*((h/2)-hcm)**2
        return I0/I
    
    angvelocity=np.loadtxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/{folder}/test/test_angvelocity_{num}.txt')
    plt.scatter(angvelocity[2], angvelocity[1], s=5, label=f'{text}')
    plt.plot(angvelocity[2],ω_ω0(angvelocity[2],mw), linewidth=1)
    
    
def readdata_position(folder,num,text):    
    position=np.loadtxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/{folder}/test/test_position_{num}.txt')
    positionfit=np.loadtxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/{folder}/test/test_positionfit_{num}.txt')
    plt.scatter(position[0], position[1], s=5, label=f'{text}')
    plt.plot(positionfit[0], positionfit[1])



readdata_position('pwm8950/30degree/20_',0,'31.2394°, 20%')
readdata_position('pwm8950/30degree/22_',0, '37.2916°, 22%')
readdata_position('pwm8950/30degree/25.5_',0, '44.4271°, 25.5%')
plt.xlabel('x (cm)')
plt.ylabel('y (cm)')  
plt.grid(color='k',linestyle='--',linewidth='0.5',alpha=0.4)
plt.legend()
plt.show()
plt.close() 


readdata_angle('pwm8950/30degree/20_',0,'31.2394°, 20%')
readdata_angle('pwm8950/30degree/22_',0, '37.2916°, 22%')
readdata_angle('pwm8950/30degree/25.5_',0, '44.4271°, 25.5%')
plt.xlabel('Time (s)')
plt.ylabel('Angle (deg)')  
plt.grid(color='k',linestyle='--',linewidth='0.5',alpha=0.4)
plt.legend()
plt.show()
plt.close()  

#[0.083,0.095,0.11,0.135,0.144]
readdata_angvelocity('pwm8950/30degree/20_',0,'31.2394°, 20%',0.095)
readdata_angvelocity('pwm8950/30degree/22_',0, '37.2916°, 22%',0.11)
readdata_angvelocity('pwm8950/30degree/25.5_',0, '44.4271°, 25.5%',0.135)
plt.xlabel('h/H')
plt.ylabel('ω/ω0')  
plt.grid(color='k',linestyle='--',linewidth='0.5',alpha=0.4)
plt.legend()
plt.show()
plt.close()  


    

########### good data
#('PWM1000 15_',0,0)
#('PWM1000 15_',0,1)
#('PWM1000 15_',0,11)
    
# ('PWM8950 22_',30,0)
# ('PWM8950 22_',30,1)
# ('PWM8950 22_',30,2)
# ('PWM8950 22_',30,3)