import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import time

# Import warning suppression first
import suppress_warnings

from audio_recorder import AudioRecorder
from elevenlabs_client import ElevenLabsAPI
from music_enhancer import MusicEnhancer


class VoiceToMusicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice to Music App - ElevenLabs Enhanced")
        self.root.geometry("800x600")
        
        # Initialize components
        self.recorder = AudioRecorder()
        self.elevenlabs = ElevenLabsAPI()
        self.enhancer = MusicEnhancer()
        
        # Recording state
        self.is_recording = False
        self.recorded_audio = None
        self.recording_time = 0
        
        # File paths
        self.current_recording_path = None
        self.enhanced_audio_path = None
        
        self.create_widgets()
        self.check_api_key()
        self.refresh_microphones()  # Load available microphones
        
    def refresh_microphones(self):
        """Refresh the list of available microphones"""
        devices = self.recorder.get_recording_devices()
        
        if devices:
            # Create display strings for the combobox
            device_options = []
            self.device_map = {}  # Map display string to device index
            
            for device in devices:
                display_name = f"[{device['type']}] {device['name']}"
                device_options.append(display_name)
                self.device_map[display_name] = device['index']
            
            self.mic_combo['values'] = device_options
            
            # Auto-select built-in microphone if available
            builtin_devices = [d for d in devices if d['is_builtin']]
            if builtin_devices:
                builtin_name = f"[{builtin_devices[0]['type']}] {builtin_devices[0]['name']}"
                self.mic_var.set(builtin_name)
                self.recorder.set_device(builtin_devices[0]['index'])
                self.log(f"Auto-selected built-in microphone: {builtin_devices[0]['name']}")
            else:
                # Select first available device
                if device_options:
                    self.mic_var.set(device_options[0])
                    self.recorder.set_device(devices[0]['index'])
        else:
            self.mic_combo['values'] = ["No microphones found"]
            self.log("No microphones detected")
    
    def on_microphone_changed(self, event=None):
        """Handle microphone selection change"""
        selected = self.mic_var.get()
        if selected in self.device_map:
            device_id = self.device_map[selected]
            self.recorder.set_device(device_id)
            self.log(f"Microphone changed to: {selected}")
        
    def create_widgets(self):
        """Create the GUI widgets"""
        # Main title
        title_label = tk.Label(
            self.root, 
            text="🎵 Voice to Music App 🎵", 
            font=("Arial", 20, "bold")
        )
        title_label.pack(pady=10)
        
        # API Key frame
        api_frame = ttk.Frame(self.root)
        api_frame.pack(pady=10, padx=20, fill='x')
        
        ttk.Label(api_frame, text="ElevenLabs API Key:").pack(side='left')
        self.api_key_var = tk.StringVar()
        self.api_key_entry = ttk.Entry(
            api_frame, 
            textvariable=self.api_key_var, 
            show="*", 
            width=40
        )
        self.api_key_entry.pack(side='left', padx=(10, 10))
        
        ttk.Button(
            api_frame, 
            text="Set API Key", 
            command=self.set_api_key
        ).pack(side='left')
        
        # Recording section
        record_frame = ttk.LabelFrame(self.root, text="Recording")
        record_frame.pack(pady=10, padx=20, fill='x')
        
        # Microphone selection
        mic_frame = ttk.Frame(record_frame)
        mic_frame.pack(pady=5, fill='x')
        
        ttk.Label(mic_frame, text="Microphone:").pack(side='left')
        self.mic_var = tk.StringVar()
        self.mic_combo = ttk.Combobox(
            mic_frame, 
            textvariable=self.mic_var,
            state="readonly",
            width=50
        )
        self.mic_combo.pack(side='left', padx=10, fill='x', expand=True)
        self.mic_combo.bind('<<ComboboxSelected>>', self.on_microphone_changed)
        
        ttk.Button(
            mic_frame,
            text="🔄 Refresh",
            command=self.refresh_microphones
        ).pack(side='right', padx=5)
        
        # Recording controls
        controls_frame = ttk.Frame(record_frame)
        controls_frame.pack(pady=10)
        
        self.record_button = ttk.Button(
            controls_frame, 
            text="🎤 Start Recording", 
            command=self.toggle_recording,
            style="Accent.TButton"
        )
        self.record_button.pack(side='left', padx=5)
        
        self.save_button = ttk.Button(
            controls_frame, 
            text="💾 Save Recording", 
            command=self.save_recording,
            state='disabled'
        )
        self.save_button.pack(side='left', padx=5)
        
        # Recording status
        self.status_var = tk.StringVar(value="Ready to record...")
        status_label = ttk.Label(record_frame, textvariable=self.status_var)
        status_label.pack(pady=5)
        
        # Time display
        self.time_var = tk.StringVar(value="00:00")
        time_label = ttk.Label(
            record_frame, 
            textvariable=self.time_var, 
            font=("Arial", 16, "bold")
        )
        time_label.pack(pady=5)
        
        # Enhancement section
        enhance_frame = ttk.LabelFrame(self.root, text="Music Enhancement")
        enhance_frame.pack(pady=10, padx=20, fill='both', expand=True)
        
        # Preset selection
        preset_frame = ttk.Frame(enhance_frame)
        preset_frame.pack(pady=10)
        
        ttk.Label(preset_frame, text="Music Style:").pack(side='left')
        self.preset_var = tk.StringVar(value="pop")
        preset_combo = ttk.Combobox(
            preset_frame, 
            textvariable=self.preset_var,
            values=["pop", "rock", "jazz", "electronic"],
            state="readonly"
        )
        preset_combo.pack(side='left', padx=10)
        
        # Enhancement buttons
        button_frame = ttk.Frame(enhance_frame)
        button_frame.pack(pady=10)
        
        self.enhance_button = ttk.Button(
            button_frame, 
            text="✨ Enhance with ElevenLabs", 
            command=self.enhance_with_elevenlabs,
            state='disabled'
        )
        self.enhance_button.pack(side='left', padx=5)
        
        self.music_button = ttk.Button(
            button_frame, 
            text="🎵 Convert to Music", 
            command=self.convert_to_music,
            state='disabled'
        )
        self.music_button.pack(side='left', padx=5)
        
        # Progress bar
        self.progress = ttk.Progressbar(
            enhance_frame, 
            mode='indeterminate'
        )
        self.progress.pack(pady=10, padx=20, fill='x')
        
        # Output section
        output_frame = ttk.LabelFrame(self.root, text="Output")
        output_frame.pack(pady=10, padx=20, fill='x')
        
        output_buttons = ttk.Frame(output_frame)
        output_buttons.pack(pady=10)
        
        self.play_button = ttk.Button(
            output_buttons, 
            text="▶️ Play Result", 
            command=self.play_result,
            state='disabled'
        )
        self.play_button.pack(side='left', padx=5)
        
        self.export_button = ttk.Button(
            output_buttons, 
            text="📁 Export", 
            command=self.export_result,
            state='disabled'
        )
        self.export_button.pack(side='left', padx=5)
        
        # Log area
        log_frame = ttk.LabelFrame(self.root, text="Activity Log")
        log_frame.pack(pady=10, padx=20, fill='both', expand=True)
        
        self.log_text = tk.Text(log_frame, height=8, wrap='word')
        scrollbar = ttk.Scrollbar(log_frame, orient='vertical', command=self.log_text.yview)
        self.log_text.configure(yscrollcommand=scrollbar.set)
        
        self.log_text.pack(side='left', fill='both', expand=True)
        scrollbar.pack(side='right', fill='y')
        
    def log(self, message):
        """Add message to log"""
        timestamp = time.strftime("%H:%M:%S")
        self.log_text.insert('end', f"[{timestamp}] {message}\n")
        self.log_text.see('end')
        self.root.update_idletasks()
    
    def check_api_key(self):
        """Check if API key is available"""
        api_key = os.getenv('ELEVENLABS_API_KEY')
        if api_key and api_key != 'your_elevenlabs_api_key_here':
            self.api_key_var.set(api_key)
            self.elevenlabs.api_key = api_key
            self.log("API key loaded from environment")
        else:
            self.log("Please set your ElevenLabs API key")
    
    def set_api_key(self):
        """Set the API key"""
        api_key = self.api_key_var.get().strip()
        if api_key:
            self.elevenlabs.api_key = api_key
            self.log("API key updated")
        else:
            messagebox.showerror("Error", "Please enter a valid API key")
    
    def update_timer(self):
        """Update recording timer"""
        if self.is_recording:
            self.recording_time += 1
            minutes = self.recording_time // 60
            seconds = self.recording_time % 60
            self.time_var.set(f"{minutes:02d}:{seconds:02d}")
            self.root.after(1000, self.update_timer)
    
    def toggle_recording(self):
        """Start or stop recording"""
        if not self.is_recording:
            self.start_recording()
        else:
            self.stop_recording()
    
    def start_recording(self):
        """Start recording audio"""
        self.is_recording = True
        self.recording_time = 0
        self.record_button.config(text="⏹️ Stop Recording")
        self.save_button.config(state='disabled')
        
        def recording_callback(message):
            self.status_var.set(message)
            self.log(message)
        
        success = self.recorder.start_recording(recording_callback)
        if success:
            self.update_timer()
            self.log("Recording started...")
        else:
            self.is_recording = False
            self.record_button.config(text="🎤 Start Recording")
            messagebox.showerror("Error", "Failed to start recording")
    
    def stop_recording(self):
        """Stop recording audio"""
        self.is_recording = False
        self.record_button.config(text="🎤 Start Recording")
        
        def stop_callback(message):
            self.status_var.set(message)
            self.log(message)
        
        self.recorded_audio = self.recorder.stop_recording(stop_callback)
        
        if self.recorded_audio is not None:
            self.save_button.config(state='normal')
            self.log(f"Recording completed: {len(self.recorded_audio)} samples")
            self.status_var.set("Recording completed - ready to save")
        else:
            self.log("No audio data recorded")
    
    def save_recording(self):
        """Save the recorded audio"""
        if self.recorded_audio is None:
            messagebox.showerror("Error", "No recording to save")
            return
        
        filename = f"recording_{int(time.time())}.wav"
        filepath = os.path.join(os.getcwd(), filename)
        
        success = self.recorder.save_recording(filepath, self.recorded_audio)
        if success:
            self.current_recording_path = filepath
            self.enhance_button.config(state='normal')
            self.music_button.config(state='normal')
            self.log(f"Recording saved: {filename}")
            self.status_var.set("Recording saved - ready for enhancement")
        else:
            messagebox.showerror("Error", "Failed to save recording")
    
    def enhance_with_elevenlabs(self):
        """Enhance audio using ElevenLabs API"""
        if not self.current_recording_path:
            messagebox.showerror("Error", "No recording to enhance")
            return
        
        if not self.elevenlabs.api_key:
            messagebox.showerror("Error", "Please set your ElevenLabs API key")
            return
        
        def enhance_thread():
            try:
                self.progress.start()
                self.enhance_button.config(state='disabled')
                self.log("Starting ElevenLabs enhancement...")
                
                # Get available voices
                voices = self.elevenlabs.get_voices()
                if not voices.get('voices'):
                    self.log("No voices available from ElevenLabs")
                    return
                
                # Use first available voice for enhancement
                voice_id = voices['voices'][0]['voice_id']
                
                # Try speech-to-speech enhancement
                output_file = f"enhanced_{int(time.time())}.mp3"
                success = self.elevenlabs.speech_to_speech(
                    self.current_recording_path, 
                    voice_id, 
                    output_file
                )
                
                if success:
                    self.enhanced_audio_path = output_file
                    self.play_button.config(state='normal')
                    self.export_button.config(state='normal')
                    self.log("ElevenLabs enhancement completed")
                else:
                    self.log("ElevenLabs enhancement failed")
                
            except Exception as e:
                self.log(f"Enhancement error: {e}")
            finally:
                self.progress.stop()
                self.enhance_button.config(state='normal')
        
        threading.Thread(target=enhance_thread, daemon=True).start()
    
    def convert_to_music(self):
        """Convert voice to music using local enhancement"""
        if not self.current_recording_path:
            messagebox.showerror("Error", "No recording to convert")
            return
        
        def convert_thread():
            try:
                self.progress.start()
                self.music_button.config(state='disabled')
                self.log("Converting voice to music...")
                
                # Load audio
                audio, sr = self.enhancer.load_audio(self.current_recording_path)
                if audio is None:
                    self.log("Failed to load audio file")
                    return
                
                # Apply music enhancement
                preset = self.preset_var.get()
                enhanced_audio = self.enhancer.enhance_voice_for_music(audio, preset)
                
                # Save enhanced audio
                output_file = f"music_{preset}_{int(time.time())}.wav"
                success = self.enhancer.save_audio(enhanced_audio, output_file, sr)
                
                if success:
                    # Convert to MP3 with improved method
                    mp3_file = output_file.replace('.wav', '.mp3')
                    self.log("Converting to MP3 format...")
                    
                    mp3_success = self.enhancer.convert_to_mp3(output_file, mp3_file)
                    
                    if mp3_success and os.path.exists(mp3_file) and os.path.getsize(mp3_file) > 0:
                        self.enhanced_audio_path = mp3_file
                        self.log(f"MP3 conversion successful: {os.path.basename(mp3_file)}")
                    else:
                        # Fallback to WAV if MP3 conversion fails
                        self.enhanced_audio_path = output_file
                        self.log("MP3 conversion failed, using WAV format")
                    
                    self.play_button.config(state='normal')
                    self.export_button.config(state='normal')
                    self.log(f"Music conversion completed: {preset} style")
                else:
                    self.log("Music conversion failed")
                
            except Exception as e:
                self.log(f"Conversion error: {e}")
            finally:
                self.progress.stop()
                self.music_button.config(state='normal')
        
        threading.Thread(target=convert_thread, daemon=True).start()
    
    def play_result(self):
        """Play the enhanced audio result"""
        if not self.enhanced_audio_path or not os.path.exists(self.enhanced_audio_path):
            messagebox.showerror("Error", "No enhanced audio to play")
            return
        
        try:
            # Use system default audio player
            os.startfile(self.enhanced_audio_path)
            self.log(f"Playing: {os.path.basename(self.enhanced_audio_path)}")
        except Exception as e:
            self.log(f"Error playing audio: {e}")
            messagebox.showerror("Error", f"Could not play audio: {e}")
    
    def export_result(self):
        """Export the enhanced audio to a chosen location"""
        if not self.enhanced_audio_path or not os.path.exists(self.enhanced_audio_path):
            messagebox.showerror("Error", "No enhanced audio to export")
            return
        
        file_extension = os.path.splitext(self.enhanced_audio_path)[1]
        export_path = filedialog.asksaveasfilename(
            title="Export Enhanced Audio",
            defaultextension=file_extension,
            filetypes=[
                ("Audio Files", "*.mp3 *.wav *.m4a"),
                ("MP3 Files", "*.mp3"),
                ("WAV Files", "*.wav"),
                ("All Files", "*.*")
            ]
        )
        
        if export_path:
            try:
                import shutil
                shutil.copy2(self.enhanced_audio_path, export_path)
                self.log(f"Audio exported to: {export_path}")
                messagebox.showinfo("Success", f"Audio exported successfully to:\n{export_path}")
            except Exception as e:
                self.log(f"Export error: {e}")
                messagebox.showerror("Error", f"Failed to export audio: {e}")


def main():
    root = tk.Tk()
    app = VoiceToMusicApp(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()


if __name__ == "__main__":
    main()
