import numpy as np
import matplotlib.pyplot as plt

Frow = [697, 770, 852, 941]
Fcol = [1209, 1336, 1477, 1633]
Fextra = [0, 1800, 1900]
chars = [[
    ['1', '2', '3', 'A'],
    ['4', '5', '6', 'B'],
    ['7', '8', '9', 'C'],
    ['*', '0', '#', 'D'],
],
         [
             ['a', 'b', 'c', 'd'],
             ['e', 'f', 'g', 'h'],
             ['i', 'j', 'k', 'l'],
             ['m', 'n', 'o', 'p'],
         ],
         [
             ['q', 'r', 's', 't'],
             ['u', 'v', 'w', 'x'],
             ['y', 'z', ' ', '.'],
             [',', '!', '?', ';'],
         ]]


def decode_single_signal(signal, Fs):

    S = abs(np.fft.fft(signal))
    N = len(S)
    cutoff1 = round(N * ((Frow[3] + Fcol[0]) / 2) / Fs)
    cutoff2 = round(N * ((Fcol[3] + Fextra[1]) / 2) / Fs)

    k = np.array([
        np.argmax(S[1:cutoff1]), cutoff1 + np.argmax(S[cutoff1:cutoff2]),
        cutoff2 + np.argmax(S[cutoff2:round(N / 2)])
    ])

    freqs = k * Fs / N

    rowidx = abs(freqs[0] - Frow).argmin()
    colidx = abs(freqs[1] - Fcol).argmin()

    if S[k[2]] > 0.975 * min(S[k[0]], S[k[1]]):
        extraidx = abs(freqs[2] - Fextra).argmin()
    else:
        extraidx = 0

    return chars[extraidx][rowidx][colidx]


def decode_message(signal, Fs):

    l = round(0.02*Fs)
    s2 = np.convolve(signal**2, np.ones(l)/l, mode='same')

    idx = -1
    end_idx = -1
    msg = ""
    for i in range(len(signal)):
        if idx == -1:
            if s2[i] > 0.5:
                idx = i
        else:
            if s2[i] < 0.5:
                end_idx = i
                msg += decode_single_signal(signal[idx:end_idx], Fs)
                idx = -1

    return msg
