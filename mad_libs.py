#!/usr/bin/env python3
# -*- coding: utf-8 -*-

# Coleta de palavras do usuário
#=============================
def pedir_palavras():
    subst = input("Digite um substantivo no singular: ").strip()
    adj = input("Digite um adjetivo: ").strip()
    verbo = input("Digite um verbo no infinitivo: ").strip()
    lugar = input("Digite um lugar: ").strip()
    numero = input("Digite um número: ").strip()

    return subst, adj, verbo, lugar, numero

# Montagem da história por concatenação
#======================================
def montar_historia(subst, adj, verbo, lugar, numero):
    historia = (
        "\nHoje em " + lugar + ", um(a) " + subst + " muito " + adj +
        " decidiu " + verbo + " exatamente " + numero + " vezes. " +
        "Ninguém acreditou quando o(a) " + subst + " saiu correndo " +
        "e deixou todo mundo de boca aberta!"
    )
    return historia

# Função principal do programa
#=============================
def main():
    print("=== Gerador de Mad Libs ===\n")
    subst, adj, verbo, lugar, numero = pedir_palavras()
    historia = montar_historia(subst, adj, verbo, lugar, numero)
    print(historia)

# Inicializando o programa
#=========================
if __name__ == "__main__":
    main()
