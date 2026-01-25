def process_subject(psg_path, hypno_path):
    import mne
    import numpy as np
    import pandas as pd

    raw = mne.io.read_raw_edf(psg_path, preload=True, verbose=False)
    ann = mne.read_annotations(hypno_path)
    raw.set_annotations(ann)

    raw.pick_channels(['EEG Fpz-Cz'])

    event_id = {
        'Sleep stage W': 1,
        'Sleep stage 1': 2,
        'Sleep stage 2': 3,
        'Sleep stage 3': 4,
        'Sleep stage 4': 5,
        'Sleep stage R': 6,
    }

    events, _ = mne.events_from_annotations(raw, event_id=event_id)

    epochs = mne.Epochs(
        raw, events, event_id=event_id,
        tmin=0, tmax=30, baseline=None,
        preload=True, verbose=False,
        on_missing="ignore"
    )

    psds = epochs.compute_psd(fmin=0.5, fmax=30, method='welch')
    psds_data = psds.get_data()
    freqs = psds.freqs

    delta = psds_data[:, :, (freqs >= 0.5) & (freqs <= 4)].mean(axis=2).flatten()
    theta = psds_data[:, :, (freqs >= 4) & (freqs <= 8)].mean(axis=2).flatten()
    alpha = psds_data[:, :, (freqs >= 8) & (freqs <= 12)].mean(axis=2).flatten()
    beta  = psds_data[:, :, (freqs >= 12) & (freqs <= 30)].mean(axis=2).flatten()

    inv_event_id = {v: k for k, v in event_id.items()}
    stages = [inv_event_id[e] for e in epochs.events[:, 2]]

    df = pd.DataFrame({
        "stage": stages,
        "delta": delta,
        "theta": theta,
        "alpha": alpha,
        "beta": beta
    })

    df["subject"] = psg_path

    return df
