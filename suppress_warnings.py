"""
Suppress specific warnings for the Voice to Music App
"""

import warnings
import sys


def suppress_pydub_warnings():
    """Suppress pydub FFmpeg warnings"""
    # Filter out the specific pydub FFmpeg warning
    warnings.filterwarnings(
        "ignore",
        category=RuntimeWarning,
        module="pydub.utils",
        message=".*ffmpeg.*"
    )
    
    # Alternative approach - filter by source
    warnings.filterwarnings(
        "ignore", 
        message="Couldn't find ffmpeg or avconv - defaulting to ffmpeg, but may not work"
    )


# Apply the suppression when this module is imported
suppress_pydub_warnings()
