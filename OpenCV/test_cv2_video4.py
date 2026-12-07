import cv2
import numpy as np
from matplotlib import pyplot as plt

cap = cv2.VideoCapture('testvideo_6.mp4')
 
#色碼是BGR，畫圖的時候座標是y,x但計算的時候是x,y
#顏色上下限、畫面長寬
# lower_liquid = np.array([0,0,0])
# upper_liquid = np.array([50,50,50])#rgb(88,86,86)
# lower_label = np.array([50,50,120]) #rgb(207,74,74)
# upper_label = np.array([112,112,255]) #rgb(209,82,82)

## HSV (360,100%,100%)->(179,255,255)
#hsv(32, 10%, 60%) white (low saturation)
#hsv(0, 9%, 26%) black (low value)

lower_liquid = np.array([0,0,0]) #hsv(203, 36%, 9%)
upper_liquid = np.array([179,179,65]) #hsv(40, 16%, 30%)
lower_label = np.array([170,110,66]) #hsv(353, 49%, 94%)
upper_label = np.array([180,255,255]) #hsv(356, 59%, 82%)

frame_width = int(cap.get(3))
frame_height = int(cap.get(4))
frame_fps = cap.get(5) #240

fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('testvideo_output_6.mp4', fourcc, frame_fps, (frame_width,frame_height))  

time_array =[]
label_1x_array =[]
label_2x_array =[]
label_1y_array =[]
label_2y_array =[]
CM_x_array = []
CM_y_array = []
Im_array = []

# LABEL_TRACKING_SUCCEED_fornextloop = False
LABEL_TRACKING_SUCCEED = False
LIQUID_TRACKING_SUCCEED = False

