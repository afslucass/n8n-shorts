import os
import sys
import json
from consts import OUTPUT_FOLDER_URL, TEMP_FOLDER_URL, STATUS_FILE_URL

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "../../infra/db/src")))
import actions

def remove_temp_file(video_id):
    temp_file = f"{TEMP_FOLDER_URL}/{video_id}.mp3"
    if os.path.exists(temp_file):
        os.remove(temp_file)
    return None

def update_status_file(video_id, cursor, conn):
    # with open(STATUS_FILE_URL, "r", encoding="utf-8") as arquivo:
    #     dados = json.load(arquivo)
    # for item in dados:
    #     if item["id"] == video_id:
    #         item["status"] = "DONE"
    # with open(STATUS_FILE_URL, "w", encoding="utf-8") as arquivo2:
    #     json.dump(dados, arquivo2, indent=2, ensure_ascii=False)

    actions.updateStatusById(cursor, conn, video_id, 'DONE')
    return None

def runFinish(source, video_with_audio, cursor, conn):
    video_id = source[0]

    # moviepy nao esta preparado para processar com gpu
    # isso faz com q o codigo abaixo demore muito para rodar
    # se quiser melhorar isso, vai ter q mudar para outra lib, ffmpeg
    # https://github.com/kkroening/ffmpeg-python
    video_with_audio.write_videofile(f"{OUTPUT_FOLDER_URL}/{video_id}.mp4")

    remove_temp_file(video_id)
    update_status_file(video_id, cursor, conn)

    return None