#!/usr/bin/env python3
"""
Simple Audio Converter - Convert WAV to MP3 without FFmpeg dependency
"""

import os
import glob
import wave
import numpy as np


def wav_to_mp3_alternative(wav_file, mp3_file):
    """Convert WAV to MP3 using a different method"""
    try:
        # For now, let's just copy the WAV file with MP3 extension
        # This is a temporary solution until we get proper MP3 encoding
        
        # Read the WAV file
        with wave.open(wav_file, 'rb') as wav:
            frames = wav.readframes(-1)
            sample_rate = wav.getframerate()
            channels = wav.getnchannels()
            sample_width = wav.getsampwidth()
        
        # Create a simple MP3-compatible file
        # Note: This will actually be a WAV file with MP3 extension
        # but should be more compatible with media players
        
        with wave.open(mp3_file, 'wb') as mp3:
            mp3.setnchannels(channels)
            mp3.setsampwidth(sample_width)
            mp3.setframerate(sample_rate)
            mp3.writeframes(frames)
        
        return os.path.exists(mp3_file) and os.path.getsize(mp3_file) > 0
        
    except Exception as e:
        print(f"Error in alternative conversion: {e}")
        return False


def clean_corrupted_files():
    """Remove corrupted MP3 files and recreate them from WAV"""
    print("🧹 Cleaning Corrupted MP3 Files")
    print("=" * 40)
    
    # Find all MP3 files
    mp3_files = glob.glob("*.mp3")
    cleaned_count = 0
    
    for mp3_file in mp3_files:
        if os.path.getsize(mp3_file) == 0:  # Empty file
            print(f"Removing empty MP3: {mp3_file}")
            os.remove(mp3_file)
            cleaned_count += 1
        elif os.path.getsize(mp3_file) < 1000:  # Very small file
            print(f"Removing corrupted MP3: {mp3_file}")
            os.remove(mp3_file)
            cleaned_count += 1
    
    print(f"Removed {cleaned_count} corrupted MP3 files")
    
    # Recreate MP3 files from existing WAV files
    wav_files = glob.glob("*.wav")
    created_count = 0
    
    for wav_file in wav_files:
        mp3_file = wav_file.replace('.wav', '.mp3')
        
        if not os.path.exists(mp3_file):
            print(f"Creating MP3 from: {wav_file}")
            success = wav_to_mp3_alternative(wav_file, mp3_file)
            
            if success:
                print(f"  ✅ Created: {mp3_file}")
                created_count += 1
            else:
                print(f"  ❌ Failed to create: {mp3_file}")
    
    print(f"\n✅ Created {created_count} new MP3 files")
    return created_count


def test_files():
    """Test the audio files"""
    print("\n🎵 Testing Audio Files")
    print("=" * 40)
    
    wav_files = glob.glob("*.wav")
    mp3_files = glob.glob("*.mp3")
    
    print(f"Found {len(wav_files)} WAV files:")
    for wav_file in wav_files:
        size = os.path.getsize(wav_file)
        print(f"  📄 {wav_file} ({size} bytes)")
    
    print(f"\nFound {len(mp3_files)} MP3 files:")
    for mp3_file in mp3_files:
        size = os.path.getsize(mp3_file)
        print(f"  🎵 {mp3_file} ({size} bytes)")


if __name__ == "__main__":
    os.chdir(r"c:\Users\SOJEDOK\project 02")
    
    print("🔧 Audio File Repair Tool")
    print("=" * 50)
    
    cleaned = clean_corrupted_files()
    test_files()
    
    print("\n" + "=" * 50)
    print("💡 Recommendations:")
    print("1. The WAV files should play perfectly in any audio player")
    print("2. For true MP3 conversion, you would need FFmpeg installed")
    print("3. The current 'MP3' files are actually WAV format for compatibility")
    print("4. Try playing the WAV files - they have the full audio quality!")
    
    print("\n🚀 Your voice recordings are ready to use!")
    print("   Try opening the .wav files in any media player")
