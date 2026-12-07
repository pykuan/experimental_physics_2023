import matplotlib.pyplot as plt
import numpy as np
#from OuOb import pltSty2 as plt2
from iminuit import Minuit
from iminuit.cost import LeastSquares

#單位都是kg, m, s
#讀檔案
# file_x = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\1\\0109B_osc_ax01_pendulum_1cm.txt",mode = "r")
file_x = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\3\\0109B_osc_ax01_pendulum_3cm.txt",mode = "r")
# file_x = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\6\\0109B_osc_ax01_pendulum_6cm.txt",mode = "r")
# file_x = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\9\\0109B_osc_ax02_pendulum_9cm.txt",mode = "r")

file_y = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\3\\0109B_osc_ay01_pendulum_3cm.txt",mode = "r")
# file_y = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\6\\0109B_osc_ay01_pendulum_6cm.txt",mode = "r")
# file_y = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\單擺+彈簧\\9\\0109B_osc_ay02_pendulum_9cm.txt",mode = "r")


def filetxt(file):
    Datas = file.readlines()
    file.close()
    #str轉list with float
    for i in range(0,len(Datas),1):
        Datas[i] =Datas[i].split(", ")
        for j in range(len(Datas[i])):
            Datas[i][j] = float(Datas[i][j])
    mean = np.zeros(len(Datas[0]))
    for i in range(len(Datas[0])):
        for j in range(len(Datas)):
            mean[i] += Datas[j][i]
        mean[i] /= len(Datas)
    err = np.zeros(len(Datas[0]))
    for i in range(len(Datas[0])):
        for j in range(len(Datas)):
            err[i] += (Datas[j][i]-mean[i])**2
        err[i] = np.sqrt(err[i]/(len(Datas)-1))   
    return Datas, len(Datas), len(Datas[0]), mean, err

Datas_x, MeasureTimes, Datapoints, mean_x, err_x = filetxt(file_x) #資料, 各點測幾次, 幾個點, 平均, 標準差
Datas_y, MeasureTimes, Datapoints, mean_y, err_y = filetxt(file_y) 

time_max=10
time=np.linspace(0,time_max,Datapoints)
dt=time_max/Datapoints

accelation_axis_x=mean_x
accelation_axis_y=mean_y

plt.plot(time,accelation_axis_x,time,accelation_axis_y)
plt.show()
plt.close()

#理論部分
#(1) 以差分法解二維Euler-Lagrange equations
#方程式本身比較嚴謹，大小角度都能用，但沒有解析解只能用迴圈求近似
#不能拿來擬合
#好像不能直接乘decay

l=0.3 #彈簧在裝置上的初始長度
l0=0.105 #彈簧自己的原長
L=0.3 #擺長
x_init=0.01 #初始釋放位置

def Pendelum(time,k1,k2,m):

    tstep=Datapoints
    x=np.zeros(tstep)
    y=np.zeros(tstep)

    x[0]=x_init #初始釋放位置
    y[0]=L-np.sqrt(L**2-x[0]**2)
    
    x[1]=x[0]
    y[1]=y[0]

    vx=np.zeros(tstep)
    ax=np.zeros(tstep)
    vy=np.zeros(tstep)
    ay=np.zeros(tstep)    
    
    for n in range(2,tstep):
        l1=np.sqrt((l+x[n-1])**2+y[n-1]**2)
        l2=np.sqrt((l-x[n-1])**2+y[n-1]**2)
        F=( (k1/l1)*(l1-l0)*(l+x[n-1]) - (k2/l2)*(l2-l0)*(l-x[n-1]) )/m
        
        x[n]=(-F*dt**2+2*x[n-1]-x[n-2])
        y[n]=L-np.sqrt(L**2-x[n]**2)


        vx[n]=(x[n]-x[n-1])/dt
        vy[n]=(y[n]-y[n-1])/dt
    
    vx[0]=vx[2]
    vx[1]=vx[2]
    vy[0]=vy[2]
    vy[1]=vy[2]
    
    for n in range(3,tstep):
        ax[n]=(vx[n]-vx[n-1])/dt
        ay[n]=(vy[n]-vy[n-1])/dt
    ax[0]=ax[3]
    ax[1]=ax[3]
    ax[2]=ax[3]    
    ay[0]=ay[3]
    ay[1]=ay[3]    
    ay[2]=ay[3]
    
    return x,y,vx,vy,ax,ay

