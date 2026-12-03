import numpy as np
import matplotlib.pyplot as plt
from iminuit import Minuit
from iminuit.cost import LeastSquares


Vin=np.mean(np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_phase/CE_phase_CH1.txt"), axis=0)
Vout=np.mean(np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_phase/CE_phase_CH2.txt"), axis=0)
time=np.arange(0, 5E-3, 5E-7)*10**3

Vin_sim=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_phase/CE_phase_sim.txt")[:,2]
Vout_sim=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_phase/CE_phase_sim.txt")[:,1]
time_sim=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_phase/CE_phase_sim.txt")[:,0]*10**3

plt.scatter(time,Vin, s=0.1 ,c='tab:orange',label='Data: Input')
plt.scatter(time,Vout, s=0.1 ,c='tab:blue',label='Data: Output')
plt.plot(time_sim,Vin_sim,color='tab:orange', linewidth=1 ,label='Simulation: Input')
plt.plot(time_sim,Vout_sim, color='tab:blue',linewidth=1, label='Simulation: Output')


plt.xlabel('Time (ms)')
plt.ylabel('Voltage (V)')  
plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
plt.title(f'CE Amplifier with AC Input')




def waveform(time, A, φ, offset):
    T=1 #ms
    ω=2*np.pi/T
    V=A*np.sin(ω*time+φ) +offset
    return V

print(f'Simulation:')
#input simulation
err=0.01   
least_squares=LeastSquares(time_sim, Vin_sim, err, waveform)
m=Minuit(least_squares, A=1, φ=3.091461, offset=0)
m.migrad()
m.hesse()
#  plt.plot(time_sim, waveform(time_sim,*m.values),linewidth=1,color= 'k', label='Fit: Input')
# print('input:')
# fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time_sim) - m.nfit}"]
# for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
#     print(f"{p1} = {abs(v1):.6f}")
       
#output simulation
err=0.01   
least_squares=LeastSquares(time_sim, Vout_sim, err, waveform)
m=Minuit(least_squares, A=1, φ=0.295078, offset=0)
m.migrad()
m.hesse()
#  plt.plot(time_sim, waveform(time_sim,*m.values),linewidth=1,color= 'k', label='Fit: Output')
# print('output:')
# fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time_sim) - m.nfit}"]
# for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
#     print(f"{p1} = {abs(v1):.6f}")

#according to printed data (I commented it):
voltage_gain=0.861783/0.131952
phase_difference=3.103679-0.114723
print(f'Voltage gain = {voltage_gain}')
print(f'Phase difference = {phase_difference/np.pi}π')

print(f'---------------')
print(f'Experiment:')
#input data
err=0.01   
least_squares=LeastSquares(time, Vin, err, waveform)
m=Minuit(least_squares, A=1, φ=0, offset=0)
m.migrad()
m.hesse()
# plt.plot(time, waveform(time,*m.values),linewidth=1,color= 'k', label='Fit: Input')
# print('input:')
# fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time) - m.nfit}"]
# for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
#     print(f"{p1} = {abs(v1):.6f}")
       
#output data
err=0.01   
least_squares=LeastSquares(time, Vout, err, waveform)
m=Minuit(least_squares, A=1, φ=0, offset=0)
m.migrad()
m.hesse()
# plt.plot(time, waveform(time,*m.values),linewidth=1,color= 'tab:blue', label='Fit: Output')
# print('output:')
# fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(time) - m.nfit}"]
# for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
#     print(f"{p1} = {abs(v1):.6f}")

#according to printed data (I commented it):
voltage_gain=0.089461/0.014127
phase_difference=3.091461-0.295078
print(f'Voltage gain = {voltage_gain}')
print(f'Phase difference = {phase_difference/np.pi}π')

print(f'---------------')
print(f'Error (%):')
print(f'Voltage gain = {(6.531034012368133-6.332625468960146)/6.531034012368133*100} %')
print(f'Phase difference = {(0.9514142441683583-0.890116354456287)/0.9514142441683583*100} %')

plt.legend()
plt.show()
plt.close()