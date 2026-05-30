# 🚀 Mission Control AI — AgroSat-1 (Trilha 1: Sensoriamento Agrícola)

Este repositório contém a implementação completa do **AgroSat-1**, um sistema interativo de monitoramento de telemetria de voo e tomada de decisão autônoma acoplado a uma inteligência artificial generativa. 

Desenvolvido como projeto final da **Global Solution 2026.1** para a disciplina de **Prompt Engineering and Artificial Intelligence** na **FIAP (Ciência da Computação)**, sob a orientação do **Prof. Jorge Luiz Gomes**.

---

## 👥 Integrantes do Grupo

* João Pedro Camperlingo — RM: 568957 — Turma: 1CCPG
* Lucas Silva de Abreu — RM: 572321 — Turma: 1CCPG 

---

## 🛰️ O que o projeto faz
O **AgroSat-1** simula um satélite de sensoriamento multiespectral em órbita baixa (similar ao CBERS-4A ou satélites da Planet Labs). O sistema:
1. **Coleta e Simula Telemetria em Tempo Real** através de lógica Python pura (ciclo orbital, bateria, temperatura óptica, calibração NDVI, estabilidade angular, armazenamento buffer e conexão downlink).
2. **Dispara Alertas de Forma Autônoma** usando regras de negócio rígidas (thresholds) implementadas em Python.
3. **Executa Mitigações de Voo Imediatas (Automação Autônoma)** para proteger a integridade eletrônica e de dados da aeronave (ex: ativação de modo de sobrevivência, suspensão óptica protetiva ou acionamento de propulsores de atitude).
4. **Integra IA Generativa (Ollama Cloud - gpt-oss:120b)** para interpretar a telemetria, explicar a ação autônoma de bordo e traduzir com riqueza de detalhes a consequência prática e prejuízos operacionais imediatos para os produtores agrícolas e seguradoras no campo brasileiro.

---

## 💼 Proposta de Valor & Modelo de Negócio (Novidade 2026.1)

Esta seção atende especificamente à **Frente 6** da Rubrica de Avaliação (1,0 ponto):

### 1. Qual o problema real terrestre que esta missão resolve?
O AgroSat-1 resolve a **lacuna de informação ágil para o manejo de precisão e gestão de riscos climáticos**. Sem satélites saudáveis capturando imagens multiespectrais diárias do solo, cooperativas agrícolas brasileiras ficam sem o índice NDVI (Vigor Vegetativo). Isso impossibilita a detecção precoce de pragas (como a ferrugem asiática na soja), atrasa a dosagem correta de fertilizantes nitrogenados e impede o acionamento célere de apólices financeiras em caso de secas severas.

### 2. Quem paga pela solução?
Operamos em um modelo **Híbrido e Corporativo**:
* **Setor Privado (Cooperativas Agrícolas e Agroindústrias):** Pagam para fornecer aos seus agrônomos e produtores cooperados alertas de estresse hídrico e anomalias foliares diretamente em seus softwares de gestão de frotas.
* **Setor Híbrido (Grandes Corretoras de Seguro Agrícola e Bancos Operadores de Crédito):** Contratam nossos feeds de dados para validar quebras de safra históricas de forma remota, auditando as propriedades para liberação de financiamentos com base em dados de radar e refletância multiespectral.

### 3. Métrica de Impacto
Se a constelação AgroSat-1 mantiver 100% de disponibilidade orbital e download contínuo ao longo de 1 ano:
* **4.2 milhões de hectares** de plantações de grãos no Mato Grosso e Goiás serão monitorados ativamente contra surtos biológicos de pragas.
* **15% de redução média** no desperdício de água e gastos elétricos em pivôs centrais de irrigação inteligente de café em Minas Gerais.
* **R$ 180 milhões** em liquidações de seguros baseadas em índices de calibração foliar serão desburocratizadas e liberadas em menos de 48 horas para agricultores afetados por estiagem no Sul do Brasil, evitando falências em cadeia.

### 4. Modelo de Negócio
Utilizamos o modelo de **Dados-como-Serviço (DaaS)** faturado via assinatura recorrente **B2B SaaS**. Nós não vendemos o satélite físico; licenciamos o acesso à nossa plataforma de inteligência de dados, mapas georreferenciados calibrados e APIs de telemetria histórica de refletância de solo.

---

## 🎭 Personas Terrestres Atendidas
* **Produtor Rural e Engenheiro Agrônomo Cooperado:** Depende do índice de calibração NDVI (Vigor Vegetativo) e de mapas de evapotranspiração para aplicar fertilizantes em taxa variável e otimizar janelas críticas de colheita.
* **Corretor de Seguro Agrícola Baseado em Índice:** Utiliza o histórico do sensor multiespectral para comprovar secas extremas regionalizadas e emitir laudos automatizados de quebra de safra para fins de sinistro.

---

