import numpy as np
import matplotlib.pyplot as plt
from iminuit import Minuit
from iminuit.cost import LeastSquares


V1=np.mean(np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/darington/darington_CH1.txt"), axis=0)
V2=np.mean(np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/darington/darington_CH2.txt"), axis=0)
time=np.arange(0, 5E-3, 5E-7)*10**3

plt.scatter(time,V1, s=0.1 ,c='tab:blue',label='Data: Input')
plt.scatter(time,V2, s=0.1 ,c='tab:orange',label='Data: Output')

plt.xlabel('Time (ms)')
plt.ylabel('Voltage (V)')  
plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
plt.title(f'Darington')


plt.legend()
plt.show()
plt.close()