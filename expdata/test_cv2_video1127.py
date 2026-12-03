import cv2
import numpy as np
from matplotlib import pyplot as plt
from multiprocessing import Process, Pool
import glob, os

def run(file):
    
    cap = cv2.VideoCapture(file)
    
    #色碼是BGR，畫圖的時候座標是y,x但計算的時候是x,y
    #顏色上下限、畫面長寬


    lower_liquid = np.array([0,0,0])
    upper_liquid = np.array([179,255,65]) 
    lower_label_1 = np.array([80,30,75])#green40-60 #blue80-100
    upper_label_1 = np.array([100,255,255])
    lower_label_2_p = np.array([160,50,75]) #purple
    upper_label_2_p = np.array([180,255,255])
    lower_label_2_r = np.array([0,50,75]) #red
    upper_label_2_r = np.array([5,255,255])


    frame_width = int(cap.get(3))
    frame_height = int(cap.get(4))
    frame_fps = cap.get(5)
    print(f'size: {frame_width}*{frame_height}')

    file=file.replace('.MOV', '')
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    # out = cv2.VideoWriter(f'改DEGREE/pwm8800/15degree/27.5_/{file}_output.MOV', fourcc, frame_fps, (frame_width,frame_height))  

    time_array =[]
    label_1x_array =[]
    label_2x_array =[]
    label_1y_array =[]
    label_2y_array =[]
    CM_x_array = []
    CM_y_array = []
    Im_array = []
    h_array = []

    LABEL_1_TRACKING_SUCCEED = False
    LABEL_2_TRACKING_SUCCEED = False
    LABEL_TRACKING_SUCCEED = False
    LIQUID_TRACKING_SUCCEED = False

    while(cap.isOpened()):
        ret, frame = cap.read()
        if ret==True:
            print(f'time:{cap.get(0)} ms')
            print(f'frame number:{cap.get(1)}')
        

            #篩液體、瓶身標記顏色
            #轉HSV再轉回BGR
            frame = frame[400:400+450,690:690+580] #[400:400+500,740:740+630]
          
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            frame_colored_liquid = cv2.inRange(frame, lower_liquid, upper_liquid)
            frame_colored_label_1 = cv2.inRange(frame, lower_label_1, upper_label_1)
            frame_colored_label_2_p = cv2.inRange(frame, lower_label_2_p, upper_label_2_p)
            frame_colored_label_2_r = cv2.inRange(frame, lower_label_2_r, upper_label_2_r)
            frame_colored_label_2=frame_colored_label_2_p+frame_colored_label_2_r
            
            kernel = cv2.getStructuringElement(cv2.MORPH_RECT, (10,10))
            frame_colored_liquid = cv2.dilate(frame_colored_liquid, kernel)
            frame_colored_liquid = cv2.erode(frame_colored_liquid, kernel)
            # 
            frame_colored_label_1 = cv2.dilate(frame_colored_label_1, kernel)
            frame_colored_label_1 = cv2.erode(frame_colored_label_1, kernel)
            # 
            frame_colored_label_2 = cv2.dilate(frame_colored_label_2, kernel)
            frame_colored_label_2 = cv2.erode(frame_colored_label_2, kernel)
            
            contours_liquid, hierarchy_liquid = cv2.findContours(frame_colored_liquid, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            contours_label_1, hierarchy_label_1 = cv2.findContours(frame_colored_label_1, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            contours_label_2, hierarchy_label_2 = cv2.findContours(frame_colored_label_2, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            frame = cv2.cvtColor(frame, cv2.COLOR_HSV2BGR)
            
            #標記範圍內pixel
            number_label_1=0
            number_label_2=0
            contours_label_CM_1=np.zeros(shape=(100, 2))
            contours_label_CM_2=np.zeros(shape=(100, 2))
            
            #追蹤標記
            for contour_label_1 in contours_label_1:
                area_label = cv2.contourArea(contour_label_1)
                # print(f'top, area_label: {area_label}')    
                if (area_label > 10):
                    
                    for i in range(len(contour_label_1)):
                        if i>0 and i<len(contour_label_1-1):
                            frame = cv2.line(frame, (contour_label_1[i-1][0][0], contour_label_1[i-1][0][1]), (contour_label_1[i][0][0], contour_label_1[i][0][1]), (0,255,0), 1)
                        elif i == len(contour_label_1)-1:
                            frame = cv2.line(frame, (contour_label_1[i][0][0], contour_label_1[i][0][1]), (contour_label_1[0][0][0], contour_label_1[0][0][1]), (0,255,0), 1)
                    W=0
                    X=0
                    Y=0
                    for x in range(0, frame_width, 1):
                        for y in range(0, frame_height, 1):
                            if cv2.pointPolygonTest(contour_label_1, (x,y), False) >=0:
                                weight = 1
                                W+=weight
                                X+=weight*x
                                Y+=weight*y

                            else:
                                continue
                    contour_label_CM_1 = np.array([X/W, Y/W])
                    frame[int(contour_label_CM_1[1]):int(contour_label_CM_1[1]+5),int(contour_label_CM_1[0]):int(contour_label_CM_1[0]+5)]=[0,255,0]
                    
                    contours_label_CM_1[number_label_1] = contour_label_CM_1
                    LABEL_1_TRACKING_SUCCEED = True
                    number_label_1+=1 
                    
            for contour_label_2 in contours_label_2:
                area_label = cv2.contourArea(contour_label_2)
                # print(f'bottom, area_label: {area_label}')    
                if (area_label > 100):
                    
                    for i in range(len(contour_label_2)):
                        if i>0 and i<len(contour_label_2-1):
                            frame = cv2.line(frame, (contour_label_2[i-1][0][0], contour_label_2[i-1][0][1]), (contour_label_2[i][0][0], contour_label_2[i][0][1]), (0,255,0), 1)
                        elif i == len(contour_label_2)-1:
                            frame = cv2.line(frame, (contour_label_2[i][0][0], contour_label_2[i][0][1]), (contour_label_2[0][0][0], contour_label_2[0][0][1]), (0,255,0), 1)
                    W=0
                    X=0
                    Y=0
                    for x in range(0, frame_width, 1):
                        for y in range(0, frame_height, 1):
                            if cv2.pointPolygonTest(contour_label_2, (x,y), False) >=0:
                                weight = 1
                                W+=weight
                                X+=weight*x
                                Y+=weight*y

                            else:
                                continue
                    contour_label_CM_2 = np.array([X/W, Y/W])
                    frame[int(contour_label_CM_2[1]):int(contour_label_CM_2[1]+5),int(contour_label_CM_2[0]):int(contour_label_CM_2[0]+5)]=[0,255,0]
                    
                    contours_label_CM_2[number_label_2] = contour_label_CM_2
                    LABEL_2_TRACKING_SUCCEED = True  
                    number_label_2+=1 
                    
                        
            #頭尾都追蹤到  
            print(f'number of label: {number_label_1}, {number_label_2}')
            if (LABEL_1_TRACKING_SUCCEED and LABEL_2_TRACKING_SUCCEED and number_label_1==1 and number_label_2==1):
                contour_label_CM_1 = np.array([contours_label_CM_1[0,0],contours_label_CM_1[0,1]])
                contour_label_CM_2 = np.array([contours_label_CM_2[0,0],contours_label_CM_2[0,1]])
                LABEL_TRACKING_SUCCEED = True
            
            #追蹤液體
            area_liquids=0
            contour_liquid_CM=np.array([0,0])
            
            h=0
            
            for contour_liquid in contours_liquid:
                area_liquid = cv2.contourArea(contour_liquid)
                # print(f'area_liquid: {area_liquid}')          
                
                if(area_liquid > 200 and LABEL_TRACKING_SUCCEED):
                    
                    
                    LIQUID_TRACKING_SUCCEED = True
                    area_liquids += area_liquid
                    
                    for i in range(len(contour_liquid)):
                        if i>0 and i<len(contour_liquid-1):
                            frame = cv2.line(frame, (contour_liquid[i-1][0][0], contour_liquid[i-1][0][1]), (contour_liquid[i][0][0], contour_liquid[i][0][1]), (255,0,0), 1)
                        elif i == len(contour_liquid)-1:
                            frame = cv2.line(frame, (contour_liquid[i][0][0], contour_liquid[i][0][1]), (contour_liquid[0][0][0], contour_liquid[0][0][1]), (255,0,0), 1)
                    
                    for i in range(len(contour_liquid)):
                        contour_pixel=np.array([contour_liquid[i][0][0], contour_liquid[i][0][1]])
                        h_=contour_pixel-contour_label_CM_2
                        l=contour_label_CM_1-contour_label_CM_2
                        
                        h_=np.dot(h_,l)/np.linalg.norm(l)
                        if h_>h:
                            h=h_
                        else: continue
                    # print(f'h:{h}')
                        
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
                # print(f'center of mass: {contour_liquid_CM}')
                Ia=0
                Im=0        
                # for contour_liquid in contours_liquid:        
                #     for x in range(0, frame_width, 1):
                #         for y in range(0, frame_height, 1):
                #             if cv2.pointPolygonTest(contour_liquid, (x,y), False) >=0:
                                
                #                 distance = np.linalg.norm(np.cross(contour_label_CM_2-contour_label_CM_1, contour_label_CM_1-[x,y]))/np.linalg.norm(contour_label_CM_2-contour_label_CM_1)
                #                 length = np.linalg.norm(contour_label_CM_2-contour_label_CM_1)
                #                 weight = distance/(4.5/20.5*length)
                                                            
                #                 Ia+=(x-contour_liquid_CM[0])**2+(y-contour_liquid_CM[1])**2 *weight
                                
                Im = Ia
                # print(f'moment of inertia: {Im}')
            
            if (LIQUID_TRACKING_SUCCEED):
                time_array.append(cap.get(0)) #ms
                label_1x_array.append(contour_label_CM_1[0]) #pixel
                label_2x_array.append(contour_label_CM_2[0]) #pixel
                label_1y_array.append(contour_label_CM_1[1]) #pixel
                label_2y_array.append(contour_label_CM_2[1]) #pixel 
                CM_x_array.append(contour_liquid_CM[0]) #pixel
                CM_y_array.append(contour_liquid_CM[1]) #pixel
                Im_array.append(Im) #pixel^4
                h_array.append(h) #pixel
           
            cv2.imshow('frame', frame)
            # out.write(frame)
            
            print('-----')
            
            LABEL_1_TRACKING_SUCCEED = False
            LABEL_2_TRACKING_SUCCEED = False  
            LABEL_TRACKING_SUCCEED = False
            LIQUID_TRACKING_SUCCEED = False

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
        else:
            break
    cap.release()
    cv2.destroyAllWindows()

    np.savetxt(f'{file}.txt', (time_array, label_1x_array, label_2x_array, label_1y_array, label_2y_array, CM_x_array, CM_y_array, Im_array, h_array), fmt='%1.6f')

    
if __name__ == '__main__':

    os.chdir('改DEGREE/pwm8950/30degree/22_')
    inputs = glob.glob('*.MOV')
    pool = Pool(5)
    pool_outputs = pool.map(run, inputs)





