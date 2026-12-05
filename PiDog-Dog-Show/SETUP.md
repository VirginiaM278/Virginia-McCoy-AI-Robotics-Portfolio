# Raspberry Pi Setup Guide

## 1. Hardware

This project is designed for:

- Raspberry Pi 5
- SunFounder PiDog robot
- Compatible Robot HAT
- Raspberry Pi camera
- Microphone
- Speaker or audio output

## 2. Operating System and Python

The tested development environment used Raspberry Pi OS 64-bit and Python 3.13.5.

Hardware-specific libraries should be installed using compatible Raspberry Pi OS and SunFounder installation instructions.

## 3. Project Installation

Copy or clone the project into the Raspberry Pi home directory.

Example:

    cd ~
    git clone https://github.com/mnn6789CyberAIBlockchain/ITAI2374-PIDOG-FINAL-SHOW.git PIDOG-FINAL-SHOW
    cd PIDOG-FINAL-SHOW

## 4. Python Environment

The previous working setup used a virtual environment named `.venv-vision`.

Activate an existing environment with:

    source .venv-vision/bin/activate

If creating a new environment, first install the required Raspberry Pi system packages and hardware libraries. Do not assume that all camera and robotics dependencies can be installed through pip.

## 5. Voice Recognition

The project uses Vosk for offline speech recognition.

The model directory is:

    models/vosk-model-small-en-us-0.15

The microphone configuration in `audio/speech_input.py` uses:

    plughw:2,0

This device identifier may need to be adjusted for the microphone connected to the Raspberry Pi.

## 6. Computer Vision

The project uses Picamera2, OpenCV, NumPy, and LiteRT.

The object detector currently expects these model files on the Raspberry Pi:

    /opt/vilib/detect.tflite
    /opt/vilib/coco_labels.txt

Verify that both files exist before running the camera demonstration.

## 7. Local AI Assistant

The conversational AI component uses Ollama with:

    llama3.2:1b

Ollama must be installed and running locally on the Raspberry Pi.

The application sends requests to:

    http://localhost:11434/api/generate

Download the model using:

    ollama pull llama3.2:1b

## 8. Audio

The application uses Linux audio utilities such as `aplay` and `arecord`.

The Pokémon performance soundtrack is stored at:

    music/pokemon_song.wav

Verify audio output and microphone input before the final performance.

## 9. Run the Application

After configuring the hardware, Python environment, camera, microphone, audio, and Ollama:

    .venv-vision/bin/python app.py

## 10. Hardware Validation Checklist

Before the final show:

- Confirm PiDog and Robot HAT initialization.
- Test basic robot movement.
- Test supported robot actions.
- Verify camera access and object detection.
- Verify microphone access and Vosk recognition.
- Verify Ollama responses.
- Test speaker output and music playback.
- Run the complete show sequence.

## Important Notes

This guide documents the previously used project configuration. The Raspberry Pi is not currently available for fresh installation verification.

Check hardware-specific package compatibility and device configuration before performing a new installation.
