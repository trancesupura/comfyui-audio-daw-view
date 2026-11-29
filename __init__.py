from .audio_daw_waveform import AudioDawWaveform

NODE_CLASS_MAPPINGS = {
    "AudioDawWaveform": AudioDawWaveform
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "AudioDawWaveform": "Audio Waveform DAW View"
}

__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]