## 🛠️ Tecnologias Utilizadas
* **Python 3.14+** (Núcleo lógico estruturado)
* **Ollama Cloud API** (Modelo avançado `gpt-oss:120b` via token de autenticação em Bearer)
* **python-dotenv (v1.0.1)** (Armazenamento seguro de segredos de desenvolvimento no `.env`)
* **Rich (v13.9.4)** (Renderização de interfaces TUI ricas, tabelas, caixas coloridas e banners)
* **prompt-toolkit (v3.0.52)** (Linha de prompt interativa avançada com histórico e estilização do cursor)
* **pyfiglet (v1.0.4)** (Renderização de arte de cabeçalho em ASCII)

---

## 🚀 Como Executar

### 1. Clonar o repositório
```bash
git clone https://github.com/SEU_USUARIO/mission-control-ai.git
cd mission-control-ai
```

### 2. Criar e Ativar Ambiente Virtual (.venv)
No terminal Windows (PowerShell):
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Instalar Dependências Fixadas
```bash
pip install -r requirements.txt
```

### 4. Configurar as Variáveis de Ambiente (.env)
1. Acesse o painel oficial do [Ollama Cloud](https://ollama.com) e crie sua conta gratuita.
2. Nas configurações da sua conta, clique em **Generate API Key**.
3. Crie um arquivo `.env` na raiz do seu projeto (você pode copiar o `.env.example`) e adicione sua chave obtida:
```env
OLLAMA_API_KEY=sua_chave_do_ollama_aqui_sem_aspas
```
*(Nota: O arquivo `.env` real já está listado no `.gitignore` e NUNCA será commitado para a nuvem pública, evitando a penalidade de -2,0 pontos).*

### 5. Executar a TUI Interativa
```bash
python main.py
```

---

## 🎬 Vídeo de Demonstração
https://youtu.be/3op9ysw18T0

---

## 📸 Demonstração do Painel

Aqui estão as capturas de tela do sistema **AgroSat-1** em execução real no terminal:

### 1. Estado Nominal do Satélite (Operação de Rotina)
![Status normal da missão](assets/screenshot_normal.png)

### 2. Disparo de Alerta de Crise (Bateria Crítica 14.5%)
![Alerta crítico do satélite](assets/screenshot_alerta.png)

### 3. Diagnóstico e Tradução de Impacto pela IA Generativa
![Análise de impacto da IA](assets/screenshot_analise.png)

---

## 📊 Cenários de Teste Demonstrados & Executados

Nosso sistema conta com comandos de simulação integrados (`/cenario <nome>`) no terminal para que você possa disparar e gravar cada anomalia física ao vivo:

1. **Operação Normal (`/cenario nominal`):**  
   Todos os parâmetros estão em zona verde. A IA confirma estabilidade física do AgroSat-1 e a transmissão ideal de mapas multiespectrais a cooperativas parceiras.
2. **Temperatura Crítica (`/cenario superaquecimento`):**  
   Payload óptico atinge **58.5°C** (threshold > 55.0°C). O satélite desliga o sensor para proteção térmica (automação) e a IA traduz o apagão das fotos para a quebra de monitoramento de ferrugem na soja em Sorriso (MT).
3. **Energia Crítica (`/cenario bateria_critica`):**  
   Bateria cai a **14.5%** (threshold < 20.0%). O satélite entra em *Safe Mode* desligando transmissores de alta largura e apontando painéis para o sol. A IA analisa o congelamento da liberação de seguros agrícolas no RS por falta de laudos de seca históricos.
4. **Instabilidade de Atitude (`/cenario instabilidade_atitude`):**  
   Apontamento desvia **0.222°** do Nadir (threshold > 0.15°). Captura suspensa para evitar armazenamento de imagens borradas inúteis. A IA detalha o prejuízo de tratores autônomos adubando fora do contorno da safra.
5. **Armazenamento Buffer Cheio (`/cenario armazenamento_cheio`):**  
   Buffer flash atinge **96.5%** com downlink desligado (threshold > 90%). Gravação congelada e rádio banda X em prontidão de descarga máxima. A IA reporta o voo cego sobre bacias produtoras sem poder tirar novas fotos.

---

## 🧠 System Prompt Utilizado
O system prompt completo focado na persona técnica aeroespacial e agronômica está localizado e documentado em [prompts/system_prompt.md](prompts/system_prompt.md).

Ele implementa a técnica de **Few-Shot Prompting** com exemplos claros de telemetria desestruturada $\rightarrow$ resposta técnica estruturada e impacto social geolocalizado em português brasileiro.

---

## 🔎 Limitações Conhecidas (Honestidade Técnica)
* **Simulador Determinístico de Órbitas:** O simulador de evolução temporal é linear-estocástico simples em Python e não roda modelos de gravidade kepleriana complexa ou simulação de decaimento atmosférico de órbita real.
* **Modelo Não-Conversacional Histórico:** A integração atual com a Ollama Cloud API passa o frame de telemetria do ciclo corrente e a pergunta atual de forma independente. O sistema não mantém persistência do histórico completo de chats anteriores em bancos de dados nosql embarcados para contexto infinito (limita-se ao ciclo temporal corrente de telemetria injetado no prompt).
