"""
Estruturas lineares implementadas "na mão" (listas encadeadas), sem usar
list/deque do Python como estrutura de controle.

- Fila (FIFO): regra de atendimento dentro de cada nível de prioridade.
- FilaDePrioridade: 4 filas FIFO, uma por nível de prioridade (1 a 4).
- Pilha (LIFO): histórico de ações para o recurso "Desfazer".
"""


class No:
    def __init__(self, dado):
        self.dado = dado
        self.prox = None


class Fila:
    """Fila FIFO com lista encadeada (ponteiros início e fim)."""

    def __init__(self):
        self.inicio = None
        self.fim = None
        self._tamanho = 0

    def enfileirar(self, dado):          # O(1)
        no = No(dado)
        if self.fim is None:
            self.inicio = self.fim = no
        else:
            self.fim.prox = no
            self.fim = no
        self._tamanho += 1

    def desenfileirar(self):             # O(1)
        if self.inicio is None:
            return None
        no = self.inicio
        self.inicio = no.prox
        if self.inicio is None:
            self.fim = None
        self._tamanho -= 1
        return no.dado

    def espiar(self):
        return None if self.inicio is None else self.inicio.dado

    def esta_vazia(self):
        return self.inicio is None

    def __len__(self):
        return self._tamanho

    def __iter__(self):
        atual = self.inicio
        while atual is not None:
            yield atual.dado
            atual = atual.prox


class FilaDePrioridade:
    """
    Uma fila FIFO por nível de prioridade. Sai primeiro quem tem prioridade
    mais alta (1 = mais urgente); dentro do mesmo nível vale a ordem de chegada.
    """

    NIVEIS = (1, 2, 3, 4)

    def __init__(self):
        self.filas = {nivel: Fila() for nivel in self.NIVEIS}

    def enfileirar(self, dado, prioridade):      # O(1)
        self.filas[prioridade].enfileirar(dado)

    def desenfileirar(self):                     # O(1): no máximo 4 verificações
        for nivel in self.NIVEIS:
            if not self.filas[nivel].esta_vazia():
                return self.filas[nivel].desenfileirar()
        return None

    def espiar(self):
        for nivel in self.NIVEIS:
            if not self.filas[nivel].esta_vazia():
                return self.filas[nivel].espiar()
        return None

    def __len__(self):
        return sum(len(f) for f in self.filas.values())

    def __iter__(self):
        for nivel in self.NIVEIS:
            yield from self.filas[nivel]


class Pilha:
    """Pilha LIFO com lista encadeada (ponteiro para o topo)."""

    def __init__(self):
        self.topo = None
        self._tamanho = 0

    def empilhar(self, dado):            # O(1)
        no = No(dado)
        no.prox = self.topo
        self.topo = no
        self._tamanho += 1

    def desempilhar(self):               # O(1)
        if self.topo is None:
            return None
        no = self.topo
        self.topo = no.prox
        self._tamanho -= 1
        return no.dado

    def espiar(self):
        return None if self.topo is None else self.topo.dado

    def __len__(self):
        return self._tamanho

    def __iter__(self):                  # do topo para a base
        atual = self.topo
        while atual is not None:
            yield atual.dado
            atual = atual.prox
