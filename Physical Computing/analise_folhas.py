"""
AgroSpace - Modulo de Analise de Folhas
=========================================
Usa OpenCV para analisar a saude de folhas/plantas em tempo real pela webcam.
Classifica a folha em: SAUDAVEL, POSSIVEL ESTRESSE ou POSSIVEL PRAGA/DOENCA
com base na proporcao de pixels verdes, amarelados e marrons.

Tecnica: segmentacao de cor no espaco HSV.
"""

import cv2
import numpy as np


# Faixas de cor no espaco HSV (Hue, Saturation, Value)
# Verde saudavel
VERDE_BAIXO = np.array([35, 40, 40])
VERDE_ALTO = np.array([85, 255, 255])

# Amarelo (estresse hidrico / senescencia)
AMARELO_BAIXO = np.array([20, 40, 40])
AMARELO_ALTO = np.array([34, 255, 255])

# Marrom / manchas (possivel praga ou doenca)
MARROM_BAIXO = np.array([5, 40, 20])
MARROM_ALTO = np.array([19, 255, 200])


def analisar_frame(frame):
    """
    Analisa um frame e retorna o diagnostico + percentuais + mascara visual.

    Retorna: (diagnostico, cor_diagnostico, percentuais, frame_anotado)
    """
    # Converte BGR (padrao OpenCV) para HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Cria mascaras para cada faixa de cor
    mascara_verde = cv2.inRange(hsv, VERDE_BAIXO, VERDE_ALTO)
    mascara_amarelo = cv2.inRange(hsv, AMARELO_BAIXO, AMARELO_ALTO)
    mascara_marrom = cv2.inRange(hsv, MARROM_BAIXO, MARROM_ALTO)

    # Conta pixels de cada cor
    total_verde = cv2.countNonZero(mascara_verde)
    total_amarelo = cv2.countNonZero(mascara_amarelo)
    total_marrom = cv2.countNonZero(mascara_marrom)
    total_planta = total_verde + total_amarelo + total_marrom

    # Evita divisao por zero quando nao ha planta no quadro
    if total_planta < 5000:
        return ("APROXIME UMA FOLHA", (200, 200, 200),
                {"verde": 0, "amarelo": 0, "marrom": 0}, frame)

    # Calcula percentuais
    pct_verde = (total_verde / total_planta) * 100
    pct_amarelo = (total_amarelo / total_planta) * 100
    pct_marrom = (total_marrom / total_planta) * 100

    percentuais = {
        "verde": round(pct_verde, 1),
        "amarelo": round(pct_amarelo, 1),
        "marrom": round(pct_marrom, 1),
    }

    # Logica de diagnostico
    if pct_marrom > 25:
        diagnostico = "POSSIVEL PRAGA/DOENCA"
        cor = (0, 0, 255)  # vermelho (BGR)
    elif pct_amarelo > 30:
        diagnostico = "POSSIVEL ESTRESSE HIDRICO"
        cor = (0, 200, 255)  # amarelo/laranja
    elif pct_verde > 60:
        diagnostico = "FOLHA SAUDAVEL"
        cor = (0, 200, 0)  # verde
    else:
        diagnostico = "ATENCAO - VERIFICAR"
        cor = (0, 180, 255)  # laranja

    # Cria visualizacao: combina as mascaras coloridas
    visual = frame.copy()
    # Destaca regioes detectadas com leve sobreposicao
    overlay = np.zeros_like(frame)
    overlay[mascara_verde > 0] = (0, 150, 0)
    overlay[mascara_amarelo > 0] = (0, 200, 200)
    overlay[mascara_marrom > 0] = (0, 0, 150)
    visual = cv2.addWeighted(visual, 0.7, overlay, 0.3, 0)

    return diagnostico, cor, percentuais, visual


def desenhar_painel(frame, diagnostico, cor, percentuais):
    """Desenha um painel informativo sobre o frame."""
    altura, largura = frame.shape[:2]

    # Painel semitransparente no topo
    painel = frame.copy()
    cv2.rectangle(painel, (0, 0), (largura, 110), (20, 20, 20), -1)
    frame = cv2.addWeighted(painel, 0.6, frame, 0.4, 0)

    # Titulo
    cv2.putText(frame, "AgroSpace - Analise de Folha", (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (74, 222, 128), 2)

    # Diagnostico
    cv2.putText(frame, diagnostico, (15, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, cor, 2)

    # Percentuais
    texto_pct = (f"Verde: {percentuais['verde']}%  "
                 f"Amarelo: {percentuais['amarelo']}%  "
                 f"Marrom: {percentuais['marrom']}%")
    cv2.putText(frame, texto_pct, (15, 95),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (220, 220, 220), 1)

    # Barra de saude (verde) na base
    barra_largura = int((percentuais['verde'] / 100) * (largura - 30))
    cv2.rectangle(frame, (15, altura - 30), (largura - 15, altura - 15),
                  (60, 60, 60), -1)
    cv2.rectangle(frame, (15, altura - 30), (15 + barra_largura, altura - 15),
                  (0, 200, 0), -1)
    cv2.putText(frame, "Indice de saude (verde)", (15, altura - 38),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)

    return frame


def executar():
    """Loop principal do modulo de analise de folhas."""
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERRO: Nao foi possivel acessar a webcam.")
        return

    print("Modulo de Analise de Folhas iniciado.")
    print("Aproxime uma folha/planta da camera. Pressione 'Q' para voltar ao menu.")

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        # Espelha horizontalmente (mais natural para o usuario)
        frame = cv2.flip(frame, 1)

        diagnostico, cor, percentuais, visual = analisar_frame(frame)
        visual = desenhar_painel(visual, diagnostico, cor, percentuais)

        cv2.putText(visual, "Pressione Q para voltar", (15, visual.shape[0] - 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.45, (150, 150, 150), 1)

        cv2.imshow("AgroSpace - Analise de Folha", visual)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    executar()
