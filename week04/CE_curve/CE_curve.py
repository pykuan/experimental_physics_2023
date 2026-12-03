import numpy as np
import matplotlib.pyplot as plt
from iminuit import Minuit
from iminuit.cost import LeastSquares

#data

ch1=np.mean(np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/xy_mode/ch1.txt"), axis=0)
ch2=np.mean(np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/xy_mode/ch2.txt"), axis=0)


plt.scatter(ch2, ch1, s=1 ,c='tab:blue')

plt.xlabel('')
plt.ylabel('')  
plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
plt.title(f'')


plt.legend()
plt.show()
plt.close()





#data??

# ch1: E to gnd
# ch2: C to gnd
# Vce = ch2-ch1
# Ic = (VCinput-ch2)/997Ω

# VCinput_array=np.array([0.55, 0.73, 1.35, 1.83, 2.50, 3.36, 8.13, 9.43, 10.52])

# for VCinput in VCinput_array:
    
#     ch1_0498=np.loadtxt(f"C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.498V/Collector{VCinput}V_ch1.txt")
#     ch2_0498=np.loadtxt(f"C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.498V/Collector{VCinput}V_ch2.txt")
#     Vce_0498=ch2_0498-ch1_0498
#     Ic_0498=(VCinput-ch2_0498)/997
#     plt.scatter(Vce_0498[1], Ic_0498[1], s=1 ,c='tab:blue')

# plt.xlabel('Vce ()')
# plt.ylabel('Ic ()')  
# plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
# plt.title(f'')

# plt.legend()
# plt.show()
# plt.close()

#simulation

time=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.498V/CE_base0.498V.txt")[:,0]
Vce_0498=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.498V/CE_base0.498V.txt")[:,1]
Ic_0498=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.498V/CE_base0.498V.txt")[:,2]
Vce_0754=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.754V/CE_base0.754V.txt")[:,1]
Ic_0754=np.loadtxt("C:/Users/user/Desktop/作業/大四/實驗物理二上/week03/CE_curve/CE_base0.754V/CE_base0.754V.txt")[:,2]


plt.scatter(Vce_0498, Ic_0498, s=1 ,c='tab:blue',label='base 0.498V')
plt.scatter(Vce_0498, Ic_0498, s=1 ,c='tab:orange',label='base 0.754V')

plt.xlabel('Vce ()')
plt.ylabel('Ic ()')  
plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
plt.title(f'')


plt.legend()
plt.show()
plt.close()



