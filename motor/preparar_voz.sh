#!/bin/bash
# Instala la voz Kokoro (sin internet al usarla) y descarga el modelo desde GitHub la primera vez.
pip install -q kokoro-onnx soundfile 2>/dev/null || pip install -q --break-system-packages kokoro-onnx soundfile
mkdir -p ~/kokoro
U=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s ~/kokoro/kokoro.onnx ] || curl -sSL -o ~/kokoro/kokoro.onnx $U/kokoro-v1.0.int8.onnx
[ -s ~/kokoro/voices.bin ] || curl -sSL -o ~/kokoro/voices.bin $U/voices-v1.0.bin
ls -la ~/kokoro
