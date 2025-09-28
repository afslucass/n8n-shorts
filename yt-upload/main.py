import json
import subprocess
from datetime import date

from consts import STATUS_FILE_URL, VIDEOS_TO_UPLOAD_PER_DAY

def getStatusContent():
    with open(STATUS_FILE_URL, "r", encoding="utf-8") as arquivo:
        status = json.load(arquivo)
    return status

def hasNonUploadedFilesToday(status):
    videosToUpload = []
    today = date.today()

    uploadedToday = [
        item for item in status
        if 'uploaded_at' in item and item['uploaded_at'] == today.isoformat()
    ]

    uploadedTodayCount = len(uploadedToday)

    if uploadedTodayCount >= VIDEOS_TO_UPLOAD_PER_DAY:
        return videosToUpload
    
    videosLeftToUploadToday = VIDEOS_TO_UPLOAD_PER_DAY - uploadedTodayCount

    notUploaded = [
        item for item in status
        if item.get("status") == "DONE" and 'uploaded_at' not in item
    ]

    for item in notUploaded:
        if videosLeftToUploadToday <= 0:
            break
        videosToUpload.append(item)
        videosLeftToUploadToday -= 1

    return videosToUpload

def uploadVideo(videos):
    for video in videos:
        command = f'python upload_video.py --file="../manual-bot-opus/output/{video["id"]}.mp4" --title="{video["title"]}" --description="{video["description"]}" --privacyStatus="public"'
        subprocess.run(["powershell", "-Command", command])
    return

def updateStatusFile(videos, status):
    # for item in status:
    #     for video in videos:
    #         if item['id'] == video['id']:
    #             item['uploaded_at'] = date.today().isoformat()
    #             item['status'] = 'UPLOADED'

    # for video in videos:
    #     with open(STATUS_FILE_URL, "w", encoding="utf-8") as arquivo:
    #         json.dump(status, arquivo, indent=2, ensure_ascii=False)

    updateStatusAndUploadedAtById(cursor, conn, id, 'UPLOADED', date.today().isoformat())
    return

# status = getStatusContent()
# videos = hasNonUploadedFilesToday(status)

cursor, conn = getConnection()
videos_to_upload = getVideosToUpload(cursor, VIDEOS_TO_UPLOAD_PER_DAY)

if(len(videos_to_upload) > 0):
    uploadVideo(videos_to_upload)
    updateStatusFile(videos_to_upload, status)