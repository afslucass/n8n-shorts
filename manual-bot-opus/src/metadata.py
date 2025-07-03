from moviepy import VideoFileClip
from google import genai
import json

from consts import INPUT_FOLDER_URL, GET_SOURCE_METADATA
from env import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

# {
#   "title": "<generated title here>",
#   "description": "<generated description here>",
#   "transcription": "<generated transcription here>",
#   "keywords": [
#     {
#       "keyword": "<keyword here>",
#       "timeline": "<when the keyword appears in audio in format MM:SS>"
#     }
#   ],
#   "mood": ["<mood of audio here>"]
# }
def getMetadataUsingIA(audio_url):
    myfile = client.files.upload(file=audio_url)
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=[GET_SOURCE_METADATA, myfile]
    )
    return response.text

def runMetadata(source): 
    video = VideoFileClip(f"{INPUT_FOLDER_URL}/{source['id']}.mp4")
    audio_url = f"./temp/{source['id']}.mp3"
    video.audio.write_audiofile(audio_url)
    
    metadata_serialized = getMetadataUsingIA(audio_url)[8:-3]
    metadata_json = json.loads(metadata_serialized)
    return metadata_json