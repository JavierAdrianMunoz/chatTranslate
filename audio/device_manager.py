import sounddevice as sd
import soundcard as sc


class DeviceManager:

    @staticmethod
    def get_microphones():

        devices = []

        for device in sd.query_devices():

            if device["max_input_channels"] > 0:

                devices.append(
                    device["name"]
                )

        return devices

    @staticmethod
    def get_loopbacks():

        devices = []

        for mic in sc.all_microphones(
            include_loopback=True
        ):

            if "Loopback" in str(mic):

                devices.append(
                    str(mic)
                )

        return devices