#  AgroSpace — Visão Computacional (Physical Computing)

> Sistema de visão computacional em tempo real que conecta a câmera ao ecossistema **AgroSpace**, oferecendo diagnóstico de saúde de lavouras e controle por gestos para o produtor rural.

---

##  Integrante

| Nome | RM |
|------|----|
| João Boht | 558690 |

---

##  Sobre o Projeto

Este projeto usa **OpenCV** e **MediaPipe** para processar imagens da webcam em tempo real, com dois módulos integrados num menu:

### 1.  Análise de Folhas (OpenCV)
Aproxime uma folha ou planta da câmera e o sistema diagnostica a saúde da lavoura analisando a **proporção de cores** no espaço HSV:

- **Verde** → folha saudável
- **Amarelo** → possível estresse hídrico
- **Marrom/manchas** → possível praga ou doença

Exibe percentuais em tempo real e um "índice de saúde" visual. Conecta diretamente com a missão do AgroSpace de ajudar o produtor a detectar problemas na lavoura cedo.

### 2.  Controle por Gestos (MediaPipe)
Detecta a mão e conta os dedos levantados para navegar um **dashboard simulado do AgroSpace sem tocar na tela** — útil para o produtor que está no campo com as mãos ocupadas ou sujas:

| Gesto | Ação |
|-------|------|
| Punho (0 dedos) | Menu inicial |
| 1 dedo | Ver Fazendas |
| 2 dedos | Ver Alertas |
| 3 dedos | Ver Clima |
| 5 dedos (mão aberta) | Atualizar dados |
|  Joinha | Confirmar |

---

##  Tecnologias

| Tecnologia | Uso |
|-----------|-----|
| Python 3.9+ | Linguagem |
| OpenCV | Captura de vídeo e análise de cor (HSV) |
| MediaPipe | Detecção de mão e landmarks (21 pontos) |
| NumPy | Operações com matrizes de pixels |

---

##  Estrutura

```
.
├── main.py                  # Menu principal (ponto de entrada)
├── analise_folhas.py        # Módulo OpenCV - saúde da lavoura
├── controle_gestos.py       # Módulo MediaPipe - gestos da mão
├── requirements.txt         # Dependências
└── README.md
```

---

##  Como Executar

### Pré-requisitos
- Python 3.9 ou superior
- Webcam

### Instalação

```bash
# 1. (Opcional) Crie um ambiente virtual
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows

# 2. Instale as dependências
pip install -r requirements.txt

# 3. Execute o menu principal
python main.py
```

### Uso

1. Ao rodar `python main.py`, escolha o módulo no menu (1 ou 2)
2. A janela da webcam abre com o módulo escolhido
3. Pressione **Q** a qualquer momento para voltar ao menu
4. No menu, digite **0** para sair

---

## Como Funciona (técnico)

### Análise de Folhas
1. Captura o frame da webcam (BGR)
2. Converte para o espaço de cor **HSV** (mais robusto para segmentação de cor que RGB)
3. Cria **máscaras** para faixas de verde, amarelo e marrom com `cv2.inRange()`
4. Conta os pixels de cada cor com `cv2.countNonZero()`
5. Calcula percentuais e aplica regras de diagnóstico
6. Sobrepõe uma visualização colorida das regiões detectadas

### Controle por Gestos
1. Captura o frame e converte para RGB (exigência do MediaPipe)
2. `MediaPipe Hands` detecta os **21 landmarks** da mão
3. Compara a posição (Y) das pontas dos dedos com as juntas para saber se está levantado
4. O polegar usa comparação no eixo X (considerando mão direita/esquerda)
5. Mapeia a combinação de dedos para uma ação do dashboard

---

##  Demonstração

O arquivo `demo_analise_folha.png` mostra um exemplo do painel de análise. Em execução real, o sistema processa ~30 frames por segundo da webcam.

---

##  Conexão com AgroSpace e ODS

Este módulo estende a plataforma AgroSpace para o **mundo físico**: além dos dados de satélite (NASA POWER), o produtor pode usar a própria câmera do celular/computador para um diagnóstico visual imediato da lavoura.

- **ODS 2** — Fome Zero e Agricultura Sustentável
- **ODS 13** — Ação Contra a Mudança Climática

---

##  Relação com a Indústria Espacial

A mesma tecnologia de **visão computacional e análise de imagem** usada aqui é a base do **sensoriamento remoto por satélite** — satélites de observação da Terra analisam índices de vegetação (como o NDVI) usando exatamente esses princípios de análise espectral. Este projeto traz essa tecnologia "do espaço para a palma da mão" do produtor.

---

João Boht — RM 558690 — Global Solution FIAP 2026/1