while(cap.isOpened()):
    ret, frame = cap.read()
    if ret==True:
        print(f'time:{cap.get(0)} ms')
        print(f'frame number:{cap.get(1)}')

        #篩液體、瓶身標記顏色
        #轉HSV再轉回BGR
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        frame_colored_liquid = cv2.inRange(frame, lower_liquid, upper_liquid)
        frame_colored_label = cv2.inRange(frame, lower_label, upper_label)
        contours_liquid, hierarchy_liquid = cv2.findContours(frame_colored_liquid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        contours_label, hierarchy_label = cv2.findContours(frame_colored_label, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        frame = cv2.cvtColor(frame, cv2.COLOR_HSV2BGR)
        
        #標記範圍內pixel
        number_label=0
        contours_label_CM=np.zeros(shape=(10, 2))
        
        #追蹤標記
        for contour_label in contours_label:
            area_label = cv2.contourArea(contour_label)
            # print(f'area_label: {area_label}')    
            if (area_label > 1000):
                
                for i in range(len(contour_label)):
                    if i>0 and i<len(contour_label-1):
                        frame = cv2.line(frame, (contour_label[i-1][0][0], contour_label[i-1][0][1]), (contour_label[i][0][0], contour_label[i][0][1]), (0,255,0), 2)
                    elif i == len(contour_label)-1:
                        frame = cv2.line(frame, (contour_label[i][0][0], contour_label[i][0][1]), (contour_label[0][0][0], contour_label[0][0][1]), (0,255,0), 2)
                W=0
                X=0
                Y=0
                for x in range(0, frame_width, 1):
                    for y in range(0, frame_height, 1):
                        if cv2.pointPolygonTest(contour_label, (x,y), False) >=0:
                            weight = 1
                            W+=weight
                            X+=weight*x
                            Y+=weight*y

                        else:
                            continue
                contour_label_CM = np.array([X/W, Y/W])
                frame[int(contour_label_CM[1]):int(contour_label_CM[1]+5),int(contour_label_CM[0]):int(contour_label_CM[0]+5)]=[0,255,0]
                
                contours_label_CM[number_label] = contour_label_CM
                number_label+=1
        
        #追蹤到的標記為二  
        if (number_label==2):
            contour_label_CM_1 = np.array([contours_label_CM[0,0],contours_label_CM[0,1]])
            contour_label_CM_2 = np.array([contours_label_CM[1,0],contours_label_CM[1,1]])
            LABEL_TRACKING_SUCCEED = True
            
            
            
        #追蹤液體
        area_liquids=0
        contour_liquid_CM=np.array([0,0])
        for contour_liquid in contours_liquid:
            area_liquid = cv2.contourArea(contour_liquid)
            # print(f'area_liquid: {area_liquid}')          
              
            if(area_liquid > 10000 and LABEL_TRACKING_SUCCEED):
                LIQUID_TRACKING_SUCCEED = True
                area_liquids += area_liquid
                
                for i in range(len(contour_liquid)):
                    if i>0 and i<len(contour_liquid-1):
                        frame = cv2.line(frame, (contour_liquid[i-1][0][0], contour_liquid[i-1][0][1]), (contour_liquid[i][0][0], contour_liquid[i][0][1]), (255,0,0), 2)
                    elif i == len(contour_liquid)-1:
                        frame = cv2.line(frame, (contour_liquid[i][0][0], contour_liquid[i][0][1]), (contour_liquid[0][0][0], contour_liquid[0][0][1]), (255,0,0), 2)
                    
                W=0
                X=0
                Y=0
                for x in range(0, frame_width, 1):
                    for y in range(0, frame_height, 1):
                        if cv2.pointPolygonTest(contour_liquid, (x,y), False) >=0:
                            
                            distance = np.linalg.norm(np.cross(contour_label_CM_2-contour_label_CM_1, contour_label_CM_1-[x,y]))/np.linalg.norm(contour_label_CM_2-contour_label_CM_1)
                            length = np.linalg.norm(contour_label_CM_2-contour_label_CM_1)
                            weight = distance/(4.5/20.5*length)
                            W+=weight
                            X+=weight*x
                            Y+=weight*y

                        else:
                            continue
                        
                contour_liquid_CM[0]+=X/W *area_liquid
                contour_liquid_CM[1]+=Y/W *area_liquid               

        #所有質心算好後再算慣量    
        if (LIQUID_TRACKING_SUCCEED):
            contour_liquid_CM=contour_liquid_CM/area_liquids    
            frame[int(contour_liquid_CM[1]):int(contour_liquid_CM[1]+5),int(contour_liquid_CM[0]):int(contour_liquid_CM[0]+5)]=[255,0,0]
            # print(f'area: {area_liquids}')
            print(f'center of mass: {contour_liquid_CM}')
            Ia=0
            Im=0        
            for contour_liquid in contours_liquid:        
                for x in range(0, frame_width, 1):
                    for y in range(0, frame_height, 1):
                        if cv2.pointPolygonTest(contour_liquid, (x,y), False) >=0:
                            
                            distance = np.linalg.norm(np.cross(contour_label_CM_2-contour_label_CM_1, contour_label_CM_1-[x,y]))/np.linalg.norm(contour_label_CM_2-contour_label_CM_1)
                            length = np.linalg.norm(contour_label_CM_2-contour_label_CM_1)
                            weight = distance/(4.5/20.5*length)
                                                        
                            Ia+=(x-contour_liquid_CM[0])**2+(y-contour_liquid_CM[1])**2 *weight
                            
            Im = Ia #Im += Ia/area_liquids * 127.2345 #8cm高: 127.2345g
            print(f'moment of inertia: {Im}') #should be 839.615
            
        if (LIQUID_TRACKING_SUCCEED):
            time_array.append(cap.get(0)) #ms
            label_1x_array.append(contour_label_CM_1[0]) #pixel
            label_2x_array.append(contour_label_CM_2[0]) #pixel
            label_1y_array.append(contour_label_CM_1[1]) #pixel
            label_2y_array.append(contour_label_CM_2[1]) #pixel 
            CM_x_array.append(contour_liquid_CM[0]) #pixel
            CM_y_array.append(contour_liquid_CM[1]) #pixel
            Im_array.append(Im) #pixel^4

                               
        cv2.imshow('frame', frame)
        out.write(frame)
        
        print('-----')
        
        LABEL_TRACKING_SUCCEED = False
        LIQUID_TRACKING_SUCCEED = False

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
    else:
        break
cap.release()
cv2.destroyAllWindows()

np.savetxt('testvideo_6_output.txt', (time_array, label_1x_array, label_2x_array, label_1y_array, label_2y_array, CM_x_array, CM_y_array, Im_array), fmt='%1.6f')

# plt.scatter(time_array,Im_array, s=5)
# plt.title('verification')
# plt.xlabel('Time (ms)')
# plt.ylabel('Moment of inertia (g-cm^2)')  
# plt.grid(color="k",linestyle="--",linewidth="0.5",alpha=0.4)
# plt.show()
# plt.close()



