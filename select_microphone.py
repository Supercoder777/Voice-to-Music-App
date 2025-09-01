#!/usr/bin/env python3
"""
Microphone Device Selector - Help identify your built-in microphone
"""

import sounddevice as sd
import numpy as np
import time


def list_microphones():
    """List all available microphones with detailed info"""
    print("🎤 Available Microphones")
    print("=" * 60)
    
    devices = sd.query_devices()
    input_devices = []
    
    for i, device in enumerate(devices):
        if device['max_input_channels'] > 0:
            device_name = device['name'].lower()
            
            # Categorize device types
            if any(keyword in device_name for keyword in ['headset', 'headphone', 'jabra', 'bluetooth']):
                device_type = "🎧 Headset/External"
            elif any(keyword in device_name for keyword in ['array', 'internal', 'built', 'integrated']):
                device_type = "🖥️ Built-in"
            elif 'usb' in device_name:
                device_type = "🔌 USB Device"
            else:
                device_type = "🎤 Other"
            
            input_devices.append({
                'index': i,
                'name': device['name'],
                'type': device_type,
                'channels': device['max_input_channels'],
                'sample_rate': device['default_samplerate']
            })
    
    if not input_devices:
        print("❌ No microphones found!")
        return []
    
    # Sort by type (built-in first)
    input_devices.sort(key=lambda x: (x['type'] != "🖥️ Built-in", x['name']))
    
    for device in input_devices:
        print(f"{device['index']:2d}: {device['type']} {device['name']}")
        print(f"     Channels: {device['channels']}, Sample Rate: {device['sample_rate']:.0f} Hz")
        print()
    
    return input_devices


def test_microphone(device_id, device_name):
    """Test a specific microphone"""
    print(f"\n🔴 Testing: {device_name}")
    print("Speak now for 3 seconds...")
    
    try:
        duration = 3
        sample_rate = 44100
        
        # Record from specific device
        audio_data = sd.rec(
            int(duration * sample_rate), 
            samplerate=sample_rate, 
            channels=1, 
            dtype='float64',
            device=device_id
        )
        sd.wait()
        
        if audio_data is not None and len(audio_data) > 0:
            max_vol = np.max(np.abs(audio_data))
            avg_vol = np.mean(np.abs(audio_data))
            
            print(f"📊 Results: Max={max_vol:.6f}, Avg={avg_vol:.6f}")
            
            if max_vol > 0.005:
                print("✅ EXCELLENT - Strong audio signal!")
                return "excellent"
            elif max_vol > 0.001:
                print("✅ GOOD - Audio detected")
                return "good"
            elif max_vol > 0.0001:
                print("⚠️ WEAK - Very quiet audio")
                return "weak"
            else:
                print("❌ NO SIGNAL - No audio detected")
                return "none"
        else:
            print("❌ NO DATA - Recording failed")
            return "failed"
            
    except Exception as e:
        print(f"❌ ERROR - {e}")
        return "error"


def main():
    """Main microphone selector"""
    print("🎤 Microphone Device Selector")
    print("=" * 50)
    print("This tool helps you find your built-in microphone")
    print("=" * 50)
    
    # List all microphones
    devices = list_microphones()
    
    if not devices:
        print("\n❌ No microphones found. Check:")
        print("• Microphone is connected")
        print("• Windows privacy settings allow microphone access")
        print("• Audio drivers are installed")
        return
    
    # Find likely built-in microphones
    builtin_candidates = [d for d in devices if "🖥️ Built-in" in d['type']]
    
    if builtin_candidates:
        print(f"\n🖥️ Found {len(builtin_candidates)} built-in microphone(s):")
        for device in builtin_candidates:
            print(f"   Device {device['index']}: {device['name']}")
    
    print(f"\n📝 Default input device: {sd.query_devices(kind='input')['name']}")
    
    # Test recommendations
    print("\n🧪 Testing Recommendations:")
    
    if builtin_candidates:
        print("Testing built-in microphones first...")
        for device in builtin_candidates:
            result = test_microphone(device['index'], device['name'])
            if result in ['excellent', 'good']:
                print(f"\n✅ RECOMMENDED: Use device {device['index']}")
                print(f"   Name: {device['name']}")
                print(f"   This should work well for your voice recording!")
                break
    
    print(f"\n💡 To use a specific microphone in the app:")
    print("1. Note the device number (e.g., device 2)")
    print("2. Select it from the microphone dropdown in the app")
    print("3. The app will now prioritize built-in microphones")
    
    input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
