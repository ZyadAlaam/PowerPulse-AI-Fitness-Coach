# PowerPulse — AI Fitness Coach

**Workout Fitness Application Using Artificial Intelligence (WFAUAI)**  
B.Sc. Computer Engineering graduation project | AASTMT | July 2024

PowerPulse is a mobile fitness-coaching prototype that uses computer vision and deep learning to recognize exercises and evaluate the form of individual pull-up repetitions. The original project also includes a Flutter-based fitness application with workout guidance, trainer messaging, nutrition features and BMI/BMR calculators.

<p align="center">
  <img src="images/onboarding.png" alt="Original PowerPulse onboarding screens" width="460">
</p>

## Key features

- Five-class exercise recognition: bench press, deadlift, pull-up, push-up and squat.
- Video-based pull-up repetition segmentation and binary standard/non-standard form assessment.
- MediaPipe Pose landmark extraction and temporal sequence classification using RNN/LSTM models.
- Python/Flask prototype backend for uploaded videos.
- Documented Flutter/Dart Android app with Firebase Authentication, Cloud Firestore, workout videos, trainer chat, nutrition and BMI/BMR calculators.

## System architecture

The final report describes a two-stage system: sample 14 video frames, classify each with ResNet50 and apply majority voting; if the predicted exercise is a pull-up, segment the video into repetitions, extract pose landmarks, and classify each repetition using a recurrent network. The report describes integration, while its results chapter also frames expanded exercise-specific integration as future work. The recovered Flask source is an earlier single-sequence pull-up prototype, **not the complete integrated mobile backend**.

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

**Recorded test accuracy: 99.38% (321/323)**. The report describes an earlier 3,113-image experiment with 99.36% test accuracy over 10 epochs; these are not the same recorded configuration.

<p align="center"><img src="images/recognition_training.png" alt="Recognition training and validation curves" width="850"></p>
<p align="center"><img src="images/recognition_confusion_matrix.png" alt="Recognition confusion matrix" width="530"></p>

### Pull-up repetition and form assessment

Videos are processed with OpenCV and MediaPipe Pose. The original segmentation experiments track the relative vertical positions of the wrist and shoulder to isolate repetitions. A separate counter prototype uses mouth and hand landmarks to detect movement transitions. For each repetition, 14 representative frames are sampled, with 33 pose landmarks represented using x/y or x/y/z coordinates (66 or 99 features per frame). A sigmoid classifier predicts standard (1) versus non-standard (0) form. Scores are model outputs, not calibrated measures of biomechanical correctness.

The report describes a custom front-view dataset of 270 repetitions (149 standard, 121 non-standard); the archive contains several variants, including 274 merged 2D-landmark CSVs. Dataset versions and split sizes vary. The initial HSiPu2 data was replaced after the team identified labeling and sequence-quality issues.

| Recovered experiment | Recorded held-out accuracy | Source |
|---|---:|---|
| 2D LSTM | 94.55% | Best_Models.ipynb |
| SimpleRNN + bidirectional LSTM | 94.55% | Best_Models.ipynb |
| Full-frame LSTM | 93.18% | Model_Sheifo_All_frames.ipynb |
| Conv1D + stacked LSTM | 98.08% | Model_Complex.ipynb |
| SimpleRNN + LSTM | 98.15% (53/54) | Sheifo_Point_Of_View.ipynb |

<p align="center"><img src="images/pullup_confusion_matrix.png" alt="SimpleRNN and LSTM recorded confusion matrix" width="530"></p>

The included `backend/first_model.h5` is a separate recovered checkpoint (14 × 99 input, 64-unit LSTM, sigmoid output). The best-performing experimental checkpoints are not present; the reported accuracies must not be attributed to this saved model.

## Mobile application

The original report documents the following app features. These are screenshots of the 2024 prototype, not a newly built or tested app.

| Workout library | Pull-up feedback | BMR calculator |
|:---:|:---:|:---:|
| <img src="images/workout_library.png" alt="Workout and video pages" width="310"> | <img src="images/pullup_feedback.png" alt="Per-repetition model scores" width="180"> | <img src="images/bmr_calculator.png" alt="BMR results" width="310"> |

The results screen shows seven per-repetition prediction scores in the report example. The video preview was excluded to avoid publishing a participant's identifiable footage. The original app also documents recipe suggestions, meal planning, authentication, profiles and trainer messaging.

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
├── docs/                      # Archive review and source notes
├── requirements.txt
├── .gitignore
└── README.md
```

## Setup and reproduction

Use a legacy-compatible Python environment (suggested Python 3.10/3.11; requirements are not tested):

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
jupyter notebook
```

- Recognition: obtain the Kaggle dataset and authorized additional pull-up images; update the Colab/Drive paths. The separately supplied original ResNet50 checkpoint can be placed in `exercise_recognition/` if permitted. The saved model's exact training run is unverified.
- Pull-up experiments: provide authorized labeled landmark CSVs and update the absolute paths. Datasets are not redistributed. See the original preprocessing notebooks.
- Flask prototype: inspect `backend/app.py` and run from `backend/` with `python app.py` only in a trusted local environment. The `/api` route expects multipart field `Upload`. The original `jsonify` call attempts to serialize a NumPy array directly; it requires conversion to a list. It also lacks robust upload checks and missing-landmark handling. This is a historical prototype, not a production service. The code is preserved rather than silently fixed.
- Android: the original archive contains `powerPulse.apk`, a compiled Flutter build, but no editable Dart source or Firebase configuration project. The APK is excluded from this repository; its installability, security and live services have not been verified.

## Evaluation limitations

The recognition split is image-level; adjacent video frames may be correlated across splits. Several pull-up experiments use the same held-out split during training as validation and final evaluation, with no documented participant-level separation. These results are historical experimental outputs, not independent deployment benchmarks. The full report describes front-facing portrait footage with the full body visible and a camera distance of approximately 2.5–3 m. Real-time feedback, support for form assessment beyond pull-ups and clinical injury-prevention validation are not established.

## Project team

- Zyad Shrin — Team Leader, Deep Learning
- Abdelrahman El-Abasiery — Deep Learning and model integration
- Sherif Khaled — Deep Learning
- Marina Magdy — Frontend and documentation
- Mostafa Ghozal — Mobile application and backend/model integration
- Yehya Hany — Machine Learning

Supervisor: Dr. Mazen Nabil ElAgamy. Arab Academy for Science, Technology and Maritime Transport, Department of Computer Engineering, July 2024.

## Source and publication notes

This repository is a curated recovery of the original collaborative project. Notebook code and recorded numerical results are preserved; one image-example output was removed for privacy. The original report and APK, raw videos, pose datasets, unrelated reference projects and redundant experiments are not redistributed. Obtain team permission and confirm rights for shared code, checkpoints, screenshots and third-party imagery before publication. No new license has been assigned. This project is an academic prototype, not medical or exercise-safety advice.
