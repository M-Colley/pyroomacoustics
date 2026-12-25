import numpy as np

import pyroomacoustics as pra


def test_frequency_domain_single_microphone():
    fs = 16000
    signals = np.random.default_rng(0).normal(size=(3, 4000))

    array = pra.Beamformer(pra.linear_2D_array([2, 1.5], 3, 0, 0.04), fs, N=512)
    array.record(signals, fs)
    array.weights = np.zeros((array.M, array.N // 2 + 1))
    array.weights[1] = 1.0

    output = array.process(FD=True)

    # the STFT delays the signal by one hop
    n = 3000
    np.testing.assert_allclose(output[array.hop : array.hop + n], signals[1, :n])
