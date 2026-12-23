#!/bin/bash
# usage: bash setup.sh   run once from the repo folder; installs packages and downloads the voice (about 2 minutes)
set -e
cd "$(dirname "$0")"; mkdir -p work out tts stories
git config user.name "ItsVoidz Shorts"; git config user.email "ammaarhasan462-hub@users.noreply.github.com"
command -v gcc >/dev/null || { echo "gcc is missing"; exit 1; }; command -v ffmpeg >/dev/null || { echo "ffmpeg is missing"; exit 1; }
pip install -q --break-system-packages kokoro-onnx onnx onnxruntime soundfile pycairo numpy pillow
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s tts/kokoro.onnx ] || curl -sSfL -o tts/kokoro.onnx $B/kokoro-v1.0.onnx
[ -s tts/voices.bin ] || curl -sSfL -o tts/voices.bin $B/voices-v1.0.bin
echo "ready in $PWD"
