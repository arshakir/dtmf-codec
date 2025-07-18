from dtmf_codec.encoder import *
from dtmf_codec.decoder import *
import random


def test_decode_message_runs ():
    y = encode_message('hello world 123', Fs=160000)
    assert decode_message(y, 160000) == 'hello world 123'

def test_random_message_decode():
    Fs = random.randint(0,32000)
    a = '1234567890*#ABCDabcdefghijklmnopqrstuvwxyz .,!?;'
    for _ in range(1000):
        msg_len = random.randint(1, 10)
        msg = "".join(random.choice(a) for _ in range(msg_len))

        signal = encode_message(msg, Fs=Fs)
        decoded = decode_message(signal, Fs)
        assert decoded == msg
