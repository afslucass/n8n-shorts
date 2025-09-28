import json
import uuid
import os
import sys

from consts import STATUS_FILE_URL, INPUT_FOLDER_URL
from metadata import runMetadata
from enrich import runEnrich
from audio import runAudio
from finish import runFinish

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../infra/db/src")))
import main_db
import actions

conn, cursor = main_db.getConnection()

def runApp(video, videos):
    print(f"{video[0]} com status {video[1]}")
    metadata = runMetadata(video, cursor, conn)
    if metadata == False:
        return

    video_enriched = runEnrich(video, metadata)
    video_with_audio = runAudio(video, metadata, video_enriched)
    runFinish(video, video_with_audio, cursor, conn)

def verifyNewFiles():
    arquivos = [f for f in os.listdir(INPUT_FOLDER_URL) if os.path.isfile(os.path.join(INPUT_FOLDER_URL, f))]
    arquivosToCreate = []
    for arquivo in arquivos:
        try:
            uuid.UUID(arquivo.split('.')[0])
        except ValueError:
            arquivosToCreate.append(arquivo.split('.')[0])
            pass

    for arquivo in arquivosToCreate:
       id = actions.addNewVideo(cursor, conn)
       os.rename(os.path.join(INPUT_FOLDER_URL, f'{arquivo}.mp4'), os.path.join(INPUT_FOLDER_URL, f'{id}.mp4'))

verifyNewFiles()
videos = actions.getAllTodoVideos(cursor, conn)

for video in videos:
    runApp(video, videos)