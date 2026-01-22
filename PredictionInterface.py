import tkinter as tk
from tkinter import PhotoImage
from PIL import Image, ImageTk
import cv2
import threading
import numpy as np
import tensorflow as tf

# Loading the Haar Cascade for face detection
face_cascade = cv2.CascadeClassifier("C:/Users/USER/Desktop/Age Prediction/haarcascade_frontalface_default.xml")

# Loading the saved/pre-trained model
age_model = tf.keras.models.load_model("C:/Users/USER/Desktop/Age Prediction/Model/model.h5")

# Initialize age categories
age_categories = ['21-25years', '18-20years', '26-45years']

# Declaring a constant for image size
IMAGE_SIZE = (224, 224)

last_detected_face = None
camera_thread = None

def start_webcam():
    def webcam_thread():
        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray_frame, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

            for (x, y, w, h) in faces:
                global last_detected_face
                last_detected_face = frame[y:y+h, x:x+w]
                
                # Display face detection rectangle on the live video feed
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

            frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            img = ImageTk.PhotoImage(Image.fromarray(frame_rgb))
            
            box1.create_image(0, 0, anchor=tk.NW, image=img)
            box1.img = img  # Prevent garbage collection

            if stop_thread.is_set():
                break

        cap.release()

    global camera_thread
    stop_thread.clear()
    camera_thread = threading.Thread(target=webcam_thread)
    camera_thread.start()

def stop_webcam():
    global camera_thread
    stop_thread.set()
    box1.delete("all")  # Clear canvas1
    box2.delete("all")  # Clear canvas2
    camera_thread.join()

def capture_and_display_image():
    global last_detected_face

    if last_detected_face is not None:
        face_resized = cv2.resize(last_detected_face, IMAGE_SIZE)
        face_normalized = face_resized / 255.0
        face_for_prediction = np.expand_dims(face_normalized, axis=0)

        predictions = age_model.predict(face_for_prediction)
        predicted_class_index = np.argmax(predictions[0])
        predicted_age_category = age_categories[predicted_class_index]

        # Add predicted age text below the face
        h, w, _ = last_detected_face.shape
        blank_space = np.zeros((50, w, 3), dtype=np.uint8)
        combined_image = np.vstack([last_detected_face, blank_space])
        cv2.putText(combined_image, f'Age: {predicted_age_category}', (10, h + 40), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        # Resize the image to fit canvas2 while maintaining aspect ratio
        aspect_ratio = w / h
        target_height = 350  # Height of canvas2
        target_width = int(target_height * aspect_ratio)

        combined_image_resized = cv2.resize(combined_image, (target_width, target_height))
        combined_rgb = cv2.cvtColor(combined_image_resized, cv2.COLOR_BGR2RGB)

        img = ImageTk.PhotoImage(Image.fromarray(combined_rgb))

        box2.create_image(0, 0, anchor=tk.NW, image=img)
        box2.img = img  # Prevent garbage collection

root = tk.Tk()
root.title("AGE PREDICTION SYSTEM")
root.resizable(False,False)

# Load and resize the background image (replace 'background_image.jpg' with your image file)
bg_image = Image.open('C:/Users/USER/Desktop/Age Prediction/A.jpg')
bg_image = bg_image.resize((root.winfo_screenwidth(), root.winfo_screenheight()))
bg_photo = ImageTk.PhotoImage(bg_image)

bg_label = tk.Label(root, image=bg_photo)
bg_label.place(relwidth=1, relheight=1) 

box1 = tk.Canvas(root, width=450, height=450, bg="#011307")
box2 = tk.Canvas(root, width=450, height=450, bg="#011307")

def stop_webcam():
    global camera_thread
    stop_thread.set()
    box1.delete("all")  # Clear canvas1
    box2.delete("all")  # Clear canvas2
    if camera_thread is not None:
        camera_thread.join(timeout=2)  # Wait for the thread to finish, with a timeout
        camera_thread = None  # Set the thread to None once it's done
    webcam_button.config(state=tk.NORMAL)
    stop_button.config(state=tk.DISABLED)

webcam_button = tk.Button(root, text="Start Webcam", command=start_webcam, bg="#011307", fg='white', font=('cursive', 10, 'bold'), cursor='hand2')
stop_button = tk.Button(root, text="Stop Webcam", command=stop_webcam, bg="#011307", fg='white', font=('cursive', 10, 'bold'), cursor='hand2')
capture_button = tk.Button(root, text="Capture Image", command=capture_and_display_image, bg="#011307", fg='white', font=('cursive', 10, 'bold'), cursor='hand2')
refresh_button = tk.Button(root, text="Refresh",bg="#011307",fg='white',font=('cursive', 10, 'bold'), cursor='hand2', command=lambda: [box1.delete("all"), box2.delete("all")])

box1.grid(row=0, column=0, columnspan=3, padx=10, pady=10)
box2.grid(row=0, column=3, padx=10, pady=10)
webcam_button.grid(row=1, column=0, padx=10, pady=10)
stop_button.grid(row=1, column=1, padx=10, pady=10)
capture_button.grid(row=1, column=2, padx=10, pady=10)
refresh_button.grid(row=1, column=3, padx=10, pady=10)

stop_thread = threading.Event()

root.mainloop()
