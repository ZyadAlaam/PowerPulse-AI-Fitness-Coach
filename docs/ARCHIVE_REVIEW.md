# Original archive review

Source: `Finalllll.rar` (July 2024 project materials). The archive inventory contains 1,342 regular files, including 1,259 CSVs, 31 notebooks, 17 PNGs, 13 videos, 8 Python files, 2 HDF5 checkpoints, the compiled APK, the graduation PDF, an earlier DOCX and reference/assignment materials. All archive members were extracted for inventory; the report, implementation and representative experiment outputs were reviewed, not every numeric CSV row or video frame. No APK was executed or decompiled.

## Contents and selection

| Original area | Contents | Public package |
|---|---|---|
| `Excercise Recognition` | Final notebook and ResNet50 model | Notebook; large model supplied separately |
| `Codes2/NEW/AI Api` | Flask code, HTML, early LSTM checkpoint, test videos | Code, template, checkpoint; videos excluded |
| `Counter_Shefo2` | Repetition segmentation, counter, pose preprocessing, model experiments, 2D/3D/full-frame CSV variants and figures | Selected code and notebooks, original charts; datasets and videos excluded |
| `Sheifo_Point_Of_View.ipynb` | RNN + LSTM experiment | Included |
| `Archive`, `Help` | Earlier experiments, tutorials, unrelated reference projects | Excluded |
| `powerPulse.apk` | Compiled Flutter app (140,230,118 bytes), Flutter assets and native libraries | Excluded; no Flutter source recovered |
| Graduation PDF / draft DOCX | Report, team roles, methods, model results, application screenshots, code examples | Selected screenshot crops; full documents excluded because they contain registration numbers and potentially sensitive service configuration |

The 2024 report is titled *Workout Fitness Application Using Artificial Intelligence (WFAUAI)*. Key source sections: team organization (front matter), architecture §4.2, preprocessing §4.3, datasets §4.4.1, ResNet50 §4.4.2, model experiments §4.4.3–4.4.6, Flutter/Firebase/Flask §4.4.7, results §5.2, screenshots §5.3, future work §7.3. Screenshots are cropped from figures 4.1, 5.15, 5.19, 5.21–5.22, 5.24 and 5.26. No identity is attributed to the individual in the omitted video preview.

## Recovered source vs. report

The report's Flask example describes recognition, majority voting, conditional pull-up analysis and detailed predictions. The archived standalone `app.py` only extracts landmarks and calls the saved LSTM for one sequence. The alternate notebook backend contains incomplete shape-handling code. The final Dart project is absent; do not claim the full app is reproducible from this repository. The archive's two checkpoints have valid HDF5 model metadata, but inference and training were not run. The report describes an earlier recognition configuration (3,113 images, 10 epochs, 99.36% test accuracy); the recovered notebook records 3,225 images, five epochs, 99.38% test accuracy. The checkpoint filename differs from the notebook's saved filename. No best-performing RNN/LSTM checkpoint was found.
