import sounddevice as sd
import numpy as np
import wave
import threading
import time
from typing import Optional, Callable


class AudioRecorder:
    def __init__(self, sample_rate: int = 44100, channels: int = 1, device_id: Optional[int] = None):
        self.sample_rate = sample_rate
        self.channels = channels
        self.device_id = device_id  # None means use default device
        self.recording = False
        self.audio_data = []
        self.stream = None
        
    def start_recording(self, callback: Optional[Callable] = None):
        """Start recording audio from the microphone"""
        if self.recording:
            return False
            
        self.recording = True
        self.audio_data = []
        
        def audio_callback(indata, frames, time, status):
            if status:
                print(f"Audio callback status: {status}")
            if self.recording:
                self.audio_data.extend(indata.copy())
        
        try:
            self.stream = sd.InputStream(
                samplerate=self.sample_rate,
                channels=self.channels,
                callback=audio_callback,
                dtype=np.float32,
                device=self.device_id  # Use specified device or default
            )
            self.stream.start()
            
            if callback:
                callback("Recording started...")
            
            return True
        except Exception as e:
            print(f"Error starting recording: {e}")
            self.recording = False
            return False
    
    def stop_recording(self, callback: Optional[Callable] = None):
        """Stop recording and return the audio data"""
        if not self.recording:
            return None
            
        self.recording = False
        
        if self.stream:
            self.stream.stop()
            self.stream.close()
            self.stream = None
        
        if callback:
            callback("Recording stopped...")
            
        if len(self.audio_data) > 0:
            return np.array(self.audio_data)
        return None
    
    def save_recording(self, filename: str, audio_data: np.ndarray):
        """Save the recorded audio to a WAV file"""
        try:
            # Normalize audio data
            audio_data = np.clip(audio_data, -1.0, 1.0)
            
            # Convert to 16-bit integers
            audio_data_int16 = (audio_data * 32767).astype(np.int16)
            
            with wave.open(filename, 'w') as wf:
                wf.setnchannels(self.channels)
                wf.setsampwidth(2)  # 16 bits = 2 bytes
                wf.setframerate(self.sample_rate)
                wf.writeframes(audio_data_int16.tobytes())
            
            return True
        except Exception as e:
            print(f"Error saving recording: {e}")
            return False
    
    def get_recording_devices(self):
        """Get available recording devices"""
        try:
            devices = sd.query_devices()
            input_devices = []
            
            for i, device in enumerate(devices):
                if device['max_input_channels'] > 0:
                    # Check if it's a built-in microphone vs headset
                    device_name = device['name'].lower()
                    device_type = "Built-in"
                    if any(keyword in device_name for keyword in ['headset', 'headphone', 'jabra', 'bluetooth']):
                        device_type = "Headset/External"
                    
                    input_devices.append({
                        'index': i,
                        'name': device['name'],
                        'channels': device['max_input_channels'],
                        'type': device_type,
                        'is_builtin': device_type == "Built-in"
                    })
            
            # Sort so built-in devices come first
            input_devices.sort(key=lambda x: (not x['is_builtin'], x['name']))
            return input_devices
        except Exception as e:
            print(f"Error getting devices: {e}")
            return []
    
    def set_device(self, device_id: int):
        """Set the recording device"""
        self.device_id = device_id
    
    def is_recording(self):
        """Check if currently recording"""
        return self.recording
