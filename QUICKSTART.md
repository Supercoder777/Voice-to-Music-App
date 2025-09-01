# Quick Setup Guide

## Getting Your ElevenLabs API Key

1. **Sign up for ElevenLabs**:
   - Go to [https://elevenlabs.io/](https://elevenlabs.io/)
   - Click "Sign Up" and create a free account
   - Verify your email address

2. **Get Your API Key**:
   - Log in to your ElevenLabs dashboard
   - Go to your Profile (click your avatar in top right)
   - Find "API Key" section
   - Copy your API key

3. **Add API Key to the App**:
   - Option 1: Edit the `.env` file and replace `your_elevenlabs_api_key_here` with your actual API key
   - Option 2: Enter it directly in the app when it starts

## Quick Start

### Option 1: Use the Batch File (Easiest - No Warnings!)
1. Double-click `start_app.bat`
2. The app will start automatically with clean output

### Option 2: Clean Python Launch 
1. Open PowerShell or Command Prompt
2. Navigate to the project folder
3. Run: `"c:/Users/SOJEDOK/project 02/.venv/Scripts/python.exe" launch_app.py`

### Option 3: Direct Launch (May Show Warnings)
1. Run: `"c:/Users/SOJEDOK/project 02/.venv/Scripts/python.exe" main.py`

## Free Tier Limits

ElevenLabs free tier includes:
- 10,000 characters per month for text-to-speech
- 3 custom voices
- Basic voice enhancement features

## What the App Can Do

✅ **Currently Working**:
- ✅ Voice recording from microphone
- ✅ Local music enhancement (Pop, Rock, Jazz, Electronic styles)
- ✅ Audio effects (reverb, echo, harmony, compression, EQ)
- ✅ Export to WAV/MP3 formats
- ✅ Play results

🔄 **Requires ElevenLabs API Key**:
- Voice quality enhancement
- Professional voice cloning
- Speech-to-speech transformation

## Tips for Best Results

1. **Recording**:
   - Use a quiet environment
   - Speak clearly and steadily
   - Keep recordings 10-60 seconds long

2. **Enhancement**:
   - Try different music styles
   - You can use local enhancement without API key
   - Combine both local and ElevenLabs enhancement for best results

3. **Troubleshooting**:
   - If no microphone is detected, check Windows audio settings
   - If the app won't start, run `test_app.py` first to diagnose issues
