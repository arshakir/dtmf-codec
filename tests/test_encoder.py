import numpy as np
from scipy.io.wavfile import write

from dtmf_codec.encoder import encode_message


def test_encode_message_runs():
    Fs = 8000
    y = encode_message("hello", Fs=Fs, tfreq=0.0)
    write('tone.wav', Fs, y.astype(np.float32))
