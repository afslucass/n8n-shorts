from moviepy import VideoFileClip
from google import genai
import json

from consts import INPUT_FOLDER_URL, GET_SOURCE_METADATA, STATUS_FILE_URL
from env import GEMINI_API_KEY

import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../infra/db/src")))
import actions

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

def runMetadata(source, cursor, conn):
    id = source[0]
    try:
        video = VideoFileClip(f"{INPUT_FOLDER_URL}/{id}.mp4")
    except Exception:
        print('Erro - erro ao acessar arquivo input')
        return False

    audio_url = f"./temp/{id}.mp3"
    video.audio.write_audiofile(audio_url)
    
    metadata_serialized = getMetadataUsingIA(audio_url)[8:-3]
    metadata_json = json.loads(metadata_serialized)

    new_video = {
        'status': None,
        'title': metadata_json["title"],
        'description': metadata_json["description"],
        'uploaded_at': None,
    }
    actions.updateVideoById(cursor, conn, id, new_video)

    # with open(STATUS_FILE_URL, "r", encoding="utf-8") as arquivo:
    #     dados = json.load(arquivo)
    # for item in dados:
    #     if item["id"] == source['id']:
    #         item["title"] = metadata_json["title"]
    #         item["description"] = metadata_json["description"]

    # with open(STATUS_FILE_URL, "w", encoding="utf-8") as arquivo:
    #     json.dump(dados, arquivo, indent=2, ensure_ascii=False)

    return metadata_json