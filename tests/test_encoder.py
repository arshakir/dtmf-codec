import numpy as np
from scipy.io.wavfile import write

from dtmf_codec.encoder import encode_message


def test_encode_message_runs():
    y = encode_message("h")
    write('tone.wav', 160000, y.astype(np.float32))
