import json

from consts import STATUS_FILE_URL
from metadata import runMetadata
from enrich import runEnrich
from audio import runAudio

def runApp(source):
    print(f"{source['id']} com status {source['status']}")
    metadata = runMetadata(source)
    video = runEnrich(source, metadata)
    runAudio(source, metadata, video)

with open(STATUS_FILE_URL, "r", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
for source in dados:
    runApp(source)