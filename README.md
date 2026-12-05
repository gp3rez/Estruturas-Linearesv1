# Integrantes: Gabriel Celestino Perez, Rian Gomes, Stephany Canuto

# Central de Atendimento: Projeto Integrador (Estruturas Lineares, UMC)

Sistema de cadastro com fila de atendimento por prioridade para três serviços: **consulta médica**, **odontologia** e **pets**.

> Integrantes: _(preencher)_ · Docente: Prof. Leonardo Torres
> Adapte este README ao template padronizado fornecido pelo professor.

## Como executar (VS Code)

```bash
python -m venv .venv
.venv\Scripts\activate          
# Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
python app.py
```
Abra http://127.0.0.1:5000. O banco SQLite (`clinica.db`) é criado automaticamente.

## Banco de dados
SQLite, com as tabelas `pacientes` e `acoes` (criadas em `database.py`). Nenhuma consulta usa `ORDER BY`.

## Estruturas lineares (requisito A)

| Estrutura | Onde | Por que é necessária |
|---|---|---|
| **Fila (FIFO)**, lista encadeada | `estruturas.py` → `Fila` | Dentro de cada nível de prioridade, quem chegou primeiro é atendido primeiro. |
| **Fila de prioridade** (4 filas FIFO) | `FilaDePrioridade` | Níveis 1 a 4: sempre sai o primeiro da fila mais urgente não vazia. |
| **Pilha (LIFO)**, lista encadeada | `Pilha` | "Desfazer última ação": a ação mais recente (cadastro ou chamada) é a primeira a ser revertida. |

## Ordenação (requisito B)
`ordenacao.py` → **Merge Sort** escrito à mão (estável). Usado na tela *Consulta ordenada* (por prioridade, chegada, nome ou médico) e para reconstruir fila e pilha a partir do banco. Não há `sorted()`, `.sort()` nem `ORDER BY`.

## Complexidade
| Operação | Tempo | Espaço |
|---|---|---|
| enfileirar / desenfileirar / empilhar / desempilhar | O(1) | O(1) |
| Merge Sort | O(n log n) (melhor, médio e pior caso) | O(n) |
| Montar fila ou pilha a partir do banco | O(n log n) (Merge Sort) + O(n) | O(n) |
| Rodízio de médicos | O(n log n) | O(n) |

Por que Merge Sort: é estável (preserva a ordem de chegada em empates) e tem pior caso O(n log n), ao contrário do Quick Sort (O(n²)) e dos métodos simples (Bubble, Selection, Insertion: O(n²)).

## Regra dos médicos
Cada serviço tem 3 profissionais. Ao abrir a fila, quem ainda não tem médico recebe o próximo do rodízio 1 → 2 → 3 → 1, na ordem de chegada. O recepcionista não preenche esse campo.

## Estrutura de arquivos
```
app.py          rotas Flask e regras de negócio
estruturas.py   Fila, FilaDePrioridade, Pilha
ordenacao.py    Merge Sort manual
database.py     SQLite
servicos.py     campos, médicos e prioridades de cada serviço
templates/      páginas HTML      static/  CSS e desenhos de fundo
```
