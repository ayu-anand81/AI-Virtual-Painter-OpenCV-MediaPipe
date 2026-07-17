import cv2
import numpy as np
import mediapipe as mp q
import time
import os
import ht_module as htm

script_dir = os.path.dirname(os.path.abspath(__file__))
folderPath = os.path.join(script_dir, "Header")
myList = sorted(os.listdir(folderPath))
#print(myList)

#Contains all the images present at top
overlay = []

for imPath in myList:
    imagePath = os.path.join(folderPath, imPath)
    image = cv2.imread(imagePath)
    if image is not None:
        overlay.append(image)

if not overlay:
    raise FileNotFoundError(f"No valid images found in: {folderPath}")

print(len(overlay))

header = overlay[0]
drawColor = (255, 0, 255)

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Could not open webcam. Check the camera device and device index.")
cap.set(3, 1280)
cap.set(4, 720)

detector = htm.handDetector(min_detection_confidence= 0.85)
xp, yp = 0, 0
imgCanvas = np.zeros((720, 1280, 3), np.uint8)
prev_time = time.time()

while True:
    success, img = cap.read()
    if not success or img is None:
        print("Failed to read frame from camera. Exiting.")
        break

    img = cv2.flip(img, 1)

    current_time = time.time()
    fps = 1 / (current_time - prev_time) if current_time != prev_time else 0
    prev_time = current_time

    print("FPS:", int(fps))

    # Hand Tracking
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw = False)

    if len(lmList) != 0:
        #print(lmList)


        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]
             
        # Check which fingers are up
        fingers = detector.fingersUp()
        #print(fingers)

        # Selection mode - 2 fingers up
        if fingers[1] and fingers[2]:
            print('Selection Mode')
            xp, yp = 0, 0
            #Checking for the click
            if y1 < 112:
                if 100 < x1 < 250: 
                    header = overlay[0]
                    drawColor = (228, 102, 211)
                elif 300 < x1 < 425: 
                    header = overlay[1]
                    drawColor = (255, 180, 60)
                elif 475 < x1 < 750: 
                    header = overlay[2]
                    drawColor = (85, 223, 255)
                elif 700 < x1 < 1000: 
                    header = overlay[3]
                    drawColor = (35, 175, 76)
                elif 1000 < x1 < 1200: 
                    header = overlay[4]
                    drawColor = (0, 0, 0)
            cv2.rectangle(img, (x1, y1 - 15), (x2, y2 + 15), drawColor, cv2.FILLED)
                  
        # Drawing mode - 1 fingers up
        if fingers[1] and not fingers[2]: # selects index finger
            cv2.circle(img, (x1, y1), 15, drawColor, -1)
            #print('Drawing Mode')

            if xp == 0 and yp == 0:
                xp, yp = x1, y1

            if drawColor == (0, 0 ,0):
                cv2.line(img, (xp, yp), (x1, y1), drawColor, 50)
                cv2.line(imgCanvas, (xp, yp), (x1, y1), drawColor, 50)
            cv2.line(img, (xp, yp), (x1, y1), drawColor, 10)
            cv2.line(imgCanvas, (xp, yp), (x1, y1), drawColor, 10)
           
            xp, yp = x1, y1

    imgGray = cv2.cvtColor(imgCanvas, cv2.COLOR_BGR2GRAY)
    _, imgIner =  cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
    imgIner = cv2.cvtColor(imgIner, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, imgIner)
    img = cv2.bitwise_or(img, imgCanvas)

    #Setting the header image
    header = cv2.resize(header, (1280, 112))
    img[0:112, 0:1280] = header    
    #img = cv2.addWeighted(img, 0.5, imgCanvas, 0.5)
    cv2.imshow("image", img)
    #cv2.imshow('Image Canvas', imgCanvas)
    #cv2.imshow('Image Inversion', imgIner)
    if cv2.waitKey(1) & 0XFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()


print("img:", img.shape)
print("canvas:", imgCanvas.shape)
print("imgIner:", imgIner.shape)

