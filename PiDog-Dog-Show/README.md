# PiDog Final Show — ITAI 2374

 By:
 - Tien Manh Nguyen
 - Cuong Dang
 - Virginia Mccoy

An interactive robotics project built with Raspberry Pi 5 and the SunFounder PiDog platform.

## Overview
This project combines robot movement, computer vision, offline speech recognition, and a locally hosted AI assistant into one interactive final-show application.

## Features
- PiDog movement, postures, and predefined actions.
- Coordinated performance with Pokémon-themed music.
- Camera-based object detection using LiteRT.
- Offline speech recognition using Vosk.
- Conversational AI using Ollama and Llama 3.2 1B.
- Text-to-speech responses.
- Predefined voice-command handlers for supported robot actions.

## Technology Stack
Python, Raspberry Pi 5, SunFounder PiDog, Robot HAT, Picamera2, OpenCV, NumPy, LiteRT, Vosk, Ollama, and Llama 3.2 1B.

## Project Structure
- `app.py` — Application entry point.
- `pidog_controller.py` — Robot control.
- `ai/` — Ollama integration.
- `audio/` — Speech recognition and music playback.
- `shows/` — Introduction, Pokémon performance, camera demonstration, AI Q&A, and conclusion.
- `vision/` — Object detection.
- `models/` — Vosk speech model.
- `music/` — Performance soundtrack.

## Architecture
Camera → LiteRT → Object Detection Results

Microphone → Vosk → AI Assistant → Ollama

Python Application → PiDog Controller → Robot HAT → Servos

Music Player → Audio Output

## Running the Application
On the configured Raspberry Pi:

    cd ~/PIDOG-FINAL-SHOW
    .venv-vision/bin/python app.py

## AI and Vision
LiteRT performs camera-based object detection. Python processes detection results and generates factual descriptions.

Ollama with Llama 3.2 1B generates conversational responses using available vision context.

Voice commands are mapped through predefined Python handlers. The language model does not directly execute arbitrary robot commands.

## Hardware Requirements
- Raspberry Pi 5
- SunFounder PiDog and compatible Robot HAT
- Compatible camera and microphone
- Speaker or audio output

## Project Purpose
This project demonstrates the integration of robotics, computer vision, speech recognition, and locally hosted language models for ITAI 2374.

## Setup
See `SETUP.md` for Raspberry Pi installation and hardware configuration notes.

## Development Status
This repository contains selected project source files and supporting assets. Hardware-specific runtime testing must be performed on the target Raspberry Pi.

## License
Review the licenses and permissions of included software, models, and media before redistribution.
