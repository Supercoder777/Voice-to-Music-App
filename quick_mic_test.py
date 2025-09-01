#!/usr/bin/env python3
"""
Quick Microphone Test - Simple test to see if microphone works
"""

import sounddevice as sd
import numpy as np
import time

print("🎤 Quick Microphone Test")
print("=" * 30)

try:
    # List audio devices
    print("Audio devices:")
    devices = sd.query_devices()
    for i, device in enumerate(devices):
        if device['max_input_channels'] > 0:
            print(f"  {i}: {device['name']} ({device['max_input_channels']} channels)")
    
    print(f"\nDefault input device: {sd.query_devices(kind='input')['name']}")
    
    # Simple recording test
    print("\n🔴 Recording for 3 seconds... SPEAK NOW!")
    
    duration = 3
    sample_rate = 44100
    
    # Record audio
    audio_data = sd.rec(int(duration * sample_rate), 
                       samplerate=sample_rate, 
                       channels=1, 
                       dtype='float64')
    sd.wait()  # Wait until recording is finished
    
    # Analyze the recording
    if audio_data is not None and len(audio_data) > 0:
        max_vol = np.max(np.abs(audio_data))
        avg_vol = np.mean(np.abs(audio_data))
        
        print(f"\n📊 Recording Results:")
        print(f"  Samples recorded: {len(audio_data)}")
        print(f"  Max volume: {max_vol:.6f}")
        print(f"  Average volume: {avg_vol:.6f}")
        
        if max_vol > 0.001:
            print("✅ MICROPHONE IS WORKING! Audio detected.")
        elif max_vol > 0.0001:
            print("⚠️ Very quiet audio detected. Check microphone volume.")
        else:
            print("❌ No audio detected. Check microphone connection/permissions.")
    else:
        print("❌ No audio data captured.")

except Exception as e:
    print(f"❌ Error: {e}")
    print("\nPossible issues:")
    print("• Microphone not connected")
    print("• No microphone permissions")
    print("• Audio driver issues")

print("\nPress Enter to continue...")
input()