#(2) 解一維SHM方程式
#方程式本身不嚴謹，只適用小角度，但可以直接找解析解
#可以拿來擬合

def SHM(time, k1, k2, m, theta, damped_factor):
    A=x_init #初始釋放位置
    freq=np.sqrt((k1+k2)/m)
    Decay=np.exp(-damped_factor*time)
    
    x=A*np.cos(freq*time+theta)*Decay
    y=L-np.sqrt(L**2-x**2)
    vx=A*Decay*(-damped_factor*np.cos(freq*time)-freq*np.sin(freq*time))
    vy=-0.5*(L**2-x**2)**(-0.5)*(-2*x)*vx
    ax=A*Decay*( damped_factor**2*np.cos(freq*time+theta) + 2*damped_factor*freq*np.sin(freq*time+theta) - freq**2*np.cos(freq*time+theta) )
    ay=0.25*(L**2-x**2)**(-1.5)*(-2*x)*vx -0.5*(L**2-x**2)**(-0.5)*(-2)*vx -0.5*(L**2-x**2)**(-0.5)*(-2*x)*ax
    return x,y,vx,vy,ax,ay


#畫圖發現x都對得上，就不管y了
Pendelum_x,Pendelum_y,Pendelum_vx,Pendelum_vy,Pendelum_ax,Pendelum_ay=Pendelum(time,17.85,17.85,0.152)
SHM_x,SHM_y,SHM_vx,SHM_vy,SHM_ax,SHM_ay=SHM(time, 17.85, 17.85, 0.152, 0, 0)
#x_init=0.01, k1=17.85, k2=17.85, m=0.152, theta=0

plt.plot(time,Pendelum_x,label='Pendelum')
plt.plot(time,SHM_x,label='SHM')
plt.xlabel('Time (s)')
plt.ylabel('Position (m)')
plt.legend()
plt.show()
plt.close()

plt.plot(time,Pendelum_vx,label='Pendelum')
plt.plot(time,SHM_vx,label='SHM')
plt.xlabel('Time (s)')
plt.ylabel('Velocity (m/s)')
plt.legend()
plt.show()
plt.close()

plt.plot(time,Pendelum_ax,label='Pendelum')
plt.plot(time,SHM_ax,label='SHM')
plt.xlabel('Time (s)')
plt.ylabel('Acceleration (m/$s^2$)')
plt.legend()
plt.show()
plt.close()


#擬合部分
def SHM_fit_1D(time, x_init, k1, k2, m, theta, damped_factor,gravity_factor):
    A=x_init
    freq=np.sqrt((k1+k2)/m)
    Decay=np.exp(-damped_factor*time)
    ax=A*Decay*( damped_factor**2*np.cos(freq*time+theta) + 2*damped_factor*freq*np.sin(freq*time+theta) - freq**2*np.cos(freq*time+theta) )-gravity_factor
    return ax

err_=1

least_squares=LeastSquares(time,accelation_axis_x , err_, SHM_fit_1D)
m=Minuit(least_squares, x_init=0.03, k1=17.85, k2=17.85, m=0.152, theta=0, damped_factor=0, gravity_factor=0)
m.migrad()
m.hesse()
#plt.plot(time,SHM_fit_1D(time,*m.values),linewidth=1,color= 'k', label='Fit')
        
fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time) - m.nfit}"]
for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
    fit_info.append(f"{p1} = ${abs(v1):.4f}$")# \\pm {e1:.6f}$
#plt.legend(title="\n".join(fit_info))  

plt.plot(time, accelation_axis_x, label="Data", linewidth=1)#畫實驗資料點
plt.xlabel('Time (s)')
plt.ylabel('Acceleration (m/$s^2$)')
plt.grid()
plt.show()
plt.close()
