"""
AgroSpace - Modulo de Controle por Gestos
===========================================
Usa MediaPipe Hands para detectar a mao e reconhecer gestos em tempo real.
Conta dedos levantados e interpreta gestos para navegar um "dashboard" simulado
do AgroSpace sem tocar na tela - util para o produtor com as maos sujas no campo.

Gestos reconhecidos:
  - 0 dedos (punho)      -> Menu inicial
  - 1 dedo               -> Ver Fazendas
  - 2 dedos              -> Ver Alertas
  - 5 dedos (mao aberta) -> Atualizar dados
  - Joinha (so polegar)  -> Confirmar
"""

import cv2
import mediapipe as mp


mp_hands = mp.solutions.hands
mp_desenho = mp.solutions.drawing_utils
mp_estilos = mp.solutions.drawing_styles

# IDs das pontas dos dedos no modelo MediaPipe (21 pontos por mao)
PONTAS_DEDOS = [4, 8, 12, 16, 20]  # polegar, indicador, medio, anelar, mindinho


def contar_dedos(landmarks, mao_handedness):
    """
    Conta quantos dedos estao levantados.
    Retorna (quantidade, lista_de_dedos_levantados).
    """
    dedos = []

    # Polegar: compara X (depende se e mao esquerda ou direita)
    if mao_handedness == "Right":
        dedos.append(landmarks[PONTAS_DEDOS[0]].x < landmarks[PONTAS_DEDOS[0] - 1].x)
    else:
        dedos.append(landmarks[PONTAS_DEDOS[0]].x > landmarks[PONTAS_DEDOS[0] - 1].x)

    # Outros 4 dedos: compara Y (ponta acima da juncao = levantado)
    for id_ponta in PONTAS_DEDOS[1:]:
        dedos.append(landmarks[id_ponta].y < landmarks[id_ponta - 2].y)

    return sum(dedos), dedos


def interpretar_gesto(qtd_dedos, dedos):
    """Mapeia a quantidade/combinacao de dedos para uma acao do dashboard."""
    # Joinha: so o polegar levantado
    if dedos[0] and not any(dedos[1:]):
        return "CONFIRMAR (joinha)", (0, 200, 0)

    mapa = {
        0: ("MENU INICIAL", (200, 200, 200)),
        1: ("VER FAZENDAS", (255, 191, 0)),
        2: ("VER ALERTAS", (0, 165, 255)),
        3: ("VER CLIMA", (255, 100, 200)),
        4: ("VER RELATORIOS", (200, 100, 255)),
        5: ("ATUALIZAR DADOS", (74, 222, 128)),
    }
    return mapa.get(qtd_dedos, ("...", (150, 150, 150)))


def desenhar_painel(frame, acao, cor, qtd_dedos):
    """Desenha o painel do dashboard simulado."""
    altura, largura = frame.shape[:2]

    painel = frame.copy()
    cv2.rectangle(painel, (0, 0), (largura, 110), (20, 20, 20), -1)
    frame = cv2.addWeighted(painel, 0.6, frame, 0.4, 0)

    cv2.putText(frame, "AgroSpace - Controle por Gestos", (15, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (74, 222, 128), 2)
    cv2.putText(frame, f"Acao: {acao}", (15, 65),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, cor, 2)
    cv2.putText(frame, f"Dedos detectados: {qtd_dedos}", (15, 95),
                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (220, 220, 220), 1)

    # Legenda de gestos na base
    legenda = "1=Fazendas 2=Alertas 5=Atualizar Joinha=Confirmar"
    cv2.putText(frame, legenda, (15, altura - 20),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (150, 150, 150), 1)

    return frame


def executar():
    """Loop principal do modulo de controle por gestos."""
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("ERRO: Nao foi possivel acessar a webcam.")
        return

    print("Modulo de Controle por Gestos iniciado.")
    print("Mostre a mao para a camera. Pressione 'Q' para voltar ao menu.")

    with mp_hands.Hands(
        max_num_hands=1,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.6,
    ) as hands:

        while True:
            ok, frame = cap.read()
            if not ok:
                break

            frame = cv2.flip(frame, 1)
            # MediaPipe trabalha em RGB
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            resultado = hands.process(rgb)

            acao, cor, qtd = "Mostre a mao", (150, 150, 150), 0

            if resultado.multi_hand_landmarks:
                for idx, mao_landmarks in enumerate(resultado.multi_hand_landmarks):
                    # Desenha o esqueleto da mao
                    mp_desenho.draw_landmarks(
                        frame, mao_landmarks, mp_hands.HAND_CONNECTIONS,
                        mp_estilos.get_default_hand_landmarks_style(),
                        mp_estilos.get_default_hand_connections_style(),
                    )

                    # Identifica se e mao direita ou esquerda
                    handedness = "Right"
                    if resultado.multi_handedness:
                        handedness = resultado.multi_handedness[idx].classification[0].label

                    qtd, dedos = contar_dedos(mao_landmarks.landmark, handedness)
                    acao, cor = interpretar_gesto(qtd, dedos)

            frame = desenhar_painel(frame, acao, cor, qtd)
            cv2.imshow("AgroSpace - Controle por Gestos", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    executar()
