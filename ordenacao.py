"""
Merge Sort implementado manualmente (estável).
Não usa sorted(), list.sort() nem ORDER BY.

Complexidade de tempo: O(n log n) em todos os casos.
Complexidade de espaço: O(n) (listas auxiliares na intercalação).
Estável: itens com a mesma chave mantêm a ordem original (ordem de chegada).
"""


def merge_sort(itens, chave=lambda x: x):
    if len(itens) <= 1:
        return list(itens)
    meio = len(itens) // 2
    esquerda = merge_sort(itens[:meio], chave)
    direita = merge_sort(itens[meio:], chave)
    return _intercalar(esquerda, direita, chave)


def _intercalar(esquerda, direita, chave):
    resultado = []
    i = j = 0
    while i < len(esquerda) and j < len(direita):
        if chave(esquerda[i]) <= chave(direita[j]):
            resultado.append(esquerda[i])
            i += 1
        else:
            resultado.append(direita[j])
            j += 1
    resultado.extend(esquerda[i:])
    resultado.extend(direita[j:])
    return resultado
