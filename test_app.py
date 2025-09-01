#!/usr/bin/env python3
"""
Demo script to test the Voice to Music App functionality
"""

import os
import sys
import numpy as np
import warnings

# Suppress pydub FFmpeg warning
warnings.filterwarnings("ignore", message="Couldn't find ffmpeg or avconv")

from audio_recorder import AudioRecorder
from elevenlabs_client import ElevenLabsAPI
from music_enhancer import MusicEnhancer


def test_audio_recorder():
    """Test the audio recorder functionality"""
    print("🎤 Testing Audio Recorder...")
    
    recorder = AudioRecorder()
    devices = recorder.get_recording_devices()
    
    print(f"Found {len(devices)} recording devices:")
    for device in devices[:3]:  # Show first 3 devices
        print(f"  - {device['name']} (Channels: {device['channels']})")
    
    return len(devices) > 0


def test_elevenlabs_api():
    """Test ElevenLabs API connection"""
    print("🌐 Testing ElevenLabs API...")
    
    api_key = os.getenv('ELEVENLABS_API_KEY')
    if not api_key or api_key == 'your_elevenlabs_api_key_here':
        print("  ⚠️  No API key found. Please set ELEVENLABS_API_KEY in .env file")
        return False
    
    try:
        elevenlabs = ElevenLabsAPI(api_key)
        voices = elevenlabs.get_voices()
        
        if voices and 'voices' in voices:
            print(f"  ✅ API connection successful! Found {len(voices['voices'])} voices")
            return True
        else:
            print("  ❌ API connection failed or no voices available")
            return False
    except Exception as e:
        print(f"  ❌ API test failed: {e}")
        return False


def test_music_enhancer():
    """Test music enhancement functionality"""
    print("🎵 Testing Music Enhancer...")
    
    try:
        enhancer = MusicEnhancer()
        
        # Create a test audio signal (sine wave)
        duration = 2.0  # seconds
        sample_rate = 44100
        frequency = 440  # A4 note
        
        t = np.linspace(0, duration, int(sample_rate * duration), False)
        test_audio = 0.3 * np.sin(2 * np.pi * frequency * t)
        
        # Test enhancement
        enhanced = enhancer.enhance_voice_for_music(test_audio, "pop")
        
        if enhanced is not None and len(enhanced) > 0:
            print("  ✅ Music enhancement working!")
            return True
        else:
            print("  ❌ Music enhancement failed")
            return False
            
    except Exception as e:
        print(f"  ❌ Music enhancer test failed: {e}")
        return False


def main():
    """Run all tests"""
    print("🚀 Voice to Music App - System Test\n")
    print("=" * 50)
    
    tests = [
        ("Audio Recorder", test_audio_recorder),
        ("ElevenLabs API", test_elevenlabs_api),
        ("Music Enhancer", test_music_enhancer),
    ]
    
    results = {}
    for test_name, test_func in tests:
        try:
            results[test_name] = test_func()
        except Exception as e:
            print(f"  ❌ {test_name} test crashed: {e}")
            results[test_name] = False
        print()
    
    print("=" * 50)
    print("📊 Test Results:")
    print("=" * 50)
    
    all_passed = True
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name:20} {status}")
        if not passed:
            all_passed = False
    
    print("=" * 50)
    if all_passed:
        print("🎉 All tests passed! The app should work correctly.")
        print("\n💡 Next steps:")
        print("  1. Add your ElevenLabs API key to the .env file")
        print("  2. Run: python main.py")
    else:
        print("⚠️  Some tests failed. Check the requirements and setup.")
        print("\n🔧 Troubleshooting:")
        if not results.get("Audio Recorder", True):
            print("  - Check microphone permissions")
            print("  - Install audio drivers")
        if not results.get("ElevenLabs API", True):
            print("  - Set ELEVENLABS_API_KEY in .env file")
            print("  - Check internet connection")
        if not results.get("Music Enhancer", True):
            print("  - Ensure all audio libraries are installed")
    
    print("\n📚 For help, check README.md or run: python main.py")


if __name__ == "__main__":
    main()
