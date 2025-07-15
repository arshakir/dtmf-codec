import numpy as np

Frow = [697, 770, 852, 941]
Fcol = [1209, 1336, 1477, 1633]
Fextra = [0, 1800, 1900]
freqs = [[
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

charToFreqs = {}

for e in range(len(freqs)):
    for r in range(len(freqs[e])):
        for c in range(len(freqs[e][r])):
            charToFreqs[freqs[e][r][c]] = [Frow[r], Fcol[c], Fextra[e]]


def encode_message(text, Fs=8000, tfreq=0.3, tpause=0.1):
    out = np.array([])
    for ch in text:
        freqlist = charToFreqs[ch]
        t = np.arange(0, tfreq * Fs) / Fs
        rowtone = np.cos(2 * np.pi * t * freqlist[0])
        coltone = np.cos(2 * np.pi * t * freqlist[1])
        extratone = np.cos(2 * np.pi * t * freqlist[2])

        out = np.concatenate([out, rowtone + coltone + extratone,
                             np.zeros(int(tpause * Fs))])

    return out
