# Voice to Music App 🎵

Transform your voice into music using AI-powered enhancement and local audio processing!

## ✨ Features

- **🎤 Voice Recording** - High-quality audio recording from your microphone
- **🤖 AI Enhancement** - ElevenLabs API integration for professional voice enhancement
- **🎵 Music Transformation** - Convert voice into different musical styles:
  - Pop - Balanced, radio-ready sound
  - Rock - Heavy compression with attitude  
  - Jazz - Warm, spacious reverb
  - Electronic - Auto-tune and digital effects
- **🎚️ Audio Effects** - Reverb, echo, harmony, compression, and EQ
- **🎧 Smart Microphone Detection** - Automatically finds and prioritizes built-in microphones
- **💾 Multiple Formats** - Export as WAV or MP3
- **🖥️ User-Friendly GUI** - Intuitive interface with real-time feedback

## 🚀 Quick Start

### Prerequisites

- Python 3.7+
- Microphone for recording
- Internet connection for ElevenLabs API (optional)
- ElevenLabs API key (free tier available)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Supercoder777/Voice-to-Music-App.git
   cd Voice-to-Music-App
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your ElevenLabs API key**:
   - Sign up at [ElevenLabs](https://elevenlabs.io/) (free tier available)
   - Copy your API key
   - Create a `.env` file:
     ```
     ELEVENLABS_API_KEY=your_api_key_here
     ```

### Running the App

**Option 1: Easy Start (Windows)**
```bash
# Double-click start_app.bat
```

**Option 2: Python Command**
```bash
python launch_app.py
```

**Option 3: Direct Launch**
```bash
python main.py
```

## 🎯 How to Use

1. **Select Microphone** - Choose your preferred microphone from the dropdown (built-in mics are prioritized)
2. **Record Voice** - Click "🎤 Start Recording" and speak clearly
3. **Save Recording** - Click "💾 Save Recording" when done
4. **Choose Enhancement**:
   - **✨ ElevenLabs Enhancement** - AI-powered voice improvement
   - **🎵 Local Music Conversion** - Apply music effects and styles
5. **Select Style** - Choose from Pop, Rock, Jazz, or Electronic
6. **Export Results** - Save your enhanced audio

## 🛠️ Technical Details

### Architecture

- **`main.py`** - GUI application with tkinter
- **`audio_recorder.py`** - Voice recording functionality
- **`elevenlabs_client.py`** - ElevenLabs API integration
- **`music_enhancer.py`** - Local audio processing and effects
- **`launch_app.py`** - Clean launcher with warning suppression

### Audio Processing Pipeline

1. **Recording** → Microphone input via sounddevice
2. **Enhancement** → ElevenLabs API or local processing
3. **Effects** → Reverb, echo, harmony, compression, EQ
4. **Export** → WAV/MP3 output with proper normalization

## 🔧 Troubleshooting

### No Audio Recorded
- Check microphone permissions in Windows settings
- Select correct microphone from dropdown
- Run `python select_microphone.py` to test devices

### Silent Output Files
- Run `python check_audio_levels.py` to diagnose
- Try different music presets
- Check original recording volume

### API Issues
- Verify ElevenLabs API key in `.env` file
- Check internet connection
- Monitor API usage limits

## 📦 Dependencies

- **sounddevice** - Audio recording
- **numpy** - Audio data processing
- **scipy** - Signal processing and filters
- **librosa** - Advanced audio analysis
- **pydub** - Audio format conversion
- **requests** - ElevenLabs API communication
- **tkinter** - GUI interface (built into Python)

## 🎵 Audio Effects Explained

- **Reverb** - Adds spatial depth and ambiance
- **Echo** - Creates delayed repetitions
- **Harmony** - Pitch-shifted vocal layers
- **Compression** - Evens out volume levels
- **EQ** - Frequency-based tone shaping
- **Auto-tune** - Pitch correction for electronic style

## 🔒 Privacy & Security

- API keys stored locally in `.env` file
- No audio data sent to servers except ElevenLabs (when used)
- Local processing option available for privacy
- All recordings saved locally

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [ElevenLabs](https://elevenlabs.io/) for AI voice enhancement
- [Librosa](https://librosa.org/) for audio processing tools
- Python audio community for excellent libraries

## 🐛 Known Issues

- MP3 conversion requires FFmpeg for true MP3 format
- Some microphones may need manual selection
- Large audio files may take time to process

## 🔮 Future Features

- [ ] Real-time audio effects preview
- [ ] Batch processing multiple recordings
- [ ] Custom audio effect presets
- [ ] MIDI export functionality
- [ ] Advanced pitch correction
- [ ] Multi-track harmony generation

---

**Made with ❤️ for music creators and voice artists**

*Transform your voice into music and unleash your creativity!* 🎤➡️🎵
