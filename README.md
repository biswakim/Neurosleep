# Neurosleep  
EEG-Based Early Drowsiness & Microsleep Prediction (Simulation Project)

## Overview
Neurosleep is a research-style simulation project that uses EEG sleep data to predict upcoming drowsiness and microsleep risk. The system analyzes brain wave patterns and temporal trends to generate an early warning signal before a person transitions into light sleep (Stage 1), which is used as a proxy for drowsiness.

This project is designed as an offline, computer-based prototype for portfolio and research demonstration purposes.

## Goal
To simulate an EEG-based early warning system that predicts loss of alertness before drowsiness occurs.

## Dataset
- Sleep-EDF Expanded Dataset (PhysioNet)
- Multi-subject polysomnography (PSG) recordings
- Single EEG channel (Fpz-Cz)
- Expert-labeled sleep stages

## Methods
### Signal Processing
- Power spectral density using Welch’s method
- EEG frequency bands:
  - Delta (0.5–4 Hz)
  - Theta (4–8 Hz)
  - Alpha (8–12 Hz)
  - Beta (12–30 Hz)

### Feature Engineering
- Theta/Alpha ratio
- Delta/Theta ratio
- Rolling mean and standard deviation
- Temporal slopes (trend features)

### Modeling
- Wake vs Stage 1 (drowsy) classification
- Future drowsiness prediction (early warning)
- Random Forest classifier
- Subject-independent evaluation (train on some subjects, test on unseen subjects)

### Early Warning Logic
- Predict probability of future drowsiness
- Trigger alert if high risk is sustained across multiple epochs

## Key Experiments
1. Multi-subject EEG feature extraction  
2. Drowsiness detection (Wake vs Stage 1)  
3. Early-warning prediction (1–5 minutes ahead)  
4. Subject-independent generalization testing  

## Results (Summary)
- High recall for detecting and predicting drowsiness  
- Demonstrates feasibility of EEG-based early warning using simple physiological features  
- Shows generalization across multiple subjects  

## Limitations
- Offline simulation (not real-time)  
- Sleep-lab data (not driving or task-based drowsiness)  
- Single EEG channel  
- Stage 1 used as proxy for drowsiness/microsleep  

## Project Structure

neurosleep/
├── src/
│   └── features.py
├── notebooks/
│   ├── 01_build_dataset.ipynb
│   ├── 02_drowsiness_detection.ipynb
│   └── 03_early_warning_prediction.ipynb
├── reports/
│   └── neurosleep_report.md
├── data/
│   └── df_all_features.csv   (generated, optional to commit)
├── README.md


## Why This Project
This project demonstrates:
- Signal processing on real physiological data  
- Time-series feature engineering  
- Predictive modeling for early warning systems  
- Subject-independent evaluation  
- Research-style experimental design  

## Disclaimer
This is a research and simulation project. It is not a medical device and is not intended for clinical or safety-critical use.
