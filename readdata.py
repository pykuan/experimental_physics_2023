import numpy as np
import matplotlib.pyplot as plt
from iminuit import Minuit
from iminuit.cost import LeastSquares

class Data:
    def __init__(self, path):
        self.path = path
        self.data = np.loadtxt(path)
        self.time_array=[]
        self.label_1x_array=[]
        self.label_2x_array=[]
        self.label_1y_array=[]
        self.label_2y_array=[]
        self.CM_x_array=[]
        self.CM_y_array=[]
        self.Im_array=[]
        self.θ_array = []
        self.ω_array = []
        self.debug = 0

        
    def readdata(self):        
        self.time_array = self.data[0] /1000 #s
        self.label_1x_array = self.data[1]
        self.label_2x_array = self.data[2]
        self.label_1y_array = self.data[3]
        self.label_2y_array = self.data[4]
        self.CM_x_array = self.data[5]
        self.CM_y_array = self.data[6]
        self.Im_array = self.data[7] 
        # self.volume_array = self.data[8]
        
        #transformation: pixel to cm, y axis goes from up to down in opencv frame
        ρ = 1 #density of liquid g/cm^3
        l_true = 20.5 #cm
        D_true = 4.5 #cm
        l_pixel = np.mean (np.sqrt((self.label_1x_array-self.label_2x_array)**2 + (self.label_1y_array-self.label_2y_array)**2))
        ratio = l_true/l_pixel

        self.label_1x_array = self.label_1x_array *ratio
        self.label_2x_array = self.label_2x_array *ratio
        self.label_1y_array = -self.label_1y_array *ratio
        self.label_2y_array = -self.label_2y_array *ratio
        self.CM_x_array = self.CM_x_array *ratio
        self.CM_y_array = -self.CM_y_array *ratio        
        self.Im_array = self.Im_array *ratio**4 *D_true *ρ      
        # self.volume_array = np.ones(self.volume_array.size)*self.volume_array[0] *ratio *D_true *ρ
        
        self.debug = np.sqrt((self.label_1x_array-self.label_2x_array)**2+(self.label_1y_array-self.label_2y_array)**2)
                
        self.θ_array = np.zeros(self.data[1].size) #rad
        self.ω_array = np.zeros(self.data[1].size-1) #rad/s

        for i in range(0, self.data[1].size):
            label_1_current = np.array([self.label_1x_array[i], self.label_1y_array[i]])
            label_1_previous = np.array([self.label_1x_array[i-1], self.label_1y_array[i-1]])
            label_2_current = np.array([self.label_2x_array[i], self.label_2y_array[i]])
            label_2_previous = np.array([self.label_2x_array[i-1], self.label_2y_array[i-1]])
            CM_current = np.array([self.CM_x_array[i], self.CM_y_array[i]])
            CM_previous = np.array([self.CM_x_array[i-1], self.CM_y_array[i-1]])
            time = self.time_array[i]-self.time_array[i-1]
            
            r = label_1_current-label_2_current
            θ = np.arctan2(r[1],r[0]) *180/np.pi            
            ω = θ/time
            self.θ_array[i] = θ
            self.ω_array[i-1] = ω
            
def rotation(θ):
    return np.array(( (np.cos(θ),-np.sin(θ)), (np.sin(θ),np.cos(θ)) ))
        
# data4=Data('testvideo_4_output.txt')
# data5=Data('testvideo_5_output.txt')
# data6=Data('testvideo_6_output.txt')
data7=Data('testvideo_7_output.txt')
data8=Data('testvideo_8_output.txt')
# data4.readdata()
# data5.readdata()
# data6.readdata()
data7.readdata()
data8.readdata()

# #test for video4,5,6
r60=rotation(np.pi/3)
CM_7_true=np.array([-0.3632, 4.3387])
CM_7_true=np.matmul(r60,CM_7_true) 
plt.scatter(np.mean(data7.label_1x_array-data7.label_2x_array), np.mean(data7.label_1y_array-data7.label_2y_array) , s=30, c='tab:blue', marker='o', label='top')
plt.scatter(np.mean(data7.label_2x_array-data7.label_2x_array), np.mean(data7.label_2y_array-data7.label_2y_array), s=30, c='k', marker='o', label='bottom (origin)')
plt.scatter(np.mean(data7.CM_x_array-data7.label_2x_array), np.mean(data7.CM_y_array-data7.label_2y_array), s=30, marker='o', facecolors='none', edgecolors='tab:blue', label='θ=60°, CM by tracking')
plt.scatter(CM_7_true[0], CM_7_true[1], s=30, marker='x', c='tab:blue', label='θ=60°, CM by calculation')
plt.plot([CM_7_true[0],np.mean(data7.CM_x_array-data7.label_2x_array)] ,[ CM_7_true[1], np.mean(data7.CM_y_array-data7.label_2y_array)] ,color='tab:blue',linestyle="--",linewidth=1)

plt.scatter(np.mean(data8.label_1x_array-data8.label_2x_array), np.mean(data8.label_1y_array-data8.label_2y_array), s=30, c='tab:orange', marker='o')
plt.scatter(np.mean(data8.label_2x_array-data8.label_2x_array), np.mean(data8.label_2y_array-data8.label_2y_array), s=30, c='k', marker='o')
plt.scatter(np.mean(data8.CM_x_array-data8.label_2x_array), np.mean(data8.CM_y_array-data8.label_2y_array), s=30, marker='o', facecolors='none', edgecolors='tab:orange', label='θ=0°, CM by tracking')
plt.scatter(0, 3.5, s=30, marker='x', c='tab:orange', label='θ=0°, CM by calculation')
plt.plot([0,np.mean(data8.CM_x_array-data8.label_2x_array)] ,[3.5, np.mean(data8.CM_y_array-data8.label_2y_array)] ,color='tab:orange',linestyle="--",linewidth=1)

plt.axis([-21,1,-1,21])
plt.title(f'')
plt.xlabel('x (cm)')
plt.ylabel('y (cm)')  
plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
plt.legend()
plt.show()
plt.close()  

# #test for video5,6:angle
# plt.scatter(data7.time_array, data7.θ_array-90*np.ones(data7.θ_array.size), s=5, c='tab:blue', label='θ=60°')
# plt.scatter(data8.time_array, data8.θ_array-90*np.ones(data8.θ_array.size), s=5, c='tab:orange', label='θ=0°')
# plt.title(f'')
# plt.xlabel('Time (s)')
# plt.ylabel('Angle (deg)')  
# plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
# plt.legend()
# plt.show()
# plt.close()

# test for video7, 8: moment of inertia
# Im_8_true = np.ones(data8.Im_array.size)*595.501
# Im_7_true = np.ones(data7.Im_array.size)*1094.51
# plt.scatter(data8.time_array, data8.Im_array, s=5, c='tab:blue', label='static at 0 degree')
# plt.plot(data8.time_array, Im_8_true, linewidth=1, c='tab:blue')
# plt.scatter(data7.time_array, data7.Im_array, s=5, c='tab:orange', label='static at 30 degree')
# plt.plot(data7.time_array, Im_7_true, linewidth=1, c='tab:orange')

# plt.plot()
# plt.title(f'')
# plt.xlabel('Time (s)')
# plt.ylabel('Moment of inertia (cm^2-g)')
# plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
# plt.legend()
# plt.show()
# plt.close()      
