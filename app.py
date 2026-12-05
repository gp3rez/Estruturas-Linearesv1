"""
Projeto Integrador - Estruturas Lineares (UMC)
Sistema de cadastro e fila de atendimento por prioridade (consulta médica, odontologia e pets).

Estruturas lineares usadas (ver estruturas.py):
  * FilaDePrioridade (4 filas FIFO encadeadas) -> ordem de atendimento
  * Pilha (LIFO encadeada)                     -> histórico e "Desfazer última ação"
Ordenação (ver ordenacao.py): Merge Sort manual, sem sorted()/sort()/ORDER BY.

Executar:  python app.py   e abrir  http://127.0.0.1:5000
"""
from flask import Flask, abort, flash, redirect, render_template, request, url_for

import database as db
from estruturas import FilaDePrioridade, Pilha
from ordenacao import merge_sort
from servicos import PRIORIDADES, SERVICOS

app = Flask(__name__)
app.secret_key = "projeto-integrador-umc"
db.iniciar()


def obter_servico(chave):
    if chave not in SERVICOS:
        abort(404)
    return SERVICOS[chave]


# ------------------------------------------------------------------ estruturas
def atribuir_medicos(servico):
    """
    Rodízio sequencial 1 -> 2 -> 3 -> 1 ... na ordem de chegada.
    Roda ao abrir a fila: quem ainda não tem médico recebe o próximo da sequência.
    """
    medicos = SERVICOS[servico]["medicos"]
    todos = db.listar_pacientes(servico)
    ja_atribuidos = sum(1 for p in todos if p["medico"])
    pendentes = merge_sort([p for p in todos if not p["medico"]], lambda p: p["id"])
    for paciente in pendentes:
        medico = medicos[ja_atribuidos % len(medicos)]
        db.atualizar_medico(paciente["id"], medico)
        ja_atribuidos += 1


def montar_fila(servico):
    """Carrega do banco (sem ordem definida), ordena por chegada e enfileira por prioridade."""
    aguardando = merge_sort(db.listar_pacientes(servico, "aguardando"), lambda p: p["id"])
    fila = FilaDePrioridade()
    for paciente in aguardando:
        fila.enfileirar(paciente, paciente["prioridade"])
    return fila


def montar_pilha(servico):
    """Reconstrói a pilha de ações: a mais antiga entra primeiro, a mais recente fica no topo."""
    pilha = Pilha()
    for acao in merge_sort(db.listar_acoes(servico), lambda a: a["id"]):
        pilha.empilhar(acao)
    return pilha


# ---------------------------------------------------------------------- rotas
@app.route("/")
def home():
    return render_template("index.html", servicos=SERVICOS)


@app.route("/<servico>/cadastro", methods=["GET", "POST"])
def cadastro(servico):
    config = obter_servico(servico)
    valores = {}
    if request.method == "POST":
        valores = {k: v.strip() for k, v in request.form.items()}
        erros = [c["label"] for c in config["campos"]
                 if c.get("obrigatorio", True) and not valores.get(c["nome"])]
        if not valores.get("observacao"):
            erros.append(config["label_observacao"])
        if valores.get("prioridade") not in {"1", "2", "3", "4"}:
            erros.append("Nível de prioridade")
        if erros:
            flash("Preencha: " + ", ".join(erros) + ".", "erro")
        else:
            dados = {c["nome"]: valores.get(c["nome"], "") for c in config["campos"]
                     if c["nome"] != "nome"}
            novo_id = db.inserir_paciente(servico, valores["nome"], int(valores["prioridade"]),
                                          valores["observacao"], dados)
            db.registrar_acao(servico, "CADASTRO", novo_id, f"Cadastro de {valores['nome']}")
            flash(f"{valores['nome']} entrou na fila de atendimento.", "ok")
            return redirect(url_for("fila", servico=servico))
    return render_template("cadastro.html", chave=servico, s=config, prioridades=PRIORIDADES, v=valores)


@app.route("/<servico>/fila")
def fila(servico):
    config = obter_servico(servico)
    atribuir_medicos(servico)                      # médico preenchido automaticamente
    fila_atual = montar_fila(servico)
    pilha = montar_pilha(servico)
    espera = list(fila_atual)
    carga = {m: 0 for m in config["medicos"]}
    for p in espera:
        carga[p["medico"]] += 1
    return render_template("fila.html", chave=servico, s=config, espera=espera,
                           prioridades=PRIORIDADES, carga=carga, ultima_acao=pilha.espiar(),
                           historico=list(pilha)[:5])


@app.route("/<servico>/proximo", methods=["POST"])
def proximo(servico):
    obter_servico(servico)
    paciente = montar_fila(servico).desenfileirar()          # FIFO dentro da prioridade
    if paciente is None:
        flash("Não há ninguém aguardando na fila.", "erro")
    else:
        db.atualizar_status(paciente["id"], "atendido")
        db.registrar_acao(servico, "ATENDIMENTO", paciente["id"],
                          f"Chamou {paciente['nome']} para {paciente['medico']}")
        flash(f"Chamando {paciente['nome']} para {paciente['medico']}.", "ok")
    return redirect(url_for("fila", servico=servico))


@app.route("/<servico>/desfazer", methods=["POST"])
def desfazer(servico):
    obter_servico(servico)
    acao = montar_pilha(servico).desempilhar()                # LIFO
    if acao is None:
        flash("Não há ações para desfazer.", "erro")
    else:
        if acao["tipo"] == "CADASTRO":
            db.remover_paciente(acao["paciente_id"])
        else:
            db.atualizar_status(acao["paciente_id"], "aguardando")
        db.remover_acao(acao["id"])
        flash(f"Desfeito: {acao['descricao']}.", "ok")
    return redirect(url_for("fila", servico=servico))


ORDENACOES = {
    "prioridade": ("Prioridade", lambda p: (p["prioridade"], p["id"])),
    "chegada": ("Ordem de chegada", lambda p: p["id"]),
    "nome": ("Nome (A-Z)", lambda p: (p["nome"].lower(), p["id"])),
    "medico": ("Médico", lambda p: (p["medico"] or "", p["id"])),
}


@app.route("/<servico>/consulta")
def consulta(servico):
    config = obter_servico(servico)
    atribuir_medicos(servico)
    ordem = request.args.get("ordem", "prioridade")
    if ordem not in ORDENACOES:
        ordem = "prioridade"
    registros = merge_sort(db.listar_pacientes(servico), ORDENACOES[ordem][1])   # Merge Sort manual
    return render_template("consulta.html", chave=servico, s=config, registros=registros,
                           prioridades=PRIORIDADES, ordem=ordem, ordenacoes=ORDENACOES)


if __name__ == "__main__":
    app.run(debug=True)
