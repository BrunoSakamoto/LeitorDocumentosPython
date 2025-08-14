## SEMANA 1: API de leitura de Nota Fiscal
### Objetivo: Configurações Iniciais e Preparação do ambiente de desenvolvimento.
**02/07 - 04/07**
- **Backlog Semanal**
    ## 02/07
    - Criação do Repositório GitHub
    - Criação do projeto utilizando Python + FastAPI
    - Documentação do projeto
    ## 03/07
    - Configuração do Ambiente Docker
    - Teste com envio da API
    ## 04/07
    - Testando recebimento de resposta do GEMINI.

- **Resultado Esperado**
    - Ambiente Docker configurado.
    - Criar projeto python + FastAPI. 
    - Testar recebimento de resposta do GEMINI.
    ### Evolução: 
    - Configuração do ambiente Docker: 100%
    - Criação da API em python + FastAPI: 100% 
    - Testar recebimento de resposta do GEMINI: 100%

    Progresso total: 100%
     ### Referência
    - [Docker](https://www.youtube.com/watch?v=ED6PRjmXgBA)

- **Dúvidas do Aluno/Impedimentos Encontrados**
    - \<DÚVIDAS\>

- **Questões para o Aluno**
    - \<QUESTÕES\>

- **Respostas das Questões**
    - \<RESPOSTAS\>

## SEMANA 2: API de leitura de Nota Fiscal
### Objetivo: Configuração da API para receber imagem e enviar para o GEMINI
**07/07 - 11/07**
- **Backlog Semanal**
    ## 07/07
    - Configuração da API para receber imagem
    - Integração com o GEMINI
    - Melhora do Prompt do GEMINI
    ## 08/07
    - Integrando banco de dados ao backend
    - Fazendo frontend e integrando com o a API.
    ## 11/07
    - Adicionei uma coluna na tabela cupons do banco de dados que informa quando foi feita a requisição do usuário.
- **Resultado Esperado**
    - Finalizar a API para receber diferentes tipos de arquivo de imagem para fazer a requisição para o GEMINI e receber a resposta dos da API.
    - Começar a ver a parte do banco de dados.
    - Fazer um frontend para uma visualização mais clara dos dados. 
    ### Evolução: 
    - Alterando a API para receber os diferentes tipos de imagem: 100%
    - Integrançao com banco de Dados: 100%
    - Frontend para visualização: 100%

    Progresso total: 100%

- **Dúvidas do Aluno/Impedimentos Encontrados**
    - \<DÚVIDAS\>

- **Questões para o Aluno**
    - \<QUESTÕES\>

- **Respostas das Questões**
    - \<RESPOSTAS\>

## SEMANA 3: \<NOME DO PROJETO\>
### Objetivo: \<OBJETIVO DA SEMANA\>
**14/07 - 17/07**
- **Backlog Semanal**
    ## 14/07
    - Coluna na tabela do banco de dados que informa quando foi feita a requisição para a API foi adicionada
    - Função de deletar linha específica da tabela à partir do ID foi criada
    ## 15/07
    - Comecei a estudar sobre como subir a aplicação para o Google Cloud Platform
    ## 16/07
    - - Documento informando o fluxo de funcionamento do Cloud [GCP](https://github.com/Avaliacao-de-Desempenho/BrunoAraujoSakamoto-AVALIACAO/blob/develop/leitor_de_documentos/Cloud.MD)
- **Resultado Esperado**
    - Adicionar coluna de data do envio do documento
    - Adicionar função de deletar dado do banco de dados
    - Iniciar estudos sobre cloud run e cloud build.
    ### Evolução:
    - Nova coluna "data_envio" criada: 100%
    - Função delete adicionada: 100%
    - Estudos sobre integração com o GCP: 10%:

    Progresso total: 30%
- **Dúvidas do Aluno/Impedimentos Encontrados**
    - \<DÚVIDAS\>

- **Questões para o Aluno**
    - \<QUESTÕES\>

- **Respostas das Questões**
    - \<RESPOSTAS\>
---
## Descrição do Projeto
Criar uma API em Python, usando FastAPI, que receba uma imagem (.jpg, .jpeg, .png) ou um PDF de uma Nota Fiscal; salve o Valor Total, Data de Emissão e CNPJ no banco de dados Postgres e retorne os mesmos campos em formato json.

A API e o banco de dados devem rodar localmente em docker e o projeto como um todo deve poder ser iniciado usando o "docker compose". Também é necessário que os dados persistam mesmo que os dockers sejam pausados ou desligados.

O ambiente local deve estar num ambiente virtual, criado com o "venv", e os pacotes devem estar listados no arquivo "requirements.txt".

## Stack
- Python
- Postgres
- FastAPI
- Docker
    - Dockerfile
    - Docker compose
- Gemini
    - API

## Referências
- Python
    - https://www.python.org/downloads/
    - https://www.python.org/doc/
- Repositório de pacotes python
    - https://pypi.org/
- Ambiente virtual
    - https://docs.python.org/pt-br/3/library/venv.html
- Docker
    - Dockerfile, build de imagem e rodar container: https://docs.docker.com/build/concepts/dockerfile/
    - Docker compose: https://docs.docker.com/compose/
- FastAPI
    - https://fastapi.tiangolo.com/tutorial/
    - https://fastapi.tiangolo.com/tutorial/first-steps/#step-4-define-the-path-operation-function
- Banco de dados
    - https://www.postgresql.org/
    - https://pypi.org/project/SQLAlchemy/
    - https://pypi.org/project/psycopg/
- Gemini
    - https://aistudio.google.com/apikey

## Passo a Passo do Projeto
1. Fazer o setup do ambiente
    - criar repositório
    - instalar dependências
    - instalar docker
1. Criar api do projeto com o FastAPI
1. Fazer a extração de campos com Gemini
1. Adicionar integração com banco de dados

## Benchmarks
- Semana 1
    - setup inicial: repositório, pacotes, docker
    - testar fastapi
    - testar gemini
- Semana 2
    - desenvolver api para fazer extração de campos
- Semana 3
    - integrar com banco de dados
    - finalizar documentação
    - apresentação final

## Diretivas
- **Reuniões**  
    **07/07 (segunda)** - report de progresso e impedimentos  
    **10/07 (quinta)** - report de progresso e impedimentos  
    **15/07 (terça)** - report de progresso e impedimentos  
    **17/07 (quinta, apresentação final)** - apresentação do resultado final  
- Documentar código e processos durante todo o projeto  
- Fazer update diário do relatório  
- Fazer update diário do código  
- O repositório deve ter um nome padrão: \<NOME DO ALUNO\>-AVALIAÇÃO

## Avaliação
- Evolução técnica com base nos resultados semanais
- Autonomia no desenvolvimento e impedimentos
- Organização (repositório, report, documentação, git)
