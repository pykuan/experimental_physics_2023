import numpy as np
import matplotlib.pyplot as plt
from iminuit import Minuit
from iminuit.cost import LeastSquares
import glob, os

class Data:
    def __init__(self, path):
        self.path = path
        self.data = np.loadtxt(path)
        self.time_array=[]
        self.time_array_forang=[]
        self.label_1x_array=[]
        self.label_2x_array=[]
        self.label_1y_array=[]
        self.label_2y_array=[]
        self.CM_x_array=[]
        self.CM_y_array=[]
        self.θ_array = []
        self.ω_array = []
        self.h_array_forang = []
        
        self.θ0_proj = 0
        self.v0_proj = 0
        self.debug = 0

        
    def readdata(self):        
        self.time_array = self.data[0] /1000 #s
        self.time_array_forang = self.data[0] /1000 #s
        self.label_1x_array = self.data[1]
        self.label_2x_array = self.data[2]
        self.label_1y_array = self.data[3]
        self.label_2y_array = self.data[4]
        self.CM_x_array = self.data[5]
        self.CM_y_array = self.data[6]
        self.h_array_forang = self.data[8]
        
###### transformation: pixel to cm, y axis goes from up to down in opencv frame
        ρ = 1 #density of liquid g/cm^3
        l_true = 17.6 #cm
        ratio=np.zeros(self.data[1].size)
        
        for i in range(0, self.data[1].size):
            l_pixel = np.sqrt((self.label_1x_array[i]-self.label_2x_array[i])**2 + (self.label_1y_array[i]-self.label_2y_array[i])**2)
            ratio[i] = l_true/l_pixel
        
            self.label_1x_array[i] = self.label_1x_array[i] *ratio[i]
            self.label_2x_array[i] = self.label_2x_array[i] *ratio[i]
            self.label_1y_array[i] = -self.label_1y_array[i] *ratio[i]
            self.label_2y_array[i] = -self.label_2y_array[i] *ratio[i]
            self.CM_x_array[i] = self.CM_x_array[i] *ratio[i]
            self.CM_y_array[i] = -self.CM_y_array[i] *ratio[i]
            self.h_array_forang[i] = self.h_array_forang[i] *ratio[i]
            
                    
###### angle and angular momentum
        self.θ_array = np.zeros(self.data[1].size) #rad
        self.time_array_forang = self.time_array_forang[1:self.time_array_forang.size] 
        self.h_array_forang = self.h_array_forang[1:self.h_array_forang.size]
        
        self.ω_array = np.zeros(self.data[1].size-1) #rad/s

        for i in range(0, self.data[1].size):
            
            
            label_1_current = np.array([self.label_1x_array[i], self.label_1y_array[i]])
            label_1_previous = np.array([self.label_1x_array[i-1], self.label_1y_array[i-1]])
            label_2_current = np.array([self.label_2x_array[i], self.label_2y_array[i]])
            label_2_previous = np.array([self.label_2x_array[i-1], self.label_2y_array[i-1]])
            CM_current = np.array([self.CM_x_array[i], self.CM_y_array[i]])
            CM_previous = np.array([self.CM_x_array[i-1], self.CM_y_array[i-1]])
            time = self.time_array[i]-self.time_array[i-1]
            
            r_current = label_1_current-label_2_current
            θ_current = np.arctan2(r_current[1],r_current[0]) *180/np.pi           
            r_previous = label_1_previous-label_2_previous
            θ_previous = np.arctan2(r_previous[1],r_previous[0]) *180/np.pi        
            ω = (θ_current-θ_previous)/time
            self.θ_array[i] = θ_current
            self.ω_array[i-1] = ω
            
        n=7
        for i in range(0, self.ω_array.size-n):
            ω = np.mean([self.ω_array[i], self.ω_array[i+1], self.ω_array[i+2], self.ω_array[i+3], self.ω_array[i+4], self.ω_array[i+5],  self.ω_array[i+6],  self.ω_array[i+7]])
            self.ω_array[i] = ω
        self.ω_array=self.ω_array[0:-n]
        self.time_array_forang=self.time_array_forang[0:-n]
        self.h_array_forang=self.h_array_forang[0:-n]

######eliminate outlier      
        outlier = []
        for i in range(0, self.ω_array.size):
            if (self.ω_array[i]<-1000 or self.ω_array[i]>1000):
                outlier.append(i)
        self.ω_array=np.delete(self.ω_array, outlier)
        self.time_array_forang=np.delete(self.time_array_forang,outlier)
        self.h_array_forang=np.delete(self.h_array_forang,outlier)
            
        vx0 = (self.CM_x_array[1]-self.CM_x_array[0])/(self.time_array[1]-self.time_array[0])
        vy0 = (self.CM_y_array[1]-self.CM_y_array[0])/(self.time_array[1]-self.time_array[0])
        self.θ0_proj = np.arctan2(vy0,vx0)
        self.v0_proj = np.sqrt(vx0**2+vy0**2)

