"""Configuração dos três serviços: campos específicos, médicos e identidade visual."""

PRIORIDADES = {
    1: ("Emergência", "Risco imediato, atender agora"),
    2: ("Urgente", "Quadro agudo, atender em breve"),
    3: ("Pouco urgente", "Estável, pode aguardar"),
    4: ("Rotina", "Sem urgência, consulta de rotina"),
}

SEXO = ["Feminino", "Masculino", "Outro"]

SERVICOS = {
    "medico": {
        "titulo": "Consulta médica",
        "descricao": "Clínica geral e pronto atendimento",
        "label_observacao": "Queixa do paciente",
        "dica_observacao": "Descreva os sintomas, há quanto tempo começaram e o que o paciente relata.",
        "medicos": ["Dra. Helena Souza", "Dr. Rafael Mendes", "Dra. Camila Duarte"],
        "resumo": [("Convênio", "convenio")],
        "campos": [
            {"nome": "nome", "label": "Nome do paciente", "tipo": "text", "largo": True},
            {"nome": "idade", "label": "Idade", "tipo": "number", "min": 0, "max": 120},
            {"nome": "sexo", "label": "Sexo", "tipo": "select", "opcoes": SEXO},
            {"nome": "telefone", "label": "Telefone", "tipo": "tel", "placeholder": "(11) 90000-0000"},
            {"nome": "convenio", "label": "Convênio", "tipo": "select",
             "opcoes": ["Particular", "SUS", "Unimed", "Bradesco Saúde", "Outro"]},
            {"nome": "temperatura", "label": "Temperatura (°C)", "tipo": "number", "step": "0.1",
             "min": 30, "max": 45, "placeholder": "36.5"},
            {"nome": "pressao", "label": "Pressão arterial", "tipo": "text", "placeholder": "120/80"},
            {"nome": "alergias", "label": "Alergias conhecidas", "tipo": "text", "obrigatorio": False,
             "largo": True, "placeholder": "Deixe em branco se não houver"},
        ],
    },
    "odonto": {
        "titulo": "Odontologia",
        "descricao": "Avaliação, tratamentos e urgências dentárias",
        "label_observacao": "Queixa do paciente",
        "dica_observacao": "Descreva a dor, sensibilidade, inchaço ou o que o paciente relata sobre o dente.",
        "medicos": ["Dra. Beatriz Lima", "Dr. Gustavo Prado", "Dra. Larissa Campos"],
        "resumo": [("Procedimento", "procedimento")],
        "campos": [
            {"nome": "nome", "label": "Nome do paciente", "tipo": "text", "largo": True},
            {"nome": "idade", "label": "Idade", "tipo": "number", "min": 0, "max": 120},
            {"nome": "telefone", "label": "Telefone", "tipo": "tel", "placeholder": "(11) 90000-0000"},
            {"nome": "procedimento", "label": "Procedimento desejado", "tipo": "select",
             "opcoes": ["Avaliação", "Limpeza", "Restauração", "Tratamento de canal",
                        "Extração", "Ortodontia", "Dor ou urgência"]},
            {"nome": "dente", "label": "Dente ou região afetada", "tipo": "text",
             "placeholder": "Ex.: molar inferior direito"},
            {"nome": "dor", "label": "Nível de dor (0 a 10)", "tipo": "number", "min": 0, "max": 10},
            {"nome": "anestesia", "label": "Alergia a anestésico", "tipo": "select",
             "opcoes": ["Não", "Sim", "Não sabe"]},
            {"nome": "ultima_visita", "label": "Última ida ao dentista", "tipo": "select",
             "opcoes": ["Menos de 6 meses", "6 meses a 1 ano", "Mais de 1 ano", "Nunca foi"]},
        ],
    },
    "pets": {
        "titulo": "Pets",
        "descricao": "Veterinária para cães, gatos e outros bichinhos",
        "label_observacao": "Queixa sobre o animal",
        "dica_observacao": "Descreva o comportamento, sintomas e o que o tutor percebeu no animal.",
        "medicos": ["Dr. Thiago Ramos", "Dra. Marina Alves", "Dr. Felipe Nogueira"],
        "resumo": [("Tutor", "tutor"), ("Espécie", "especie")],
        "campos": [
            {"nome": "nome", "label": "Nome do pet", "tipo": "text", "largo": True},
            {"nome": "especie", "label": "Espécie", "tipo": "select",
             "opcoes": ["Cachorro", "Gato", "Ave", "Roedor", "Réptil", "Outro"]},
            {"nome": "raca", "label": "Raça", "tipo": "text", "placeholder": "Ex.: Labrador, SRD"},
            {"nome": "idade_pet", "label": "Idade do pet", "tipo": "text", "placeholder": "Ex.: 3 anos"},
            {"nome": "peso", "label": "Peso (kg)", "tipo": "number", "step": "0.1", "min": 0.1},
            {"nome": "tutor", "label": "Nome do tutor", "tipo": "text"},
            {"nome": "telefone", "label": "Telefone do tutor", "tipo": "tel", "placeholder": "(11) 90000-0000"},
            {"nome": "vacinas", "label": "Vacinas", "tipo": "select",
             "opcoes": ["Em dia", "Atrasadas", "Não sabe"]},
        ],
    },
}
