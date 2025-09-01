#!/usr/bin/env python3
"""
Audio Diagnostics - Check microphone and audio device status
"""

import sounddevice as sd
import numpy as np
import time
import threading


def check_audio_devices():
    """Check available audio input devices"""
    print("🎤 Audio Device Diagnostics")
    print("=" * 40)
    
    try:
        devices = sd.query_devices()
        input_devices = []
        
        print("Available INPUT devices:")
        for i, device in enumerate(devices):
            if device['max_input_channels'] > 0:
                input_devices.append((i, device))
                print(f"  {i}: {device['name']}")
                print(f"      Channels: {device['max_input_channels']}")
                print(f"      Sample Rate: {device['default_samplerate']}")
                print()
        
        if not input_devices:
            print("❌ No input devices found!")
            return False
        
        print(f"✅ Found {len(input_devices)} input device(s)")
        return True
        
    except Exception as e:
        print(f"❌ Error checking devices: {e}")
        return False


def test_default_microphone():
    """Test recording from default microphone"""
    print("\n🎙️ Testing Default Microphone")
    print("=" * 40)
    
    try:
        # Test recording for 2 seconds
        print("Recording 2 seconds from default microphone...")
        sample_rate = 44100
        duration = 2
        
        recording = sd.rec(int(duration * sample_rate), 
                          samplerate=sample_rate, 
                          channels=1, 
                          dtype=np.float32)
        sd.wait()  # Wait until recording is finished
        
        # Check if we got audio data
        if recording is not None and len(recording) > 0:
            max_amplitude = np.max(np.abs(recording))
            mean_amplitude = np.mean(np.abs(recording))
            
            print(f"✅ Recording successful!")
            print(f"   Samples recorded: {len(recording)}")
            print(f"   Max amplitude: {max_amplitude:.4f}")
            print(f"   Mean amplitude: {mean_amplitude:.4f}")
            
            if max_amplitude > 0.001:  # Some reasonable threshold
                print("✅ Audio signal detected - microphone is working!")
                return True
            else:
                print("⚠️ Very low audio signal - check microphone level")
                return False
        else:
            print("❌ No recording data received")
            return False
            
    except Exception as e:
        print(f"❌ Recording test failed: {e}")
        return False


def test_microphone_permissions():
    """Test if we have microphone permissions"""
    print("\n🔐 Testing Microphone Permissions")
    print("=" * 40)
    
    try:
        # Try to query input devices
        devices = sd.query_devices()
        input_devices = [d for d in devices if d['max_input_channels'] > 0]
        
        if not input_devices:
            print("❌ No input devices available - possible permission issue")
            return False
        
        # Try to create an input stream
        stream = sd.InputStream(samplerate=44100, channels=1)
        stream.start()
        time.sleep(0.1)  # Brief test
        stream.stop()
        stream.close()
        
        print("✅ Microphone permissions appear to be working")
        return True
        
    except Exception as e:
        print(f"❌ Permission test failed: {e}")
        print("This might indicate a permission or driver issue")
        return False


def test_recording_callback():
    """Test the callback-based recording similar to the app"""
    print("\n📡 Testing Callback Recording (App Style)")
    print("=" * 40)
    
    recorded_data = []
    recording_active = False
    
    def audio_callback(indata, frames, time, status):
        nonlocal recorded_data, recording_active
        if status:
            print(f"Callback status: {status}")
        if recording_active:
            recorded_data.extend(indata.copy())
    
    try:
        print("Starting callback-based recording for 3 seconds...")
        
        stream = sd.InputStream(
            samplerate=44100,
            channels=1,
            callback=audio_callback,
            dtype=np.float32
        )
        
        stream.start()
        recording_active = True
        
        # Record for 3 seconds
        time.sleep(3)
        
        recording_active = False
        stream.stop()
        stream.close()
        
        if recorded_data:
            recorded_array = np.array(recorded_data)
            max_amplitude = np.max(np.abs(recorded_array))
            print(f"✅ Callback recording successful!")
            print(f"   Samples: {len(recorded_array)}")
            print(f"   Max amplitude: {max_amplitude:.4f}")
            
            if max_amplitude > 0.001:
                print("✅ This method works - audio detected!")
                return True
            else:
                print("⚠️ Low signal in callback method")
                return False
        else:
            print("❌ No data received via callback")
            return False
            
    except Exception as e:
        print(f"❌ Callback test failed: {e}")
        return False


def main():
    """Run all audio diagnostics"""
    print("🔍 Voice to Music App - Audio Diagnostics")
    print("=" * 50)
    
    results = {
        'devices': check_audio_devices(),
        'default_mic': test_default_microphone(), 
        'permissions': test_microphone_permissions(),
        'callback': test_recording_callback()
    }
    
    print("\n" + "=" * 50)
    print("📊 Diagnostic Results:")
    print("=" * 50)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name.replace('_', ' ').title():20} {status}")
    
    print("\n" + "=" * 50)
    
    if all(results.values()):
        print("🎉 All audio tests passed!")
        print("The issue might be in the app logic - let's check the recording method.")
    else:
        print("⚠️ Audio issues detected!")
        print("\n🔧 Possible solutions:")
        
        if not results['devices']:
            print("• Check if microphone is connected and enabled")
            print("• Check Windows Sound settings")
        
        if not results['permissions']:
            print("• Allow microphone access in Windows Privacy settings")
            print("• Go to Settings > Privacy > Microphone > Allow apps to access microphone")
        
        if not results['default_mic'] or not results['callback']:
            print("• Check microphone volume levels")
            print("• Try a different microphone")
            print("• Check if another app is using the microphone")
    
    print("\n💡 Next steps:")
    print("• If tests passed: The app recording logic needs debugging")
    print("• If tests failed: Fix the hardware/permission issues first")


if __name__ == "__main__":
    main()
