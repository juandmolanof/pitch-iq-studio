#!/usr/bin/env python3
"""Local Kokoro-82M (Apache-2.0) voice synthesis for generate-audio.mjs.

Reads a JSON list of {"text", "out"} from stdin and writes one 24 kHz WAV per
item. Requires `pip install kokoro-onnx soundfile` and, in KOKORO_DIR, the files
kokoro-v1.0.onnx and voices-v1.0.bin from the kokoro-onnx v1.0 model release.
"""
import json
import os
import sys

import soundfile as sf
from kokoro_onnx import Kokoro


def main() -> None:
    voice, lang, speed = sys.argv[1], sys.argv[2], float(sys.argv[3])
    model_dir = os.environ["KOKORO_DIR"]
    tts = Kokoro(os.path.join(model_dir, "kokoro-v1.0.onnx"), os.path.join(model_dir, "voices-v1.0.bin"))
    for job in json.load(sys.stdin):
        samples, rate = tts.create(job["text"], voice=voice, speed=speed, lang=lang)
        sf.write(job["out"], samples, rate)


if __name__ == "__main__":
    main()
