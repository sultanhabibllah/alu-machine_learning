#!/usr/bin/env python3
"""Performs convolution using multiple kernels."""

import numpy as np


def convolve(images, kernels, padding='same', stride=(1, 1)):
    """Performs convolution on images using multiple kernels."""
    m, h, w, c = images.shape
    kh, kw, kc, nc = kernels.shape
    sh, sw = stride

    if padding == 'same':
        ph = max(0, ((h - 1) * sh + kh - h + 1) // 2)
        pw = max(0, ((w - 1) * sw + kw - w + 1) // 2)
    elif padding == 'valid':
        ph, pw = 0, 0
    else:
        ph, pw = padding

    oh = (h + 2 * ph - kh) // sh + 1
    ow = (w + 2 * pw - kw) // sw + 1

    padded = np.pad(images, ((0, 0), (ph, ph), (pw, pw), (0, 0)),
                    mode='constant')

    output = np.zeros((m, oh, ow, nc))

    for i in range(oh):
        for j in range(ow):
            for k in range(nc):
                x, y = i * sh, j * sw
                region = padded[:, x:x + kh, y:y + kw, :]
                output[:, i, j, k] = np.sum(
                    region * kernels[:, :, :, k], axis=(1, 2, 3))

    return output
