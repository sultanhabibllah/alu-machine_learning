#!/usr/bin/env python3
"""Performs pooling on images."""

import numpy as np


def pool(images, kernel_shape, stride, mode='max'):
    """Performs max or average pooling on images."""
    m, h, w, c = images.shape
    kh, kw = kernel_shape
    sh, sw = stride

    oh = (h - kh) // sh + 1
    ow = (w - kw) // sw + 1

    output = np.zeros((m, oh, ow, c))

    for i in range(oh):
        for j in range(ow):
            x, y = i * sh, j * sw
            region = images[:, x:x + kh, y:y + kw, :]

            if mode == 'max':
                output[:, i, j, :] = np.max(region, axis=(1, 2))
            elif mode == 'avg':
                output[:, i, j, :] = np.mean(region, axis=(1, 2))

    return output
