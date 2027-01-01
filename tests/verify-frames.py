#!/usr/bin/env python3
"""验收本应用的真实 Flutter fixture 像素输出。"""
import argparse

import os

import stat

from pathlib import Path

import subprocess

import tempfile

import numpy as np

from PIL import Image

def image(root, name, width, height):
    # 不让未审计的隔离引擎输出通过 symlink、超大文件或未知图像格式触及宿主。
    root = root.absolute()
    assert root.resolve() == root
    path = root / (name + ".ppm")
    expected_bytes = width * height * 3
    with os.fdopen(os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK), "rb") as stream:
        info = os.fstat(stream.fileno())
        assert stat.S_ISREG(info.st_mode) and info.st_nlink == 1
        assert info.st_size <= expected_bytes + 64
        assert stream.readline(16) == b"P6\n"
        assert stream.readline(32) == f"{width} {height}\n".encode()
        assert stream.readline(16) == b"255\n"
        payload = stream.read(expected_bytes + 1)
    assert len(payload) == expected_bytes
    return np.frombuffer(payload, dtype=np.uint8).reshape(height, width, 3)

def calculator(root):
    # 原 Calculator 的结果显示区域，通过 OCR 直接读取实际 Flutter 输出。
    for name, expected in (("initial", "0"), ("seven", "7"), ("multiply", "7x"),
                           ("eight", "7x8"), ("result", "56")):
        pixels = image(root, name, 350, 620)
        with tempfile.TemporaryDirectory() as temp:
            display = Path(temp) / "display.png"
            Image.fromarray(pixels[56:198]).save(display)
            out = subprocess.check_output(["tesseract", str(display), "stdout",
                                           "--psm", "7"], text=True).strip()
        assert out.replace("×", "x").replace(" ", "") == expected, (name, out)
        print("OCR", name, out)
    image(root, "maximized", 1200, 800)
    image(root, "retina", 700, 1240)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("frames", type=Path)
    args = parser.parse_args()
    calculator(args.frames)
    print("PASS: actual application pixel assertions")
