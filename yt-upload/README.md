# Guias:

1. https://developers.google.com/youtube/v3/guides/uploading_a_video?hl=pt-br
2. https://developers.google.com/youtube/v3/quickstart/python?hl=pt-br

# Status file

O arquivo manual-bot-opus\metadata\status.json, deve conter o tipo de status:
UPLOADED

Caso o video tenha esse status, deve conter tbm a data do upload

O sistema deve olhar essa data antes de processar o upload de novos videos, com base no numero de videos q ele deve fazer o upload por dia

# Como executar:

```bash
python upload_video.py --file="../manual-bot-opus/output/ 60fd6179-3b0f-493c-b777-0fb475456088.mp4" --title="lele" --description="Had fun surfing in Santa Cruz" --keywords="surfing,Santa Cruz" --privacyStatus="private"
```
