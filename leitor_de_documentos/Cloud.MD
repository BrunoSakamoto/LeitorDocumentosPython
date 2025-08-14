# Google Cloud Platform

## 🧱 Fluxo de Funcionamento

```mermaid
graph TD;
  Usuario --> APIGateway;
  APIGateway --> CloudRun-FastAPI;  
  CloudRun-FastAPI --> CloudSQL-PostgreSQL;
  Usuario --> CloudRun-ReactFrontend;
```

## ✅ Visão Geral da Arquitetura
- Cloud SQL (PostgreSQL): banco de dados gerenciado.

- Cloud Run: executa os containers (backend e frontend).

- API Gateway: entrada pública que roteia requisições para o backend.

- Cloud Build: constrói as imagens Docker e as envia para o Container Registry.

---

## 📊 Ordem de Implementação

| Ordem | Etapa                                     | Serviço GCP      | Arquivo                  | Objetivo                                                                 |
|-------|-------------------------------------------|------------------|-------------------------------------|--------------------------------------------------------------------------|
| 1     | Escrever código FastAPI                   | Local            | `main.py`, `requirements.txt`       | Implementar a lógica da API                                              |
| 2     | Criar Dockerfile                          | Local            | `Dockerfile`                        | Definir como containerizar a API                                         |
| 3     | Criar pipeline Cloud Build                | Cloud Build      | `cloudbuild.yaml`                   | Automatizar build e deploy para Cloud Run                                |
| 4     | Enviar código para Cloud Build            | Cloud Build      | `...`                               | Iniciar o pipeline para gerar imagem e fazer deploy                      |
| 5     | Deploy da API no Cloud Run                | Cloud Run        | Feito no cloudbuild.yaml            | Executar a API como container escalável                                  |
| 6     | Copiar a URL do serviço do Cloud Run      | -                | `...`                               | Usar no backend do API Gateway                                           |
| 7     | Criar especificação OpenAPI para o Gateway| Local            | `openapi.yaml`                      | Definir rotas e apontar para o backend do Cloud Run                      |
| 8    | Criar a API no API Gateway                | API Gateway      | `...`                                | Criar entidade de API no gateway                                         |
| 9    | Criar a config da API (OpenAPI + Backend) | API Gateway      | `...`                                | Associar spec OpenAPI e backend (Cloud Run)                              |
| 10    | Criar o Gateway                           | API Gateway      | `...`                               | Expor a API com URL pública e segura                                     |
| 11    | Acessar a API pelo Gateway                | -                | URL pública do gateway              | Testar e consumir a API FastAPI via endpoint gerenciado                  |
