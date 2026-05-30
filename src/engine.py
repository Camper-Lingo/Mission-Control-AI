"""
Motor de análise da Mission Control AI - AgroSat.
Combina a telemetria, detecção de alertas em Python e chamadas à API da IA.
"""
import os
import json
from ollama import Client
from dotenv import load_dotenv
from pathlib import Path
from src import telemetria, alertas

load_dotenv()

# Identificação da trilha obrigatória
TRILHA = "agrosat"

# Inicializa o cliente Ollama Cloud
api_key = os.environ.get('OLLAMA_API_KEY', '').strip()
usando_api_real = bool(api_key and api_key != "INSIRA_SUA_API_KEY_AQUI")

client = None
if usando_api_real:
    try:
        client = Client(
            host="https://ollama.com",
            headers={'Authorization': 'Bearer ' + api_key}
        )
    except Exception:
        usando_api_real = False

def llm(prompt, system=None, max_tokens=1000, temperature=0.3):
    """Envia o prompt ao modelo gpt-oss:120b via Ollama Cloud."""
    global usando_api_real, client
    if not usando_api_real or not client:
        return mock_llm_response(prompt, system)

    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    try:
        response = client.chat(
            model="gpt-oss:120b",
            messages=messages,
            options={"num_predict": max_tokens, "temperature": temperature},
            stream=False
        )
        return response['message']['content'].strip()
    except Exception as e:
        return (
            f"⚠️  [Ollama Cloud offline ou limite excedido. Ativando Backup Interno de Voo]\n\n"
            f"{mock_llm_response(prompt, system)}"
        )

def load_system_prompt():
    """Lê o system prompt do arquivo prompts/system_prompt.md"""
    path = Path("prompts/system_prompt.md")
    if path.exists():
        return path.read_text(encoding="utf-8")
    return "Você é um engenheiro de missão espacial da constelação AgroSat, especializado em sensoriamento remoto agrícola no Brasil."

def mock_llm_response(prompt, system=None):
    """Resposta simulada para quando a API não está disponível."""
    return (
        "🛰️  **AgroSat-1 Mission Control AI — Modo Offline**\n\n"
        "**Análise de Voo Autônoma Ativada:**\n"
        "Os sistemas de bordo detectaram a anomalia reportada. A telemetria foi processada "
        "internamente pelos algoritmos de diagnóstico de voo embarcados.\n\n"
        "**Impacto Operacional Estimado:**\n"
        "A falha atual compromete diretamente a cadeia de entrega de mapas NDVI para as "
        "cooperativas agrícolas parceiras no Centro-Oeste brasileiro. Fazendas de soja em "
        "Sorriso (MT) e Rondonópolis (MT) podem não receber os índices de vigor vegetativo "
        "necessários para calibração de dosagem de fertilizantes nitrogenados nesta janela orbital.\n\n"
        "**Ação Recomendada:** Aguardar restabelecimento da conexão com o servidor Ollama Cloud "
        "e inserir a API Key válida no arquivo `.env` para diagnóstico completo da IA."
    )

def analisar_telemetria(pergunta_usuario=None):
    """
    Função principal: lê telemetria, avalia alertas e chama a IA.
    Retorna um dict com dados, alertas e a resposta da IA.
    """
    # 1. Ler estado atual
    dados = telemetria.ler_estado()

    # 2. Avaliar alertas via lógica Python pura
    resultado_alertas = alertas.avaliar(dados)

    # 3. Montar prompt técnico para a IA
    system_prompt = load_system_prompt()

    alerta_text = ""
    if resultado_alertas["alertas"]:
        alerta_text = "\n\n⚠️  ALERTAS ATIVOS:\n" + "\n".join(
            f"- [{a['nivel']}] {a['parametro']}: {a['valor']} (Threshold: {a['threshold']})"
            for a in resultado_alertas["alertas"]
        )
        alerta_text += "\n\nACÕES AUTÔNOMAS EXECUTADAS:\n" + "\n".join(
            resultado_alertas["acoes_mitigacao"]
        )

    telemetria_text = f"""
TELEMETRIA DO AGROSAT-1 — CICLO ORBITAL #{dados.get('ciclo', 1)}
Cenário Ativo: {dados.get('cenario', 'nominal').upper()}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
• Temperatura do Payload Óptico : {dados.get('temperatura_payload', 0):.1f}°C
• Nível de Bateria              : {dados.get('bateria', 0):.1f}%
• Calibração NDVI               : {dados.get('ndvi_calibration', 0):.2f}
• Buffer de Armazenamento       : {dados.get('armazenamento', 0):.1f}%
• Estabilidade de Atitude       : {dados.get('estabilidade_atitude', 0):.3f}° (desvio do Nadir)
• Janela de Downlink            : {'ATIVA ✅' if dados.get('downlink_ativo') else 'INATIVA ❌'}
• Status Geral                  : {resultado_alertas['status_geral']}
{alerta_text}
"""

    if pergunta_usuario:
        prompt_final = f"{telemetria_text}\n\nPergunta do operador: {pergunta_usuario}"
    else:
        prompt_final = f"{telemetria_text}\n\nCom base nesta telemetria, forneça um diagnóstico técnico completo do estado do AgroSat-1 e o impacto operacional imediato para o agronegócio brasileiro."

    # 4. Chamar a IA
    resposta_ia = llm(prompt_final, system=system_prompt)

    return {
        "dados": dados,
        "alertas": resultado_alertas,
        "telemetria_formatada": telemetria_text,
        "resposta_ia": resposta_ia
    }