from flask import Flask, render_template, request,jsonify
from keras.models import load_model
from PIL import Image
import cv2
import os
import numpy as np
import mediapipe as mp
import tempfile

app = Flask(__name__)

model = load_model("first_model.h5")

def extract_landmarks_from_video(video_file):
    num_frames = 14
    mp_pose = mp.solutions.pose.Pose()

    # Save the video file to a temporary location
    with tempfile.NamedTemporaryFile(suffix='.mp4', delete=False) as temp_video:
        temp_video_path = temp_video.name
        video_file.save(temp_video_path)

    cap = cv2.VideoCapture(temp_video_path)

    landmarks_data = []
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    interval = max(total_frames // num_frames, 1)
    print(interval)
    print(total_frames)
    frame_count = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Save frame if it's time to do so
        if frame_count % interval == 0 and frame_count // interval < num_frames:
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = mp_pose.process(rgb_frame)
            landmarks = []

            if results.pose_landmarks:
                for landmark in results.pose_landmarks.landmark:
                    landmarks.extend([landmark.x, landmark.y, landmark.z if landmark.HasField('z') else 0.0])

            landmarks_data.append(landmarks)
        frame_count += 1
     
    cap.release()
    mp_pose.close()

    # Remove the temporary video file
    os.remove(temp_video_path)

    # Convert landmarks data to numpy array
    landmarks_array = np.array(landmarks_data)

    # Reshape landmarks array
    landmarks_array = landmarks_array.reshape(1, num_frames, -1)
    
    return landmarks_array


@app.route('/')  # Home page
def home():
    return render_template('index.html', prediction=None)

@app.route('/api',methods=['POST'])
def api():
    if request.method == 'POST':
        video_file = request.files.get('Upload')
        array=extract_landmarks_from_video(video_file)
        # print(shape)
        result = model.predict(array)
        return jsonify({"prediction" : result})

@app.route('/predict', methods=['GET', 'POST'])  # Endpoint to handle form submission
def predict():
    if request.method == 'POST':
        print("hello")
        video_file = request.files.get('Upload')
        array=extract_landmarks_from_video(video_file)
        print(array.shape)
        print(array[0][4])
        result = model.predict(array)

        return render_template('index.html', prediction=result)
    else:
        return render_template('index.html', prediction=None)

if __name__ == '__main__':
    app.run(debug=True)