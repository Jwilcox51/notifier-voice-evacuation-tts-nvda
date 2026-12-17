import os
import ctypes
import ui
from scriptHandler import script
import globalPluginHandler

ADDON_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VOICES = {"notifier": ("Notifier voice evacuation", os.path.join(ADDON_DIR, "samples", "notifier.mp3"))}
_alias = "notifierTTS"

def _play(key):
    name, path = VOICES[key]
    if not os.path.isfile(path):
        ui.message(f"{name} sample not included yet.")
        return
    winmm = ctypes.windll.winmm
    winmm.mciSendStringW(f'close {_alias}', None, 0, None)
    winmm.mciSendStringW(f'open "{path}" type mpegvideo alias {_alias}', None, 0, None)
    winmm.mciSendStringW(f'play {_alias}', None, 0, None)
    ui.message(f"Playing {name}")

class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    @script(description="Play Notifier sample", gesture="kb:NVDA+alt+n")
    def script_notifier(self, gesture): _play("notifier")
    @script(description="Stop sample", gesture="kb:NVDA+alt+0")
    def script_stop(self, gesture):
        ctypes.windll.winmm.mciSendStringW(f'close {_alias}', None, 0, None)
        ui.message("Stopped")
