import cv2
import csv
import os
from datetime import datetime

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

name = "Diksha"

def mark_attendance(name):
    today_date = datetime.now().strftime("%d-%m-%Y")
    current_time = datetime.now().strftime("%H:%M:%S")

    file_exists = os.path.isfile("attendance.csv")
    already_marked = False

    if file_exists:
        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 2 and row[0] == name and row[1] == today_date:
                    already_marked = True
                    break

    if not already_marked:
        with open("attendance.csv", "a", newline="") as f:
            writer = csv.writer(f)

            if not file_exists:
                writer.writerow(["Name", "Date", "Time"])
import cv2
import csv
import os
from datetime import datetime

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cap = cv2.VideoCapture(0)

name = "Diksha"

def mark_attendance(name):
    today_date = datetime.now().strftime("%d-%m-%Y")
    current_time = datetime.now().strftime("%H:%M:%S")

    file_exists = os.path.isfile("attendance.csv")
    already_marked = False

    if file_exists:
        with open("attendance.csv", "r") as f:
            reader = csv.reader(f)
            for row in reader:
                if len(row) >= 2 and row[0] == name and row[1] == today_date:
                    already_marked = True
                    break

    if not already_marked:
        with open("attendance.csv", "a", newline="") as f:
            writer = csv.writer(f)

            if not file_exists:
                writer.writerow(["Name", "Date", "Time"])

            writer.writerow([name, today_date, current_time])
            print("Attendance Marked")
    else:
        print("Attendance already marked today")

attendance_marked = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y),
                      (x + w, y + h),
                      (0, 255, 0), 2)

        cv2.putText(frame, name,
                    (x, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.9,
                    (0, 255, 0),
                    2)

        if not attendance_marked:
            mark_attendance(name)
            attendance_marked = True

    cv2.imshow("Face Attendance System", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
