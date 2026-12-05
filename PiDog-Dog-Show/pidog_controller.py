"""
PiDog Final Show - Hardware Controller

Supports two modes:

1. SIMULATION MODE
   Used when PiDog hardware is not available.

2. HARDWARE MODE
   Used automatically when running on a Raspberry Pi
   with the SunFounder PiDog library available.
"""

import platform
import subprocess
import time


class PiDogController:

    def __init__(self, simulation=None):

        self.dog = None
        self.connected = False

        # Automatically determine the operating mode.
        if simulation is None:

            simulation = platform.system() == "Windows"

        self.simulation = simulation

        # =============================================
        # SIMULATION MODE
        # =============================================

        if self.simulation:

            print("\n" + "=" * 55)
            print("🐶 PIDOG SIMULATION MODE")
            print("=" * 55)
            print("No physical PiDog hardware is being used.")
            print("Actions will be displayed in the terminal.\n")

            return

        # =============================================
        # HARDWARE MODE
        # =============================================

        try:

            from pidog import Pidog

            print("🐶 Connecting to PiDog hardware...")

            self.dog = Pidog()

            self.connected = True

            print("✅ PiDog connected successfully.")

        except Exception as error:

            print(
                f"⚠️ PiDog connection failed: {error}"
            )

            print(
                "🔄 Switching to SIMULATION MODE."
            )

            self.simulation = True
            self.connected = False


    # =================================================
    # INTERNAL HELPERS
    # =================================================

    def _simulate(self, action):

        print(f"🐶 [SIMULATION] {action}")


    def pause(self, seconds):

        if self.simulation:

            print(
                f"⏳ [SIMULATION] Pause {seconds} seconds"
            )

        time.sleep(seconds)


    # =================================================
    # GENERAL ACTION
    # =================================================

    def action(self, name, speed=120, step_count=1):

        if self.simulation:

            self._simulate(
                f"Action: {name} | "
                f"Speed={speed} | "
                f"Steps={step_count}"
            )

            return

        try:

            print(
                f"🐶 Performing action: {name}"
            )

            self.dog.do_action(
                name,
                speed=speed,
                step_count=step_count
            )

            self.dog.wait_all_done()

        except Exception as error:

            print(
                f"⚠️ Action error ({name}): {error}"
            )


    # =================================================
    # SAFE POSTURES
    # =================================================

    def stand(self, speed=120):

        self.action(
            "stand",
            speed=speed
        )


    def lie_down(self, speed=100):

        self.action(
            "lie",
            speed=speed
        )


    def sit(self, speed=120):

        self.action(
            "sit",
            speed=speed
        )


    def stop(self):

        if self.simulation:

            self._simulate("STOP")

            return

        try:

            self.dog.wait_all_done()

            print("🛑 PiDog stopped.")

        except Exception as error:

            print(
                f"⚠️ Stop error: {error}"
            )


    # =================================================
    # MOVEMENT
    # =================================================

    def forward(self, steps=1, speed=100):

        self.action(
            "forward",
            speed=speed,
            step_count=steps
        )


    def backward(self, steps=1, speed=100):

        self.action(
            "backward",
            speed=speed,
            step_count=steps
        )


    def turn_left(self, steps=1, speed=100):

        self.action(
            "turn_left",
            speed=speed,
            step_count=steps
        )


    def turn_right(self, steps=1, speed=100):

        self.action(
            "turn_right",
            speed=speed,
            step_count=steps
        )


    # =================================================
    # SPECIAL ACTIONS
    # =================================================

    def _run_preset(self, name, **kwargs):

        allowed = {
            "high_five", "hand_shake", "bark", "howling",
            "scratch", "push_up", "stretch", "shake_head"
        }

        if name not in allowed:
            print(f"Blocked unsupported preset: {name}")
            return False

        if self.simulation:
            self._simulate(f"Preset trick: {name} | {kwargs}")
            return True

        try:
            from pidog import preset_actions

            print(f"🐶 Performing trick: {name}")
            routine = getattr(preset_actions, name)
            routine(self.dog, **kwargs)
            self.dog.wait_all_done()
            return True

        except Exception as error:
            print(f"⚠️ Preset trick error ({name}): {error}")
            return False


    def push_up(self, speed=80, repetitions=1):

        # The preset routine performs one push-up sequence.
        for _ in range(max(1, min(int(repetitions), 2))):
            if not self._run_preset(
                "push_up",
                speed=max(40, min(int(speed), 100))
            ):
                return False
        return True


    def high_five(self):

        return self._run_preset("high_five")


    def hand_shake(self):

        return self._run_preset("hand_shake")


    def bark(self, volume=80):

        return self._run_preset(
            "bark",
            volume=max(0, min(int(volume), 100))
        )


    def howl(self, volume=80):

        return self._run_preset(
            "howling",
            volume=max(0, min(int(volume), 100))
        )


    def scratch(self):

        return self._run_preset("scratch")


    def stretch(self):

        return self._run_preset("stretch")


    def shake_head(self):

        return self._run_preset("shake_head")


    # =================================================
    # HEAD MOVEMENT
    # =================================================

    def head_move(
        self,
        yaw=0,
        roll=0,
        pitch=0,
        speed=120
    ):

        if self.simulation:

            self._simulate(
                f"Head → "
                f"Yaw={yaw}, "
                f"Roll={roll}, "
                f"Pitch={pitch}, "
                f"Speed={speed}"
            )

            return

        try:

            # Use the PiDog head movement API.
            self.dog.head_move(
                [[yaw, roll, pitch]],
                immediately=True,
                speed=speed
            )

            self.dog.wait_all_done()

        except Exception as error:

            print(
                f"⚠️ Head movement error: {error}"
            )


    # =================================================
    # TAIL MOVEMENT
    # =================================================

    def wag_tail(self, count=3, speed=120):

        self.action(
            "wag_tail",
            speed=speed,
            step_count=count
        )


    # =================================================
    # RGB LIGHTS
    # =================================================

    def set_light(self, color="blue", bps=2):

        if self.simulation:

            self._simulate(
                f"RGB Light → "
                f"Color={color}, "
                f"Speed={bps}"
            )

            return

        try:

            self.dog.rgb_strip.set_mode(
                "breath",
                color,
                bps=bps
            )

        except Exception as error:

            print(
                f"⚠️ RGB light error: {error}"
            )


    # =================================================
    # TEXT TO SPEECH
    # =================================================

    def speak(self, text):

        if not text:

            return

        print(f"🔊 PiDog: {text}")

        # In simulation mode, we only display speech.
        if self.simulation:

            return

        try:

            subprocess.run(
                [
                    "espeak",
                    "-s",
                    "145",
                    text
                ],
                check=False
            )

        except Exception as error:

            print(
                f"⚠️ Speech error: {error}"
            )


    # =================================================
    # STATUS
    # =================================================

    def is_connected(self):

        return self.connected


    # =================================================
    # CLEANUP
    # =================================================

    def close(self):

        if self.simulation:

            print(
                "\n🐶 Simulation finished."
            )

            return

        if self.connected and self.dog:

            print(
                "\n🐶 Closing PiDog connection..."
            )

            try:

                self.dog.close()

                print(
                    "✅ PiDog disconnected safely."
                )

            except Exception as error:

                print(
                    f"⚠️ Cleanup error: {error}"
                )

            finally:

                self.connected = False
                self.dog = None

#test

if __name__ == "__main__":

    dog = PiDogController()

    dog.speak("Hello. I am PiDog.")

    dog.set_light("blue")

    dog.head_move(
        yaw=20,
        pitch=10
    )

    dog.wag_tail(count=2)

    dog.lie_down()

    dog.close()