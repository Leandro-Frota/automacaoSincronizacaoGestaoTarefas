# 🎫 Sistema de Gestão Automática de Tickets - Avengers Dev

Sistema completo de automação de tickets de suporte com integração n8n, Google Sheets e interface Gradio.

## 📋 Componentes

1. **Frontend Python (Gradio)** - Interface para cadastro de tickets
2. **Fluxo n8n** - Automação de processamento e registro
3. **Google Sheets** - Armazenamento de histórico

## 🚀 Instalação

### 1. Instalar dependências Python

```bash
pip install -r requirements.txt
```

### 2. Configurar n8n

#### Opção A: Docker (Recomendado)
```bash
docker run -it --rm --name n8n -p 5678:5678 n8nio/n8n
```

#### Opção B: NPM
```bash
npm install n8n -g
n8n start
```

### 3. Importar o Fluxo n8n

1. Acesse http://localhost:5678
2. Faça login/crie uma conta
3. Clique em "Workflows" → "Import from File"
4. Selecione o arquivo `n8n_workflow.json`
5. Ative o workflow

### 4. Configurar Google Sheets

1. No n8n, vá em "Credentials" → "Add Credential"
2. Selecione "Google Sheets OAuth2 API"
3. Siga o processo de autenticação
4. Crie uma planilha no Google Sheets
5. Copie o ID da planilha (da URL)
6. No n8n, configure a variável de ambiente `GOOGLE_SHEET_ID` ou substitua diretamente no nó

**Estrutura da Planilha (Linha 1 - Cabeçalhos):**
- Coluna A: Título
- Coluna B: Assunto
- Coluna C: Data/Hora
- Coluna D: Status

### 5. Obter URL do Webhook

1. No workflow n8n, clique no nó "Webhook Receber Ticket"
2. Copie a "Production URL" (ex: `http://localhost:5678/webhook/ticket`)
3. Cole no arquivo `app.py` na variável `N8N_WEBHOOK_URL`

## ▶️ Executar

```bash
python app.py
```

Acesse: http://localhost:7860

## 🔄 Fluxo de Funcionamento

```
Frontend (Gradio)
    ↓ POST /webhook/ticket
Webhook n8n
    ↓
Google Sheets (Registro)
    ↓
Criar Card Nativo
    ↓
Resposta → Frontend
```

## 📊 Estrutura do Fluxo n8n

1. **Webhook Receber Ticket** - Recebe POST com dados do ticket
2. **Registrar no Google Sheets** - Salva histórico na planilha
3. **Criar Card Nativo** - Gera card com ID único
4. **Responder ao Frontend** - Retorna JSON com informações do card

## 📦 Dados Enviados

```json
{
  "titulo": "Título do ticket",
  "assunto": "Descrição detalhada",
  "data_hora": "2024-01-01 12:00:00"
}
```

## 📤 Resposta do n8n

```json
{
  "card_id": "CARD-1234567890",
  "titulo": "Título do ticket",
  "assunto": "Descrição detalhada",
  "data_hora": "2024-01-01 12:00:00",
  "status": "Criado",
  "prioridade": "Normal",
  "lista": "A Fazer"
}
```

## 🔧 Personalização

### Integrar com Trello/Jira/Asana

Substitua o nó "Criar Card Nativo" por:
- **Trello**: Nó "Trello" → Create Card
- **Jira**: Nó "Jira" → Create Issue
- **Asana**: Nó "Asana" → Create Task

### Adicionar Prioridade

1. No frontend, adicione campo de seleção de prioridade
2. Inclua no payload enviado
3. Ajuste o fluxo n8n para processar a prioridade

## 🛠️ Troubleshooting

- **Erro de conexão**: Verifique se o n8n está rodando e a URL do webhook está correta
- **Google Sheets não registra**: Confirme as credenciais e permissões da planilha
- **Timeout**: Aumente o timeout no `requests.post()` se necessário

## 👥 Equipe Avengers Dev

Sistema desenvolvido para automatizar o fluxo de suporte e eliminar trabalho manual.
