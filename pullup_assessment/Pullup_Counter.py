import cv2
import mediapipe as mp

mpDraw = mp.solutions.drawing_utils
mpPose = mp.solutions.pose
pose = mpPose.Pose()

cap = cv2.VideoCapture("D:/abdo aast/Grad project/Counter_Shefo/data_de7k/20240301_001320.mp4")
up = False
counter = 0

while True:
    success, img = cap.read()
    if not success:
        break  # Exit the loop if no frame is read or end of the video is reached
    img = cv2.resize(img, (800,720))
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = pose.process(imgRGB)
    # print(results.pose_landmarks)
    # print("-----------------------------------------------------")
    if results.pose_landmarks:
        mpDraw.draw_landmarks(img, results.pose_landmarks, mpPose.POSE_CONNECTIONS)
        points = {}
        for id, lm in enumerate(results.pose_landmarks.landmark):
            h,w,c = img.shape
            cx, cy = int(lm.x*w), int(lm.y*h)
            # print(id,lm,cx,cy)
            points[id] = (cx,cy)

        # avg_shoulder_on_y_axis = (points[12][1] + points[11][1]) / 2
        # chin = ((points[9][1] + points[10][1]) / 2) + 5
        chinx=((points[9][0] + points[10][0]) / 2) 
        chin = ((points[9][1] + points[10][1]) / 2) + 5 
        bar=points[19][1]
        bar2=points[20][1]
        bar3=points[21][1]
        bar4=points[22][1]
        #bar4=points[15][1]
        
        cv2.circle(img, (int(chinx), int(chin)), 4, (255,0,0), cv2.FILLED)
        # cv2.circle(img, (points[9][0], int(chin)), 4, (255,0,0), cv2.FILLED)
        # cv2.circle(img, points[14], 15, (255,0,0), cv2.FILLED)
        # cv2.circle(img, points[11], 15, (255,0,0), cv2.FILLED)
        # cv2.circle(img, points[13], 15, (255,0,0), cv2.FILLED)


        #if not up and (bar > chin or bar2 > chin or bar3 > chin or bar4 > chin):
        if not up and (bar4 > chin ):
            # print("UP")
            up = True
            counter += 1
        elif bar4 < chin:
            # print("Down")
            up = False
        # print("----------------------",counter)
        
        if cv2.waitKey(10) & 0xFF == ord('q'):
            break        

    cv2.putText(img, str(counter), (100,150),cv2.FONT_HERSHEY_PLAIN, 12, (255,0,0),12)

    cv2.imshow("img",img)
    cv2.waitKey(1)





