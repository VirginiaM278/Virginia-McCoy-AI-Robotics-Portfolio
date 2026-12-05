"""
PiDog Final Show - Music Player
Supports playback tracking and natural music completion.
"""

import os
import platform
import subprocess
import time
import wave


class MusicPlayer:

    def __init__(self):
        self.process = None
        self.simulation = platform.system() == "Windows"
        self.duration = None
        self.started_at = None

    def play(self, music_file):

        if not os.path.exists(music_file):
            print(f"Music file not found: {music_file}")
            return False

        try:
            with wave.open(music_file, "rb") as audio:
                self.duration = (
                    audio.getnframes() / audio.getframerate()
                )
        except Exception:
            self.duration = None

        if self.simulation:
            print(f"[SIMULATION] Playing: {os.path.basename(music_file)}")
            return False

        try:
            self.process = subprocess.Popen(
                ["aplay", "-q", music_file]
            )
            self.started_at = time.monotonic()

            print(
                f"Playing: {os.path.basename(music_file)} "
                f"({self.duration:.2f}s)"
                if self.duration is not None
                else f"Playing: {os.path.basename(music_file)}"
            )

            return True

        except Exception as error:
            print(f"Music playback error: {error}")
            self.process = None
            return False

    def is_playing(self):

        return (
            self.process is not None
            and self.process.poll() is None
        )

    def remaining(self):

        if not self.is_playing():
            return 0

        if self.duration is None or self.started_at is None:
            return None

        elapsed = time.monotonic() - self.started_at
        return max(0, self.duration - elapsed)

    def wait_until_remaining(self, seconds):

        if self.simulation or not self.is_playing():
            return

        print(f"Waiting for the final {seconds} seconds of music...")

        while self.is_playing():
            remaining = self.remaining()

            if remaining is None or remaining <= seconds:
                break

            time.sleep(0.1)

    def wait_until_finished(self):

        if self.simulation:
            return

        if self.process is not None:
            self.process.wait()
            self.process = None

    def stop(self):

        if self.simulation:
            return

        if self.process is not None:

            if self.process.poll() is None:
                self.process.terminate()

                try:
                    self.process.wait(timeout=2)
                except subprocess.TimeoutExpired:
                    self.process.kill()
                    self.process.wait()

            self.process = None
