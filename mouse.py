import cv2
import mediapipe as mp
import pyautogui
cam=cv2.VideoCapture(0)
face_mesh=mp.solutions.face_mesh.FaceMesh(refine_landmarks=True)
while True:
    ret,frame=cam.read()
    frame=cv2.flip(frame,1)
    rgb_frame=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)
    output=face_mesh.process(rgb_frame)
    landmark_points=output.multi_face_landmarks   
    if landmark_points:
        landmarks=landmark_points[0].landmark
        for id, landmark in enumerate(landmarks[474:478]):
            x=int(landmark.x*frame.shape[1])
            y=int(landmark.y*frame.shape[0])
            cv2.circle(frame,(x,y),3,(0,255,0),-1)
            if id==1:
                screen_width,screen_height=pyautogui.size()
                mouse_x=int((landmark.x)*screen_width)
                mouse_y=int((landmark.y)*screen_height)
                pyautogui.moveTo(mouse_x,mouse_y)
        left=[landmarks[145],landmarks[159]]
        for landmark in left:
            x=int(landmark.x*frame.shape[1])
            y=int(landmark.y*frame.shape[0])
            cv2.circle(frame,(x,y),3,(255,0,0))
        if (left[0].y-left[1].y)<0.015:
            pyautogui.click()
            cv2.circle(frame,(x,y),3,(0,255,0))
    cv2.imshow("Eye controlled mouse ",frame)
    cv2.waitKey(1)
 