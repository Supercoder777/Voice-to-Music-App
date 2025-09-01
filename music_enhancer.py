import numpy as np
import librosa
import soundfile as sf
from scipy import signal
import os
import warnings

# Suppress pydub FFmpeg warning
warnings.filterwarnings("ignore", message="Couldn't find ffmpeg or avconv")

from pydub import AudioSegment
from pydub.effects import normalize, compress_dynamic_range


class MusicEnhancer:
    def __init__(self, sample_rate: int = 44100):
        self.sample_rate = sample_rate
    
    def load_audio(self, file_path: str):
        """Load audio file using librosa"""
        try:
            audio, sr = librosa.load(file_path, sr=self.sample_rate)
            return audio, sr
        except Exception as e:
            print(f"Error loading audio: {e}")
            return None, None
    
    def save_audio(self, audio_data: np.ndarray, output_path: str, sample_rate: int = None):
        """Save audio data to file"""
        try:
            sr = sample_rate or self.sample_rate
            sf.write(output_path, audio_data, sr)
            return True
        except Exception as e:
            print(f"Error saving audio: {e}")
            return False
    
    def add_reverb(self, audio: np.ndarray, room_size: float = 0.5, damping: float = 0.5):
        """Add reverb effect to audio"""
        try:
            # Simple reverb using delay and feedback
            delay_samples = int(0.05 * self.sample_rate)  # 50ms delay
            reverb_audio = audio.copy()
            
            for i in range(delay_samples, len(audio)):
                reverb_audio[i] += audio[i - delay_samples] * room_size * damping
            
            # Mix original and reverb
            mixed = audio * 0.7 + reverb_audio * 0.3
            return np.clip(mixed, -1.0, 1.0)
        except Exception as e:
            print(f"Error adding reverb: {e}")
            return audio
    
    def add_echo(self, audio: np.ndarray, delay: float = 0.3, decay: float = 0.5):
        """Add echo effect to audio"""
        try:
            delay_samples = int(delay * self.sample_rate)
            echo_audio = np.zeros_like(audio)
            
            # Add delayed version
            if delay_samples < len(audio):
                echo_audio[delay_samples:] = audio[:-delay_samples] * decay
            
            # Mix original and echo
            mixed = audio + echo_audio
            return np.clip(mixed, -1.0, 1.0)
        except Exception as e:
            print(f"Error adding echo: {e}")
            return audio
    
    def apply_autotune(self, audio: np.ndarray, key: str = 'C'):
        """Apply basic pitch correction (auto-tune effect)"""
        try:
            # Extract pitch using librosa
            pitches, magnitudes = librosa.piptrack(y=audio, sr=self.sample_rate)
            
            # This is a simplified version - real autotune is much more complex
            # For now, we'll apply some basic pitch shifting
            pitch_shifted = librosa.effects.pitch_shift(audio, sr=self.sample_rate, n_steps=0.5)
            
            return pitch_shifted
        except Exception as e:
            print(f"Error applying autotune: {e}")
            return audio
    
    def add_harmony(self, audio: np.ndarray, semitones: list = [4, 7]):
        """Add harmony by pitch shifting"""
        try:
            harmonies = []
            
            for semitone in semitones:
                harmony = librosa.effects.pitch_shift(
                    audio, sr=self.sample_rate, n_steps=semitone
                )
                harmonies.append(harmony * 0.6)  # Increase harmony volume
            
            # Mix original with harmonies - keep original louder
            result = audio * 0.8  # Keep original at 80%
            for harmony in harmonies:
                result += harmony * 0.3  # Add each harmony at 30%
            
            return result
        except Exception as e:
            print(f"Error adding harmony: {e}")
            return audio
    
    def apply_compressor(self, audio: np.ndarray, threshold: float = 0.3, ratio: float = 4.0):
        """Apply dynamic range compression"""
        try:
            # Simple compression
            compressed = np.where(
                np.abs(audio) > threshold,
                np.sign(audio) * (threshold + (np.abs(audio) - threshold) / ratio),
                audio
            )
            return compressed
        except Exception as e:
            print(f"Error applying compression: {e}")
            return audio
    
    def apply_eq(self, audio: np.ndarray, low_gain: float = 1.0, mid_gain: float = 1.0, high_gain: float = 1.0):
        """Apply basic 3-band equalizer"""
        try:
            # Design filters
            nyquist = self.sample_rate / 2
            
            # Low pass for bass (below 500Hz)
            low_cutoff = 500 / nyquist
            b_low, a_low = signal.butter(2, low_cutoff, btype='low')
            low_filtered = signal.filtfilt(b_low, a_low, audio) * low_gain
            
            # Band pass for mids (500Hz - 4kHz)
            mid_low = 500 / nyquist
            mid_high = 4000 / nyquist
            b_mid, a_mid = signal.butter(2, [mid_low, mid_high], btype='band')
            mid_filtered = signal.filtfilt(b_mid, a_mid, audio) * mid_gain
            
            # High pass for treble (above 4kHz)
            high_cutoff = 4000 / nyquist
            b_high, a_high = signal.butter(2, high_cutoff, btype='high')
            high_filtered = signal.filtfilt(b_high, a_high, audio) * high_gain
            
            # Combine bands
            result = low_filtered + mid_filtered + high_filtered
            return np.clip(result, -1.0, 1.0)
        except Exception as e:
            print(f"Error applying EQ: {e}")
            return audio
    
    def enhance_voice_for_music(self, audio: np.ndarray, preset: str = "pop"):
        """Apply a preset enhancement for turning voice into music"""
        try:
            enhanced = audio.copy()
            
            # First, normalize the input audio to ensure good signal level
            max_input = np.max(np.abs(enhanced))
            if max_input > 0:
                enhanced = enhanced / max_input * 0.8  # Normalize to 80% to avoid clipping
            
            if preset == "pop":
                # Pop music enhancement
                enhanced = self.apply_compressor(enhanced, threshold=0.3, ratio=3.0)
                enhanced = self.apply_eq(enhanced, low_gain=1.1, mid_gain=1.2, high_gain=1.0)
                enhanced = self.add_reverb(enhanced, room_size=0.3, damping=0.6)
                
            elif preset == "rock":
                # Rock music enhancement
                enhanced = self.apply_compressor(enhanced, threshold=0.2, ratio=5.0)
                enhanced = self.apply_eq(enhanced, low_gain=1.3, mid_gain=1.1, high_gain=1.2)
                enhanced = self.add_echo(enhanced, delay=0.2, decay=0.4)
                
            elif preset == "jazz":
                # Jazz music enhancement
                enhanced = self.apply_compressor(enhanced, threshold=0.4, ratio=2.5)
                enhanced = self.apply_eq(enhanced, low_gain=1.2, mid_gain=1.0, high_gain=0.9)
                enhanced = self.add_reverb(enhanced, room_size=0.6, damping=0.8)
                
            elif preset == "electronic":
                # Electronic music enhancement
                enhanced = self.apply_compressor(enhanced, threshold=0.2, ratio=6.0)
                enhanced = self.apply_eq(enhanced, low_gain=1.4, mid_gain=0.9, high_gain=1.3)
                enhanced = self.add_echo(enhanced, delay=0.125, decay=0.6)
                enhanced = self.apply_autotune(enhanced)
            
            # Add harmonies for all presets
            enhanced = self.add_harmony(enhanced, semitones=[3, 5, 7])
            
            # Final volume boost and normalization
            enhanced = self.boost_volume(enhanced, gain=2.0)  # Boost by 2x
            enhanced = self.normalize_audio(enhanced)
            
            return enhanced
        except Exception as e:
            print(f"Error enhancing voice: {e}")
            return audio
    
    def boost_volume(self, audio: np.ndarray, gain: float = 2.0):
        """Boost the volume of audio signal"""
        try:
            boosted = audio * gain
            # Prevent clipping
            max_val = np.max(np.abs(boosted))
            if max_val > 1.0:
                boosted = boosted / max_val * 0.95  # Scale down to prevent clipping
            return boosted
        except Exception as e:
            print(f"Error boosting volume: {e}")
            return audio
    
    def normalize_audio(self, audio: np.ndarray, target_level: float = 0.8):
        """Normalize audio to a target level"""
        try:
            max_val = np.max(np.abs(audio))
            if max_val > 0:
                normalized = audio / max_val * target_level
                return normalized
            return audio
        except Exception as e:
            print(f"Error normalizing audio: {e}")
            return audio
    
    def convert_to_mp3(self, input_file: str, output_file: str):
        """Convert audio file to MP3 format with better error handling"""
        try:
            print(f"Converting {input_file} to MP3...")
            
            # Load the audio file
            audio = AudioSegment.from_file(input_file)
            
            # Normalize the audio
            audio = normalize(audio)
            
            # Ensure audio is in the right format
            audio = audio.set_frame_rate(44100)
            audio = audio.set_channels(2)  # Stereo for better compatibility
            
            # Export with specific parameters for better compatibility
            audio.export(
                output_file, 
                format="mp3", 
                bitrate="192k",
                parameters=["-q:a", "2"]  # High quality
            )
            
            # Verify the file was created and has content
            if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
                print(f"MP3 conversion successful: {os.path.basename(output_file)}")
                return True
            else:
                print("MP3 file was not created properly")
                return False
                
        except Exception as e:
            print(f"Error converting to MP3: {e}")
            print("Trying alternative conversion method...")
            
            # Fallback: try with different parameters
            try:
                audio = AudioSegment.from_file(input_file)
                audio = normalize(audio)
                audio.export(output_file, format="mp3")
                
                if os.path.exists(output_file) and os.path.getsize(output_file) > 0:
                    print("Alternative MP3 conversion successful")
                    return True
                else:
                    print("Alternative MP3 conversion also failed")
                    return False
                    
            except Exception as e2:
                print(f"Alternative conversion also failed: {e2}")
                return False
    
    def convert_wav_to_mp3_simple(self, wav_file: str, mp3_file: str):
        """Simple WAV to MP3 conversion using soundfile and basic encoding"""
        try:
            import wave
            import struct
            
            # Read WAV file manually
            with wave.open(wav_file, 'rb') as wav:
                frames = wav.readframes(-1)
                sound_info = (wav.getnchannels(), wav.getsampwidth(), wav.getframerate())
            
            # Convert to AudioSegment
            audio = AudioSegment(
                frames,
                frame_rate=sound_info[2],
                sample_width=sound_info[1],
                channels=sound_info[0]
            )
            
            # Export as MP3
            audio.export(mp3_file, format="mp3", bitrate="192k")
            return True
            
        except Exception as e:
            print(f"Simple conversion failed: {e}")
            return False
