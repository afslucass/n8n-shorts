STATUS_FILE_URL = '../metadata/status.json'
INPUT_FOLDER_URL = '../input'

FREEPIK_URL = "https://api.freepik.com/v1/resources"

# PROMPTS

GET_SOURCE_METADATA='Based on the speech, generate a catchy title to be used in YouTube Shorts, a description, the transcript, 3 main keywords and the moods of the audio. The result should be in JSON format as follows:{	"title": "<generated title here>",	"description": "<generated description here>",	"transcription": "<generated transcription here>",	"keywords": [		{			"keyword": "<keyword here in english>",			"timeline": "<when the keyword appears in audio>",    "context": "<a small context about keyword based on speech>"		}, ...	],	"mood": ["<mood of audio here>", ...]}'
