"""
AgroSpace - Sistema de Visao Computacional
============================================
Menu principal que integra dois modulos de visao computacional:

  1. Analise de Folhas (OpenCV)       - diagnostico de saude da lavoura por cor
  2. Controle por Gestos (MediaPipe)  - navegacao sem toque por gestos da mao

Global Solution FIAP 2026/1 - Industria Espacial
Aluno: Joao Boht - RM 558690

Como executar:
    python main.py
"""

import sys
import analise_folhas
# controle_gestos importado sob demanda (so quando escolhido),
# pois depende do MediaPipe que pode ter incompatibilidade de versao


MENU = """
============================================================
   AgroSpace - Sistema de Visao Computacional
   Global Solution FIAP 2026/1
============================================================

  Escolha um modulo:

    [1] Analise de Folhas (OpenCV)
        Aproxime uma folha da camera e receba um diagnostico
        de saude (saudavel / estresse / praga) por analise de cor.

    [2] Controle por Gestos (MediaPipe)
        Navegue um dashboard simulado do AgroSpace usando
        gestos da mao, sem tocar na tela.

    [0] Sair

------------------------------------------------------------
"""


def main():
    while True:
        print(MENU)
        opcao = input("  Digite a opcao e pressione ENTER: ").strip()

        if opcao == "1":
            print("\n>> Iniciando Analise de Folhas...\n")
            analise_folhas.executar()
        elif opcao == "2":
            print("\n>> Iniciando Controle por Gestos...\n")
            try:
                import controle_gestos
                controle_gestos.executar()
            except Exception as e:
                print("\n[!] Nao foi possivel iniciar o controle por gestos.")
                print(f"    Detalhe: {e}")
                print("    (Pode ser incompatibilidade da versao do MediaPipe.)")
                print("    O modulo de Analise de Folhas (opcao 1) funciona normalmente.\n")
        elif opcao == "0":
            print("\nEncerrando o AgroSpace Vision. Ate logo!\n")
            sys.exit(0)
        else:
            print("\n[!] Opcao invalida. Tente novamente.\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrompido pelo usuario. Encerrando.\n")
        sys.exit(0)
