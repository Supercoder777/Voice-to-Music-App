import requests
import json
import os
from typing import Optional, Dict, Any
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class ElevenLabsAPI:
    def __init__(self, api_key: Optional[str] = None):
        self.api_key = api_key or os.getenv('ELEVENLABS_API_KEY')
        self.base_url = "https://api.elevenlabs.io/v1"
        self.headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": self.api_key
        }
    
    def get_voices(self) -> Dict[str, Any]:
        """Get available voices from ElevenLabs"""
        try:
            response = requests.get(f"{self.base_url}/voices", headers=self.headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
            print(f"Error getting voices: {e}")
            return {"voices": []}
    
    def text_to_speech(self, text: str, voice_id: str, output_file: str) -> bool:
        """Convert text to speech using ElevenLabs API"""
        try:
            data = {
                "text": text,
                "model_id": "eleven_monolingual_v1",
                "voice_settings": {
                    "stability": 0.5,
                    "similarity_boost": 0.5
                }
            }
            
            response = requests.post(
                f"{self.base_url}/text-to-speech/{voice_id}",
                json=data,
                headers=self.headers
            )
            response.raise_for_status()
            
            with open(output_file, 'wb') as f:
                f.write(response.content)
            
            return True
        except Exception as e:
            print(f"Error in text-to-speech: {e}")
            return False
    
    def voice_cloning(self, audio_file: str, voice_name: str, description: str = "") -> Optional[str]:
        """Clone a voice from an audio file"""
        try:
            # First, upload the audio file
            with open(audio_file, 'rb') as f:
                files = {
                    'audio': (os.path.basename(audio_file), f, 'audio/wav')
                }
                data = {
                    'name': voice_name,
                    'description': description
                }
                
                # Remove content-type for multipart form data
                headers = {key: value for key, value in self.headers.items() 
                          if key.lower() != 'content-type'}
                
                response = requests.post(
                    f"{self.base_url}/voices/add",
                    files=files,
                    data=data,
                    headers=headers
                )
                response.raise_for_status()
                
                result = response.json()
                return result.get('voice_id')
                
        except Exception as e:
            print(f"Error in voice cloning: {e}")
            return None
    
    def speech_to_speech(self, audio_file: str, voice_id: str, output_file: str) -> bool:
        """Convert speech to speech using a different voice"""
        try:
            with open(audio_file, 'rb') as f:
                files = {
                    'audio': (os.path.basename(audio_file), f, 'audio/wav')
                }
                data = {
                    'model_id': 'eleven_english_sts_v2'
                }
                
                # Remove content-type for multipart form data
                headers = {key: value for key, value in self.headers.items() 
                          if key.lower() != 'content-type'}
                headers['Accept'] = 'audio/mpeg'
                
                response = requests.post(
                    f"{self.base_url}/speech-to-speech/{voice_id}",
                    files=files,
                    data=data,
                    headers=headers
                )
                response.raise_for_status()
                
                with open(output_file, 'wb') as output_f:
                    output_f.write(response.content)
                
                return True
                
        except Exception as e:
            print(f"Error in speech-to-speech: {e}")
            return False
    
    def enhance_audio(self, audio_file: str, output_file: str) -> bool:
        """Enhance audio quality using ElevenLabs"""
        try:
            with open(audio_file, 'rb') as f:
                files = {
                    'audio': (os.path.basename(audio_file), f, 'audio/wav')
                }
                
                # Remove content-type for multipart form data
                headers = {key: value for key, value in self.headers.items() 
                          if key.lower() != 'content-type'}
                
                # Note: This endpoint might not exist in current ElevenLabs API
                # This is a placeholder for audio enhancement functionality
                response = requests.post(
                    f"{self.base_url}/audio-enhancement",
                    files=files,
                    headers=headers
                )
                
                if response.status_code == 200:
                    with open(output_file, 'wb') as output_f:
                        output_f.write(response.content)
                    return True
                else:
                    print(f"Audio enhancement not available or failed: {response.status_code}")
                    return False
                    
        except Exception as e:
            print(f"Error in audio enhancement: {e}")
            return False
