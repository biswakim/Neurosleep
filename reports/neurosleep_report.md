# Neurosleep: EEG-Based Early Drowsiness Prediction (Simulation Study)

## Abstract
Microsleep and drowsiness are major contributors to accidents and reduced performance in safety-critical and cognitive tasks. This project presents a simulation-based study that uses EEG features to predict upcoming drowsiness from public sleep laboratory data. Using physiologically motivated features and temporal trends, we demonstrate that EEG signals can be used to provide an early warning of transition into light sleep (Stage 1), which serves as a proxy for drowsiness.

## Dataset
We use the Sleep-EDF Expanded dataset from PhysioNet, which contains multi-subject overnight polysomnography (PSG) recordings with expert-scored sleep stages. A single EEG channel (Fpz-Cz) is used to simulate a low-complexity sensing setup.

## Feature Extraction
For each labeled sleep epoch, the following EEG features are computed:
- Band power in delta, theta, alpha, and beta bands
- Theta/alpha ratio
- Delta/theta ratio
- Rolling statistics (mean and standard deviation)
- Temporal slopes to capture trends over time

These features are motivated by known physiological changes associated with drowsiness and sleep onset.

## Problem Formulation
Two prediction tasks are studied:
1. Drowsiness Detection:
   - Classification of Wake vs Stage 1 (drowsy)
2. Early Warning Prediction:
   - Prediction of future transition into Stage 1 using current EEG trends

Stage 1 is used as a proxy for drowsiness and microsleep risk.

## Modeling
A Random Forest classifier is used due to its robustness and interpretability for tabular physiological features. Models are trained using:
- Temporal splits for time-series integrity
- Subject-independent evaluation to assess generalization

## Results
The system achieves high recall for detecting and predicting drowsiness, demonstrating that EEG temporal features contain predictive information about impending loss of alertness. Subject-independent testing shows that the learned patterns generalize across multiple individuals.

## Early Warning Simulation
An alert system is simulated by:
- Computing a continuous drowsiness risk score
- Triggering alerts when risk exceeds a threshold for multiple consecutive epochs

This mimics how a real early-warning system would suppress noise and reduce false alarms.

## Limitations
- Data from sleep laboratory recordings, not real-world driving or task environments
- Offline analysis (no real-time streaming)
- Single EEG channel
- Stage 1 as a proxy for microsleep

## Conclusion
This study demonstrates the feasibility of EEG-based early drowsiness prediction using simple, physiologically motivated features and temporal modeling. While not a real-time system, the results support the concept of using EEG trends for early warning of loss of alertness.

Future work could extend this approach to task-based drowsiness datasets, multi-channel EEG, and real-time streaming systems.
