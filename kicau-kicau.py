import cv2
import mediapipe as mp
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
mp_draw = mp.solutions.drawing_utils
def detect_hand_gesture(image, hand):
    image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = hand.process(image_rgb)
    tangan_terdeteksi = False
    if results.multi_hand_landmarks:
        tangan_terdeteksi = True
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(image, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    return image, tangan_terdeteksi
video_cap = cv2.VideoCapture('coba.mp4')
cap = cv2.VideoCapture(0)
if not cap.isOpened():
    print("Tidak dapat membuka kamera")
    exit()
window_terbuka = False 
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        print("Gagal menangkap frame")
        break
    frame, tangan_terdeteksi = detect_hand_gesture(frame, hands)
    cv2.imshow("Tampilan kamera", frame)
    if tangan_terdeteksi:
        ret_vid, frame_vid = video_cap.read()
        if not ret_vid:
            video_cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            ret_vid, frame_vid = video_cap.read()
        if ret_vid:
            frame_vid = cv2.resize(frame_vid, (300, 200))
            cv2.imshow('Kicau_kicau', frame_vid)
            window_terbuka = True  
    else:
        if window_terbuka:  
            cv2.destroyWindow('Kicau_kicau')
            window_terbuka = False 
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
video_cap.release()
cv2.destroyAllWindows()