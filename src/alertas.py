"""
Módulo de Alertas e Tomada de Decisão do AgroSat.
Define as regras de negócio em Python (thresholds), dispara alertas e
implementa as respostas automáticas do satélite (automação autônoma).
"""

def avaliar(dados):
    """
    Avalia a telemetria do satélite baseando-se em limites (thresholds).
    Retorna uma lista de dicionários de alertas ativos e o estado do sistema.
    """
    alertas = []
    acoes_mitigacao = []

    # 1. Avaliação de Temperatura do Payload
    temp = dados.get("temperatura_payload", 0)
    if temp > 55.0:
        alertas.append({
            "nivel": "CRITICO",
            "parametro": "Temperatura do Payload",
            "valor": f"{temp:.1f}°C",
            "threshold": "> 55.0°C",
            "mensagem": "🔴 TEMPERATURA CRÍTICA: Sensor multiespectral em risco de queima permanente!"
        })
        acoes_mitigacao.append("✅ AÇÃO AUTÔNOMA: Modo de Sobrevivência Térmica ativado. Sensores ópticos desligados.")
    elif temp > 40.0:
        alertas.append({
            "nivel": "AVISO",
            "parametro": "Temperatura do Payload",
            "valor": f"{temp:.1f}°C",
            "threshold": "> 40.0°C",
            "mensagem": "🟠 AVISO: Temperatura elevada. Sensibilidade espectral pode estar comprometida."
        })
        acoes_mitigacao.append("⚠️  Monitoramento térmico intensificado. Redução de 20% na carga operacional.")

    # 2. Avaliação de Bateria
    bateria = dados.get("bateria", 100)
    if bateria < 20.0:
        alertas.append({
            "nivel": "CRITICO",
            "parametro": "Bateria",
            "valor": f"{bateria:.1f}%",
            "threshold": "< 20.0%",
            "mensagem": "🔴 ENERGIA CRÍTICA: Risco de Safe Mode involuntário e perda de dados de voo!"
        })
        acoes_mitigacao.append("✅ AÇÃO AUTÔNOMA: Safe Mode ativado. Transmissores de alta potência desligados. Painéis solares reorientados para o Sol.")

    # 3. Avaliação de Estabilidade de Atitude
    atitude = dados.get("estabilidade_atitude", 0)
    if atitude > 0.15:
        alertas.append({
            "nivel": "CRITICO",
            "parametro": "Estabilidade de Atitude",
            "valor": f"{atitude:.3f}°",
            "threshold": "> 0.15°",
            "mensagem": "🔴 INSTABILIDADE CRÍTICA: Imagens multiespectrais borradas e inutilizáveis para NDVI!"
        })
        acoes_mitigacao.append("✅ AÇÃO AUTÔNOMA: Captura óptica suspensa. Giroscópios e propulsores de atitude acionados para correção de Nadir.")

    # 4. Avaliação de Armazenamento + Downlink
    armazenamento = dados.get("armazenamento", 0)
    downlink = dados.get("downlink_ativo", True)
    if armazenamento > 90.0 and not downlink:
        alertas.append({
            "nivel": "CRITICO",
            "parametro": "Buffer de Armazenamento",
            "valor": f"{armazenamento:.1f}%",
            "threshold": "> 90% + Downlink OFF",
            "mensagem": "🔴 BUFFER CRÍTICO: Armazenamento quase cheio sem janela de downlink disponível!"
        })
        acoes_mitigacao.append("✅ AÇÃO AUTÔNOMA: Gravação de novas imagens congelada. Rádio banda X em prontidão máxima para descarga na próxima janela.")

    # 5. Verificação de NDVI baixo
    ndvi = dados.get("ndvi_calibration", 1.0)
    if ndvi < 0.40:
        alertas.append({
            "nivel": "AVISO",
            "parametro": "Calibração NDVI",
            "valor": f"{ndvi:.2f}",
            "threshold": "< 0.40",
            "mensagem": "🟠 AVISO NDVI: Sensor multiespectral com calibração degradada. Dados de vegetação imprecisos."
        })
        acoes_mitigacao.append("⚠️  Recalibração de sensor agendada para próximo passe sobre target de calibração.")

    return {
        "alertas": alertas,
        "acoes_mitigacao": acoes_mitigacao,
        "status_geral": "CRITICO" if any(a["nivel"] == "CRITICO" for a in alertas)
                        else "AVISO" if alertas else "NOMINAL"
    }