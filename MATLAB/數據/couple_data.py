import matplotlib.pyplot as plt
import numpy as np
#from OuOb import pltSty2 as plt2
from iminuit import Minuit
from iminuit.cost import LeastSquares

#單位都是kg, m, s
#畫數據部分

#耦合震盪(一個固定A，一個有位移B)，3cm
# file_xa = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\耦合震盪(一個固定A，一個有位移B)\\3cm\\x\\0108Acouple_osc_ax_fasten.txt",mode = "r")
# file_xb = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\耦合震盪(一個固定A，一個有位移B)\\3cm\\x\\0108Bcouple_osc_ax_fasten.txt",mode = "r")

#耦合震盪(一個固定A，一個有位移B)，6cm
# file_xa = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\耦合震盪(一個固定A，一個有位移B)\\6cm\\x\\0108Acouple_osc_ax02_fasten_6cm.txt",mode = "r")
# file_xb = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\耦合震盪(一個固定A，一個有位移B)\\6cm\\x\\0108Bcouple_osc_ax02_fasten_6cm.txt",mode = "r")

#耦合震盪(AB同伸長量)，4cm_4cm
file_xa = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\耦合震盪(AB同伸長量)\\4cm_4cm\\Ax\\0109Acouple_osc_ax_in_phase_4cm_4cm.txt",mode = "r")
file_xb = open("C:\\Users\\user\\Desktop\\作業\\大三\\實驗物理\\1111_Week12_Group05_Preview\\code\\數據\\耦合震盪(AB同伸長量)\\4cm_4cm\\Bx\\0109Bcouple_osc_ax_in_phase_4cm_4cm.txt",mode = "r")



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

Datas_xa, MeasureTimes, Datapoints, mean_xa, err_xa = filetxt(file_xa) #資料, 各點測幾次, 幾個點, 平均, 標準差
Datas_xb, MeasureTimes, Datapoints, mean_xb, err_xb = filetxt(file_xb) 

time_max=10
time=np.linspace(0,time_max,Datapoints)
dt=time_max/Datapoints

accelation_axis_xa=mean_xa
accelation_axis_xb=mean_xb

plt.plot(time,accelation_axis_xa,time,accelation_axis_xb)
plt.show()
plt.close()

#理論部分

def Couple_xa(time,k,k12, m1, m2, A, B,C, theta, damped_factor, gravity_factor):
    
    freqa=( (k+k12)*(m1+m2)+np.sqrt( (-(k+k12)*(m1+m2))**2-4*m1*m2*((k+k12)**2-k12**2) ) )/(2*m1*m2)
    freqb=( (k+k12)*(m1+m2)-np.sqrt( (-(k+k12)*(m1+m2))**2-4*m1*m2*((k+k12)**2-k12**2) ) )/(2*m1*m2)
        
    Decay=np.exp(-damped_factor*time)
    
    a1=damped_factor*A*freqa*2*np.sin(freqa*time+theta)
    a2=damped_factor*B*freqb*2*np.sin(freqb*time+theta)
    a3=(damped_factor**2*A-A*freqa**2)*np.cos(freqa*time+theta)
    a4=(damped_factor**2*B-B*freqb**2)*np.cos(freqb*time+theta)
    
    accelation_axis_xa_the=(a1+a2+a3+a4-damped_factor*C)*Decay
    
    return accelation_axis_xa_the

def Couple_xb(time,k,k12, m1, m2, A, B,C, theta, damped_factor, gravity_factor):
    
    freqa=( (k+k12)*(m1+m2)+np.sqrt( (-(k+k12)*(m1+m2))**2-4*m1*m2*((k+k12)**2-k12**2) ) )/(2*m1*m2)
    freqb=( (k+k12)*(m1+m2)-np.sqrt( (-(k+k12)*(m1+m2))**2-4*m1*m2*((k+k12)**2-k12**2) ) )/(2*m1*m2)
        
    Decay=np.exp(-damped_factor*time)
    
    a1=damped_factor*A*freqa*2*np.sin(freqa*time+theta)
    a2=damped_factor*B*freqb*2*np.sin(freqb*time+theta)
    a3=(damped_factor**2*A-A*freqa**2)*np.cos(freqa*time+theta)
    a4=(damped_factor**2*B-B*freqb**2)*np.cos(freqb*time+theta)
    
    accelation_axis_xb_the=(a1-a2+a3-a4-damped_factor*C)*Decay
    
    return accelation_axis_xb_the


Couple_xa_a=Couple_xa(time,10,5, 0.2,0.2, 0,-0.04,0, 0,0.1,0)
Couple_xb_a=Couple_xb(time,10,5, 0.2,0.2, 0,-0.04,0, 0,0.1,0)
plt.plot(time,Couple_xa_a,time,Couple_xb_a,linewidth=1)
plt.show()
plt.close()

# 擬合部分
err_=1

least_squares=LeastSquares(time, accelation_axis_xa, err_, Couple_xa)
m=Minuit(least_squares,k=10,k12=10,m1=0.2,m2=0.2,A=0, B=-0.04, C=0, theta=0.1, damped_factor=0.3, gravity_factor=0)
m.migrad()
m.hesse()
plt.plot(time,Couple_xa(time,*m.values),linewidth=1,color= 'k', label='Fit')
        
fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time) - m.nfit}"]
for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
    fit_info.append(f"{p1} = ${abs(v1):.10f}$")# \\pm {e1:.6f}$
plt.legend(title="\n".join(fit_info))  

plt.plot(time, accelation_axis_xa, label="Data", linewidth=1)#畫實驗資料點
plt.show()
plt.close()


least_squares=LeastSquares(time, accelation_axis_xb, err_, Couple_xb)
m=Minuit(least_squares,k=10,k12=10,m1=0.2,m2=0.2,A=0, B=-0.04, C=0, theta=0.1, damped_factor=0.3, gravity_factor=0)
m.migrad()
m.hesse()
plt.plot(time,Couple_xb(time,*m.values),linewidth=1,color= 'k', label='Fit')
        
fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time) - m.nfit}"]
for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
    fit_info.append(f"{p1} = ${abs(v1):.10f}$")# \\pm {e1:.6f}$
plt.legend(title="\n".join(fit_info))  

plt.plot(time, accelation_axis_xb, label="Data", linewidth=1)#畫實驗資料點
plt.show()
plt.close()