# O que eh

esse arquivo vai ser maniputlado pela aplicacao para gerenciar os estados dos videos gerados

Ex:

```json
[
  {
    "id": 0,
    "name": "Nome do video",
    "description": "Descricao do video",
    "status": ""
  }
]
```

- id: numero aleatorio uuid
  o nome do video em /input deve ser o msm do id

- name: Nome do video

- description: Descricao do video

- status: estado de geracao do short
  TODO: o app ainda ira processar o video
  PROCESSING: o app esta processando o video
  DONE: video foi processado, e o resultado foi colocado na pasta /output

## OBS:

- O nome e a descricao do video, serao gerados pela aplicacao, bom base no proprio video
