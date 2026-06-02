# EEG Cognitive State Decoding Skill

## Skill Goal

Given EEG epochs and labels, run a reproducible cognitive-state decoding workflow and generate interpretable outputs for neuroscience reporting.

## Inputs

- EEG data shaped as `(n_epochs, n_channels, n_samples)`.
- Channel names.
- Sampling rate.
- Labels such as alert/fatigued, high/low vigilance, or emotion categories.

## Workflow

1. Validate EEG shape and metadata.
2. Optionally run filtering and artifact rejection with MNE.
3. Estimate power spectral density with Welch's method.
4. Extract relative bandpower features:
   - delta: 1-4 Hz
   - theta: 4-8 Hz
   - alpha: 8-13 Hz
   - beta: 13-30 Hz
   - gamma: 30-45 Hz
5. Add cognitive EEG features:
   - hemisphere asymmetry
   - theta+alpha summary
   - beta summary
   - fatigue ratio
6. Train and evaluate a classifier.
7. Generate:
   - metrics JSON
   - feature table
   - confusion matrix
   - feature-importance plot
   - experiment report

## Expected Outputs

- Classification accuracy and cross-validation score.
- Confusion matrix.
- Ranked EEG features.
- Short interpretation linked to cognitive neuroscience.

## Suggested Real Datasets

- SEED-VIG for vigilance and fatigue recognition.
- SEED-IV for emotion recognition.
- Self-collected EEG for attention or cognitive workload.

## NeuroClaw Extension Value

This skill turns NeuroClaw from a reproduction-oriented framework into an executable EEG cognitive-science workflow. It can be used as a template for real EEG dataset integration.
