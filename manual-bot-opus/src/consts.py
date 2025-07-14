STATUS_FILE_URL = '../metadata/status.json'
INPUT_FOLDER_URL = '../input'
OUTPUT_FOLDER_URL = '../output'
TEMP_FOLDER_URL = 'temp'
MUSIC_FILE_URL = '../assets/music/music.json'
MUSIC_FOLDER_URL = '../assets/music'

FREEPIK_URL = "https://api.freepik.com/v1/resources"

# PROMPTS

GET_SOURCE_METADATA='Based on the speech, generate a catchy title (in brazil portuguese) to be used in YouTube Shorts, a description (in brazil portuguese), the transcript, 3 main keywords and the moods of the audio. The result should be in JSON format as follows:{	"title": "<generated title here>",	"description": "<generated description here>",	"transcription": "<generated transcription here>",	"keywords": [		{			"keyword": "<keyword here in english>",			"timeline": "<when the keyword appears in audio in format: "MM:SS">",    "context": "<a small context about keyword based on speech>"		}, ...	],	"mood": ["<mood of audio here>", ...]}'
GET_MUSIC_PROMPT_1 = lambda metadata : f"An Youtube shorts has the following transcript '{metadata['transcription']}', it has the moods like {', '.join(str(mood) for mood in metadata['mood'])}"
GET_MUSIC_PROMPT_2 = lambda musics : f"The following JSON contains an set of musics to be used in Video, it has the name and the mood: {musics}"
GET_MUSIC_PROMPT_3 = "Based on the data above, choose a song from the JSON that fits the transcription and its feeling, return only the name of the song"
