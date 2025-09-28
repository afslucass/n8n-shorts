from moviepy import VideoFileClip, ImageClip, CompositeVideoClip
from consts import INPUT_FOLDER_URL, FREEPIK_URL
from googlesearch import search
from env import FREEPIK_API_KEY
from io import BytesIO
from PIL import Image
import numpy as np
import requests
import json

IMAGE_POSITION = ("center", 50)
IMAGE_RESIZE_VELOCITY = 150
IMAGE_ROTATE_VELOCITY = -2.5

# Search for only one image, without any validation, we need luck to get a good image
def searchForImages(word):
    term = f"people {word['keyword']} (context: {word['context']})"
    querystring = { "order": "relevance", "page": "1", "limit": "1", "filters[content_type][photo]":"1", "term": term }
    headers = {"x-freepik-api-key": FREEPIK_API_KEY}

    response = requests.request("GET", FREEPIK_URL, headers=headers, params=querystring)
    json_response = json.loads(response.text)
    
    images = []
    for data in json_response['data']:
        images.append({
            "id": data["id"],
            "title": data["title"],
            "filename": data["filename"],
            "size": data["image"]["source"]["size"],
            "url": data["image"]["source"]["url"],
        })

    return images

def addFirstImageInVideo(video, description):
    term = f"{description}"
    querystring = { "order": "relevance", "page": "1", "limit": "1", "filters[content_type][photo]":"1", "term": term }
    headers = {"x-freepik-api-key": FREEPIK_API_KEY}

    IMAGE_HEIGHT = video.h/1.5

    response = requests.request("GET", FREEPIK_URL, headers=headers, params=querystring)
    json_response = json.loads(response.text)
    for data in json_response['data']:
        url = data["image"]["source"]["url"]
    
    response = requests.get(url)
    image_downloaded = Image.open(BytesIO(response.content))

    clips = []
    image_composition = (ImageClip(np.array(image_downloaded))
        .with_duration(2)
        .with_start(0)
        .resized(height=lambda t: IMAGE_HEIGHT + IMAGE_RESIZE_VELOCITY * t)
        .with_position(IMAGE_POSITION)
        .rotated(lambda t: t * IMAGE_ROTATE_VELOCITY, resample='bilinear'))
    clips.append(image_composition)

    video_with_image_added = CompositeVideoClip([video] + clips)
    return video_with_image_added

def addImagesInVideo(video, images, when_show_image_in_segs, source):
    clips = []

    IMAGE_HEIGHT = video.h/1.5

    for image in images:
        response = requests.get(image['url'])
        image_downloaded = Image.open(BytesIO(response.content))
        image_composition = (ImageClip(np.array(image_downloaded))
            .with_duration(3)
            .with_start(when_show_image_in_segs)
            .resized(height=lambda t: IMAGE_HEIGHT + IMAGE_RESIZE_VELOCITY * t)
            .with_position(IMAGE_POSITION)
            .rotated(lambda t: t * IMAGE_ROTATE_VELOCITY, resample='bilinear'))

        clips.append(image_composition)

    video_with_image_added = CompositeVideoClip([video] + clips)
    return video_with_image_added

def tempo_para_segundos(tempo_str):
    minutos, segundos = map(int, tempo_str.split(":"))
    return minutos * 60 + segundos

def runEnrich(source, metadata):
    id = source[0]
    video = VideoFileClip(f"{INPUT_FOLDER_URL}/{id}.mp4")
    keywords = metadata['keywords']
    description = metadata['description']

    video = addFirstImageInVideo(video, description)
    for index, word in enumerate(keywords):
        when_show_image = metadata['keywords'][index]['timeline']
        when_show_image_in_segs = tempo_para_segundos(when_show_image)
        images = searchForImages(word)
        video = addImagesInVideo(video, images, when_show_image_in_segs, source)

    return video