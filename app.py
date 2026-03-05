import gradio as gr
import requests
from datetime import datetime
import json

# URL do webhook n8n (substitua pela URL real do seu webhook)
N8N_WEBHOOK_URL = "http://localhost:5678/webhook-test/ticket"

def enviar_ticket(titulo, assunto):
    if not titulo or not assunto:
        return "❌ Erro: Preencha todos os campos!", ""
    
    # Preparar dados
    dados = {
        "titulo": titulo,
        "assunto": assunto,
        "data_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    
    try:
        # Enviar para n8n
        response = requests.post(N8N_WEBHOOK_URL, json=dados, timeout=10)
        
        if response.status_code == 200:
            resultado = response.json()
            card_info = f"""
✅ Ticket enviado com sucesso!

📋 **Card Criado:**
- **ID:** {resultado.get('card_id', 'N/A')}
- **Título:** {resultado.get('titulo', titulo)}
- **Descrição:** {resultado.get('assunto', assunto)}
- **Data/Hora:** {resultado.get('data_hora', dados['data_hora'])}
- **Status:** {resultado.get('status', 'Criado')}
            """
            return card_info, ""
        else:
            return f"❌ Erro ao enviar: {response.status_code}", ""
            
    except requests.exceptions.RequestException as e:
        return f"❌ Erro de conexão: {str(e)}", ""

# Interface Gradio
with gr.Blocks(title="Sistema de Tickets - Avengers Dev") as interface:
    gr.Markdown("# 🎫 Sistema de Gestão de Tickets")
    gr.Markdown("### Equipe Avengers Dev - Suporte Automatizado")
    
    with gr.Row():
        with gr.Column():
            titulo_input = gr.Textbox(
                label="Título do Ticket",
                placeholder="Ex: Erro no login do sistema",
                lines=1
            )
            assunto_input = gr.Textbox(
                label="Descrição/Assunto",
                placeholder="Descreva o problema em detalhes...",
                lines=5
            )
            enviar_btn = gr.Button("📤 Enviar Ticket", variant="primary")
        
        with gr.Column():
            resultado_output = gr.Textbox(
                label="Resultado",
                lines=10,
                interactive=False
            )
    
    enviar_btn.click(
        fn=enviar_ticket,
        inputs=[titulo_input, assunto_input],
        outputs=[resultado_output, titulo_input]
    )

if __name__ == "__main__":
    interface.launch(server_port=7860)
