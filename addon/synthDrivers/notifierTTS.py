# "Notifier Voice Evacuation TTS" NVDA synthesizer driver
# Based on NVDA Add-on Store synthesizer structure: addon/synthDrivers, SynthDriver base.
# Voice-only, no fallback. Unknown words are missing until training is complete.
try:
    from synthDriverHandler import SynthDriver, VoiceInfo
    from speech.commands import IndexCommand
except Exception:
    SynthDriver = object

class SynthDriver(SynthDriver):
    name = "notifierTTS"
    description = "Notifier Voice Evacuation TTS"
    supportedSettings = ()
    @classmethod
    def check(cls):
        return True
    def __init__(self):
        self._voice = "default"
    def speak(self, speechSequence):
        # TODO: route text to trained clip-combining engine, one voice at a time.
        pass
    def cancel(self):
        pass
    def pause(self, switch):
        pass
