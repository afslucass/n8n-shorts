# Notion

link: https://www.notion.so/Automatizador-de-shorts-para-gringa-205fc35cfef280cb90d0febc176a376d

# Detalhamento

Material bruto: pegar a live, e processar ela no opus, criando varios cortes com legendas, ai so vamos precisar adicionar imagens e trilha sonora.

Podemos ja comecar o short com uma imagem gerada pelo bot, isso ja mostra para o yt q estamos agregando conteudo.

Temos q ver quanto sera o custo

1. Colocar cortes/material bruto na pasta input
   1. o nome do video deve ser um uuid aleatorio, que ira servir de id no video durante a geracao do short
2. (n8n) Ativar Trigger qunado tiver um novo video na pasta /input
   1. Deve criar um novo item em metadata/status.json.
   2. setar o status para TODO
3. (n8n) Executar o programa python q ira processar o video
4. Apos o video ser processado, o programa em python deve mudar o status para DONE e colocar o short em /output

# APIS

1. https://www.opus.pro/pt-br
2. https://ai.google.dev/gemini-api/docs/audio?hl=pt-br
