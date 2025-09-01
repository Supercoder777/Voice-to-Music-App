#!/usr/bin/env python3
"""
Clean launcher for Voice to Music App
Suppresses unnecessary warnings for a better user experience
"""

import warnings
import os
import sys

# Suppress the pydub FFmpeg warning before importing anything else
warnings.filterwarnings("ignore", category=RuntimeWarning, message=".*ffmpeg.*")
warnings.filterwarnings("ignore", message="Couldn't find ffmpeg or avconv")

# Change to the script directory
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

# Now import and run the main app
try:
    from main import main
    print("🎵 Starting Voice to Music App...")
    print("=" * 40)
    main()
except KeyboardInterrupt:
    print("\n👋 App closed by user")
except Exception as e:
    print(f"❌ Error starting app: {e}")
    print("\n🔧 Troubleshooting:")
    print("1. Make sure all dependencies are installed: pip install -r requirements.txt")
    print("2. Check that your microphone is working")
    print("3. Try running: python test_app.py")
    input("\nPress Enter to exit...")
