# PowerPulse — AI Fitness Coach

**Workout Fitness Application Using Artificial Intelligence (WFAUAI)**  
B.Sc. Computer Engineering graduation project | AASTMT | July 2024

PowerPulse is a AI-powered mobile fitness coaching application that uses computer vision and deep learning to recognize exercises and evaluate the form of individual pull-up repetitions. A key contribution is a **custom, coach-validated pull-up dataset collected by the project team**, rather than relying solely on existing public data. The project also includes a Flutter-based fitness application with workout guidance, trainer messaging, nutrition features and BMI/BMR calculators.

<p align="center">
  <img src="images/onboarding.png" alt="Original PowerPulse onboarding screens" width="460">
</p>

## Key features

- Original pull-up dataset collection, expert-supervised labeling, video segmentation and pose-sequence generation.
- Five-class exercise recognition: bench press, deadlift, pull-up, push-up and squat.
- Video-based pull-up repetition segmentation and binary standard/non-standard form assessment.
- MediaPipe Pose landmark extraction and temporal sequence classification using RNN/LSTM models.
- Python/Flask backend prototype for uploaded videos.
- Flutter/Dart Android app with Firebase Authentication, Cloud Firestore, workout videos, trainer chat, nutrition and BMI/BMR calculators.

## System architecture

The system architecture combines exercise recognition and exercise-specific form assessment. Fourteen representative video frames are classified using ResNet50, and majority voting determines the exercise type. For pull-ups, video segmentation isolates repetitions before pose landmarks are extracted and classified by a recurrent neural network. The exercise recognition and pull-up assessment modules were developed and evaluated separately; the included Flask prototype implements pull-up assessment.

<p align="center"><img src="images/system_architecture.png" alt="Original report system architecture" width="680"></p>

### Exercise recognition

Frozen ImageNet-pretrained ResNet50 with global average pooling and a trainable five-unit softmax layer (224 × 224 RGB input). The final notebook uses five epochs, Adam, categorical cross-entropy and batch size 32. Image-level stratified splits contain 2,321 training, 581 validation and 323 test images. The original [Kaggle workout/exercises images dataset](https://www.kaggle.com/datasets/hasyimabdillah/workoutexercises-images) was supplemented with additional pull-up images.

| Class | Images |
|---|---:|
| Bench press | 625 |
| Deadlift | 530 |
| Pull-up | 727 |
| Push-up | 601 |
| Squat | 742 |
| **Total** | **3,225** |

**Recorded test accuracy: 99.38% (321/323)**. 

<p align="center"><img src="images/recognition_training.png" alt="Recognition training and validation curves" width="850"></p>
<p align="center"><img src="images/recognition_confusion_matrix.png" alt="Recognition confusion matrix" width="530"></p>

### Pull-up repetition and form assessment

Videos are processed with OpenCV and MediaPipe Pose. The original segmentation experiments track the relative vertical positions of the wrist and shoulder to isolate repetitions. A separate counter prototype uses mouth and hand landmarks to detect movement transitions. For each repetition, 14 representative frames are sampled, with 33 pose landmarks represented using x/y or x/y/z coordinates (66 or 99 features per frame). A sigmoid classifier predicts standard (1) versus non-standard (0) form. Scores are model outputs, not calibrated measures of biomechanical correctness.

### Custom pull-up dataset — original team contribution

The team initially investigated HSiPu2, an existing fitness action dataset, but found inconsistent repetition segmentation, missing landmark CSVs and insufficient information about the original keypoint extraction process. To address these limitations, **the team filmed and created its own labeled pull-up dataset**, with supervision and validation from domain experts and experienced fitness coaches.

- Recorded multiple participants with varying ages, body shapes and physiques in a controlled environment, using a front-facing camera view selected with expert guidance.
- Captured both standard and non-standard pull-up executions; coaches supervised and validated the form labels.
- Sampled 14 representative frames per repetition, covering the initial hang, ascent, peak and return to the starting position.
- Resized frames to 1080 × 1920 and extracted pose landmarks, storing each repetition as a CSV sequence for model training.

| Label | Repetitions |
|---|---:|
| Standard (correct form) | 149 |
| Non-standard (incorrect form) | 121 |
| **Total** | **270** |

The dataset comprises **3,780 sampled frames** (270 × 14), with 33 pose landmarks per frame. The preprocessing notebooks document how the video recordings were transformed into temporal landmark sequences. The custom dataset is not included in this repository.

### Pull-up model experiments

| Model architecture | Recorded held-out accuracy | Source |
|---|---:|---|
| 2D LSTM | 94.55% | Best_Models.ipynb |
| SimpleRNN + bidirectional LSTM | 94.55% | Best_Models.ipynb |
| Full-frame LSTM | 93.18% | Model_Sheifo_All_frames.ipynb |
| Conv1D + stacked LSTM | 98.08% | Model_Complex.ipynb |
| SimpleRNN + LSTM | 98.15% (53/54) | Sheifo_Point_Of_View.ipynb |

<p align="center"><img src="images/pullup_confusion_matrix.png" alt="SimpleRNN and LSTM recorded confusion matrix" width="530"></p>

The included `backend/first_model.h5` is a separate 64-unit LSTM checkpoint with a 14 × 99 input and sigmoid output. The table reports results from the individual experimental notebooks, not from this checkpoint.

## Mobile application

PowerPulse provides a workout library, per-repetition feedback and fitness calculators. The following screenshots show the original Android application.

| Workout library | Pull-up feedback | BMR calculator |
|:---:|:---:|:---:|
| <img src="images/workout_library.png" alt="Workout and video pages" width="310"> | <img src="images/pullup_feedback.png" alt="Per-repetition model scores" width="180"> | <img src="images/bmr_calculator.png" alt="BMR results" width="310"> |

The results screen displays individual repetition prediction scores. Additional app features include recipe suggestions, meal planning, authentication, profiles and trainer messaging.

<p align="center"><img src="images/meal_planning.png" alt="Meal and recipe screens" width="420"></p>

## Repository structure

```text
PowerPulse-AI-Fitness-Coach/
├── backend/                   # Original Flask prototype, HTML, LSTM checkpoint
├── exercise_recognition/      # Final ResNet50 notebook and weights instructions
├── pullup_assessment/
│   ├── experiments/           # RNN/LSTM and alternative architectures
│   ├── preprocessing/         # Pose extraction and video segmentation
│   └── Pullup_Counter.py
├── images/                    # Original notebook plots and report screenshots
├── requirements.txt
├── .gitignore
└── README.md
```

## Getting started

Set up a Python environment (Python 3.10/3.11 suggested):

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook
```

- **Exercise recognition:** Open `exercise_recognition/Exercise_Recognition_Final.ipynb` and configure the dataset paths.
- **Pull-up assessment:** Explore `pullup_assessment/preprocessing/` and `pullup_assessment/experiments/`. Training requires the corresponding labeled pose sequences.
- **Backend:** `backend/app.py` contains the original Flask pull-up assessment prototype and requires local configuration before execution.

The repository focuses on the AI modules and Python prototype; the Flutter source is not included. Dependencies and original notebook paths may require adjustments.

The reported accuracies reflect individual experimental splits. Participant-independent evaluation and form assessment for exercises beyond pull-ups remain directions for future work.

## Project team

- Zyad Shrin — Team Leader
- Abdelrahman El-Abasiery
- Sherif Khaled
- Marina Magdy
- Mostafa Ghozal
- Yehya Hany

Supervisor: Dr. Mazen Nabil ElAgamy. Arab Academy for Science, Technology and Maritime Transport, Department of Computer Engineering, July 2024.
