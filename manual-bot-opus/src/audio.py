from moviepy import CompositeAudioClip, AudioFileClip, afx
from google import genai
import json

from consts import MUSIC_FILE_URL, MUSIC_FOLDER_URL, GET_MUSIC_PROMPT_1, GET_MUSIC_PROMPT_2, GET_MUSIC_PROMPT_3
from env import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

def getMusicToBeUsed(metadata):
    with open(MUSIC_FILE_URL, "r", encoding="utf-8") as arquivo:
        musics = arquivo.read()

    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=[GET_MUSIC_PROMPT_1(metadata), GET_MUSIC_PROMPT_2(musics), GET_MUSIC_PROMPT_3]
    )
    return response.text

def addAudioInVideo(music, video):
    MUSIC_VOLUME = 0.1
    music_audio = AudioFileClip(f"{MUSIC_FOLDER_URL}/{music}.mp3")
    volume = music_audio.with_effects([afx.MultiplyVolume(MUSIC_VOLUME)])

    original_audio = video.audio
    combined_audio = CompositeAudioClip([original_audio, volume])
    audio = combined_audio.subclipped(0, video.duration)
    video_with_audio = video.with_audio(audio)

    return video_with_audio

def runAudio(source, metadata, video): 
    music = getMusicToBeUsed(metadata)
    print(f"musica escolhida: {music}")
    final_video = addAudioInVideo(music, video)
    
    return final_video