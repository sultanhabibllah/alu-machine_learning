#!/usr/bin/env python3
"""Performs convolution on grayscale images."""

import numpy as np


def convolve_grayscale(images, kernel, padding='same', stride=(1, 1)):
    """Performs grayscale convolution with padding and stride."""
    m, h, w = images.shape
    kh, kw = kernel.shape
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

    padded = np.pad(images, ((0, 0), (ph, ph), (pw, pw)),
                    mode='constant')

    output = np.zeros((m, oh, ow))

    for i in range(oh):
        for j in range(ow):
            x, y = i * sh, j * sw
            region = padded[:, x:x + kh, y:y + kw]
            output[:, i, j] = np.sum(region * kernel, axis=(1, 2))

    return output