###slicing to correct initial angle
        # self.time_array=self.time_array[10:]
        # self.θ_array=self.θ_array[10:]
        # self.label_1x_array=self.label_1x_array[10:]
        # self.label_2x_array=self.label_2x_array[10:]
        # self.label_1y_array=self.label_1y_array[10:]
        # self.label_2y_array=self.label_2y_array[10:]
        # self.CM_x_array=self.CM_x_array[10:]
        # self.CM_y_array=self.CM_y_array[10:]
        # self.ω_array=self.ω_array[10:]
        # self.time_array_forang=self.time_array_forang[10:]
        # self.h_array_forang=self.h_array_forang[10:]
        
        print(f'初始角度：{self.θ_array[0]}')
        



           
def rotation(θ):
    return np.array(( (np.cos(θ),-np.sin(θ)), (np.sin(θ),np.cos(θ)) ))
        


def test_angle(data, i):
    plt.scatter(data.time_array, data.θ_array, s=5, c='tab:blue', label=f'{i}')
    plt.title(f'')
    plt.xlabel('Time (s)')
    plt.ylabel('Angle (deg)')  
    plt.title(f'angle:{i}')
    plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
    plt.legend()
    plt.show()
    plt.close()
    np.savetxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/pwm8950/30degree/20_/test/test_angle_{i}.txt', (data.time_array, data.θ_array), fmt='%1.6f')

    


def test_angvelocity(data, i):
    # plt.scatter(data.time_array_forang/data.time_array_forang[-1], data.hcm_array_forang/data.hcm_array_forang[0], s=10, label=f'{i}')
    plt.scatter(data.h_array_forang/17.6, data.ω_array/data.ω_array[0], s=10, label=f'{i}')
    plt.title(f'')
    plt.xlabel('h/H')
    plt.ylabel('ω/ω0')  
    plt.title(f'angular velocity:{i}')
    plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
    plt.legend()
    plt.show()
    plt.close()
    np.savetxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/pwm8950/30degree/20_/test/test_angvelocity_{i}.txt', (data.time_array_forang/data.time_array_forang[-1], data.ω_array/data.ω_array[0], data.h_array_forang/17.6), fmt='%1.6f')



def position(data1, i):
    data1.label_1x_array=data1.label_1x_array-data1.CM_x_array[0]
    data1.label_2x_array=data1.label_2x_array-data1.CM_x_array[0]
    data1.label_1y_array=data1.label_1y_array-data1.CM_y_array[0]
    data1.label_2y_array=data1.label_2y_array-data1.CM_y_array[0]
    data1.CM_x_array=data1.CM_x_array-data1.CM_x_array[0]
    data1.CM_y_array=data1.CM_y_array-data1.CM_y_array[0]
    

    plt.scatter(data1.label_1x_array, data1.label_1y_array , s=30, c='tab:green', marker='o', label='top')
    plt.scatter(data1.label_2x_array, data1.label_2y_array, s=30, c='tab:red', marker='o', label='bottom')
    plt.scatter(data1.CM_x_array, data1.CM_y_array, s=30, marker='o', facecolors='none', edgecolors='k', label='CM')
    
    def FIT(x,θ0,v0):
        y=x*np.tan(θ0)-980*x**2/(2*v0**2*np.cos(θ0)**2)
        return y
    
    err=0.01  
    least_squares=LeastSquares(data1.CM_x_array[0:-10], data1.CM_y_array[0:-10], err, FIT)
    m=Minuit(least_squares,θ0=0.7, v0=100)
    m.migrad()
    m.hesse()
    xfit=np.linspace(0, data1.CM_x_array[-10], 100)
    plt.plot(xfit,FIT(xfit,*m.values),linewidth=1,color= 'k', label='Fit')
    
    fit_info = [f"$\\chi^2$ / $n_\\mathrm{{dof}}$ = {m.fval:.1f} / {len(data1.CM_x_array) - m.nfit}"]
    for p1, v1, e1 in zip(m.parameters, m.values, m.errors):
        fit_info.append(f"{p1} = ${abs(v1):.4f}$")
    
    plt.title(f'trajectory:{i} (camera frame)')
    plt.xlabel('x (cm)')
    plt.ylabel('y (cm)')  
    plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
    plt.legend(title="\n".join(fit_info))
    plt.show()
    plt.close()   
    np.savetxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/pwm8950/30degree/20_/test/test_position_{i}.txt', (data1.CM_x_array, data1.CM_y_array), fmt='%1.6f')
    np.savetxt(f'C:/Users/user/Desktop/作業/大四/實驗物理二上/expdata/改DEGREE/pwm8950/30degree/20_/test/test_positionfit_{i}.txt', (xfit,FIT(xfit,*m.values)), fmt='%1.6f')




os.chdir('改DEGREE/pwm8950/30degree/20_')
files = glob.glob('*.txt')
for i in range(0,len(files)):#len(files)
    data0=Data(files[i])
    data0.readdata()
    position(data0, i)
    test_angle(data0, i)
    test_angvelocity(data0, i)


