"""
Módulo de telemetria do AgroSat.
Simula os parâmetros orbitais e de hardware do satélite multiespectral.
"""
import random
import json
from pathlib import Path

# Arquivo para persistir o estado atual da telemetria e o cenário selecionado
ESTADO_PATH = Path("data/telemetria_estado.json")

def inicializar_estado():
    """Define o estado inicial nominal para o AgroSat."""
    ESTADO_PATH.parent.mkdir(parents=True, exist_ok=True)
    estado_padrao = {
        "ciclo": 1,
        "cenario": "nominal",
        "temperatura_payload": 21.5,
        "bateria": 92.0,
        "ndvi_calibration": 0.95,
        "armazenamento": 35.0,
        "estabilidade_atitude": 0.02,
        "downlink_ativo": True
    }
    salvar_estado(estado_padrao)
    return estado_padrao

def salvar_estado(estado):
    """Salva o estado atual da telemetria no arquivo JSON."""
    with open(ESTADO_PATH, "w", encoding="utf-8") as f:
        json.dump(estado, f, indent=4)

def ler_estado():
    """Lê o estado atual da telemetria."""
    if not ESTADO_PATH.exists():
        return inicializar_estado()
    try:
        with open(ESTADO_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return inicializar_estado()

def configurar_cenario(nome_cenario):
    """Força a telemetria a entrar em um cenário específico para testes."""
    estado = ler_estado()
    estado["cenario"] = nome_cenario
    estado["ciclo"] += 1

    if nome_cenario == "nominal":
        estado["temperatura_payload"] = 20.0 + random.uniform(-2, 2)
        estado["bateria"] = 88.0 + random.uniform(-3, 3)
        estado["ndvi_calibration"] = 0.95 + random.uniform(-0.02, 0.02)
        estado["armazenamento"] = 30.0 + random.uniform(-5, 5)
        estado["estabilidade_atitude"] = 0.02 + random.uniform(-0.01, 0.01)
        estado["downlink_ativo"] = True

    elif nome_cenario == "superaquecimento":
        estado["temperatura_payload"] = 58.5 + random.uniform(-0.5, 0.5)
        estado["bateria"] = 75.0 + random.uniform(-2, 2)
        estado["ndvi_calibration"] = 0.88 + random.uniform(-0.03, 0.03)
        estado["armazenamento"] = 42.0 + random.uniform(-3, 3)
        estado["estabilidade_atitude"] = 0.04 + random.uniform(-0.01, 0.01)
        estado["downlink_ativo"] = True

    elif nome_cenario == "bateria_critica":
        estado["temperatura_payload"] = 22.0 + random.uniform(-1, 1)
        estado["bateria"] = 14.5 + random.uniform(-1, 1)
        estado["ndvi_calibration"] = 0.91 + random.uniform(-0.02, 0.02)
        estado["armazenamento"] = 55.0 + random.uniform(-5, 5)
        estado["estabilidade_atitude"] = 0.03 + random.uniform(-0.01, 0.01)
        estado["downlink_ativo"] = False

    elif nome_cenario == "instabilidade_atitude":
        estado["temperatura_payload"] = 23.5 + random.uniform(-1, 1)
        estado["bateria"] = 81.0 + random.uniform(-2, 2)
        estado["ndvi_calibration"] = 0.92 + random.uniform(-0.02, 0.02)
        estado["armazenamento"] = 38.0 + random.uniform(-3, 3)
        estado["estabilidade_atitude"] = 0.222 + random.uniform(-0.01, 0.01)
        estado["downlink_ativo"] = True

    elif nome_cenario == "armazenamento_cheio":
        estado["temperatura_payload"] = 24.0 + random.uniform(-1, 1)
        estado["bateria"] = 79.0 + random.uniform(-2, 2)
        estado["ndvi_calibration"] = 0.90 + random.uniform(-0.02, 0.02)
        estado["armazenamento"] = 96.5 + random.uniform(-0.5, 0.5)
        estado["estabilidade_atitude"] = 0.03 + random.uniform(-0.01, 0.01)
        estado["downlink_ativo"] = False

    salvar_estado(estado)
    return estado

def simular_drift(estado):
    """Aplica pequenas variações aleatórias ao estado atual (deriva natural do satélite)."""
    estado["temperatura_payload"] = max(5.0, min(80.0,
        estado["temperatura_payload"] + random.uniform(-0.5, 0.8)))
    estado["bateria"] = max(0.0, min(100.0,
        estado["bateria"] - random.uniform(0.1, 0.4)))
    estado["ndvi_calibration"] = max(0.0, min(1.0,
        estado["ndvi_calibration"] + random.uniform(-0.005, 0.005)))
    estado["armazenamento"] = max(0.0, min(100.0,
        estado["armazenamento"] + random.uniform(0.2, 1.0)))
    estado["estabilidade_atitude"] = max(0.0, min(1.0,
        estado["estabilidade_atitude"] + random.uniform(-0.003, 0.005)))
    estado["ciclo"] += 1
    salvar_estado(estado)
    return estado