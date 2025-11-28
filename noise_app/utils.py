import numpy as np
from scipy.signal import butter, filtfilt
import librosa
import soundfile as sf

def apply_filter(file_path, filter_type):
    # Load audio
    signal, sr = librosa.load(file_path, sr=None)

    # Create filters
    def butter_lowpass(cutoff=3000):
        b, a = butter(6, cutoff/(sr/2), btype='low')
        return b, a

    def butter_highpass(cutoff=200):
        b, a = butter(6, cutoff/(sr/2), btype='high')
        return b, a

    def butter_bandstop(lowcut=1000, highcut=2000):
        b, a = butter(6, [lowcut/(sr/2), highcut/(sr/2)], btype='bandstop')
        return b, a

    # Select appropriate filter
    if filter_type == 'lowpass':
        b, a = butter_lowpass()
    elif filter_type == 'highpass':
        b, a = butter_highpass()
    else:
        b, a = butter_bandstop()

    # Apply filter
    filtered = filtfilt(b, a, signal)

    # Save filtered output
    output_path = file_path.replace(".wav", "_filtered.wav")
    sf.write(output_path, filtered, sr)

    return output_path
