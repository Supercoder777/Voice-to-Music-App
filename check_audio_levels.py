#!/usr/bin/env python3
"""
Audio Level Checker - Check audio levels in generated files
"""

import os
import glob
import numpy as np
import librosa
import soundfile as sf


def check_audio_file(filepath):
    """Check audio levels in a file"""
    try:
        # Load audio
        audio, sr = librosa.load(filepath, sr=None)
        
        if audio is None or len(audio) == 0:
            return {"error": "No audio data"}
        
        # Calculate statistics
        max_level = np.max(np.abs(audio))
        rms_level = np.sqrt(np.mean(audio**2))
        peak_db = 20 * np.log10(max_level) if max_level > 0 else -np.inf
        rms_db = 20 * np.log10(rms_level) if rms_level > 0 else -np.inf
        
        return {
            "duration": len(audio) / sr,
            "sample_rate": sr,
            "max_level": max_level,
            "rms_level": rms_level,
            "peak_db": peak_db,
            "rms_db": rms_db,
            "samples": len(audio)
        }
        
    except Exception as e:
        return {"error": str(e)}


def boost_audio_file(input_file, output_file, gain=3.0):
    """Boost audio file volume"""
    try:
        # Load audio
        audio, sr = librosa.load(input_file, sr=None)
        
        # Boost volume
        boosted = audio * gain
        
        # Normalize to prevent clipping
        max_val = np.max(np.abs(boosted))
        if max_val > 1.0:
            boosted = boosted / max_val * 0.95
        
        # Save boosted audio
        sf.write(output_file, boosted, sr)
        return True
        
    except Exception as e:
        print(f"Error boosting {input_file}: {e}")
        return False


def main():
    """Check audio levels in all generated files"""
    print("🔊 Audio Level Checker")
    print("=" * 50)
    
    # Find all audio files
    audio_files = []
    audio_files.extend(glob.glob("*.wav"))
    audio_files.extend(glob.glob("*.mp3"))
    
    if not audio_files:
        print("No audio files found")
        return
    
    print(f"Found {len(audio_files)} audio files:\n")
    
    low_volume_files = []
    
    for filepath in sorted(audio_files):
        print(f"📄 {filepath}")
        stats = check_audio_file(filepath)
        
        if "error" in stats:
            print(f"   ❌ Error: {stats['error']}")
        else:
            print(f"   Duration: {stats['duration']:.1f}s")
            print(f"   Max Level: {stats['max_level']:.4f}")
            print(f"   RMS Level: {stats['rms_level']:.4f}")
            print(f"   Peak: {stats['peak_db']:.1f} dB")
            print(f"   RMS: {stats['rms_db']:.1f} dB")
            
            # Check if volume is too low
            if stats['peak_db'] < -20:  # Very quiet
                print("   ⚠️ VERY LOW VOLUME")
                low_volume_files.append(filepath)
            elif stats['peak_db'] < -10:  # Quiet
                print("   ⚠️ LOW VOLUME")
                low_volume_files.append(filepath)
            elif stats['peak_db'] > -3:  # Good level
                print("   ✅ GOOD VOLUME LEVEL")
            else:
                print("   ✅ OK VOLUME LEVEL")
        
        print()
    
    # Offer to boost low volume files
    if low_volume_files:
        print(f"🔧 Found {len(low_volume_files)} files with low volume")
        print("Would you like to create boosted versions? (y/n): ", end="")
        
        try:
            response = input().lower().strip()
            if response == 'y':
                print("\n🚀 Creating boosted versions...")
                
                for filepath in low_volume_files:
                    base_name = os.path.splitext(filepath)[0]
                    ext = os.path.splitext(filepath)[1]
                    boosted_name = f"{base_name}_BOOSTED{ext}"
                    
                    print(f"Boosting {filepath} -> {boosted_name}")
                    success = boost_audio_file(filepath, boosted_name, gain=4.0)
                    
                    if success:
                        print("   ✅ Boosted successfully")
                    else:
                        print("   ❌ Boost failed")
                
                print("\n🎵 Try playing the *_BOOSTED files - they should be much louder!")
        
        except KeyboardInterrupt:
            print("\nOperation cancelled")
    else:
        print("✅ All files have reasonable volume levels")


if __name__ == "__main__":
    main()
