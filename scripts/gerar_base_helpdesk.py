import random
from datetime import datetime, timedelta
import pandas as pd
import zipfile

random.seed(42)

# 1. Tabela Dimensão: Técnicos
tecnicos = [
    {"id_tecnico": "TEC-01", "nome": "Lucas Almeida", "nivel": "N1", "turno": "Manhã"},
    {"id_tecnico": "TEC-02", "nome": "Mariana Souza", "nivel": "N1", "turno": "Tarde"},
    {"id_tecnico": "TEC-03", "nome": "Rafael Costa", "nivel": "N2", "turno": "Manhã"},
    {"id_tecnico": "TEC-04", "nome": "Camila Rocha", "nivel": "N2", "turno": "Tarde"},
]
df_tecnicos = pd.DataFrame(tecnicos)

# 2. Tabela Dimensão: Setores
setores = [
    {"cod_setor": "SET-01", "departamento": "RH", "unidade": "Várzea Grande"},
    {"cod_setor": "SET-02", "departamento": "Financeiro", "unidade": "Cuiabá"},
    {"cod_setor": "SET-03", "departamento": "Operações", "unidade": "Várzea Grande"},
    {"cod_setor": "SET-04", "departamento": "TI", "unidade": "Cuiabá"},
    {"cod_setor": "SET-05", "departamento": "Administrativo", "unidade": "Rondonópolis"},
]
df_setores = pd.DataFrame(setores)

# 3. Tabela Fato: Chamados (2.000 linhas)
categorias = ["Rede", "Hardware", "Software", "Active Directory"]
prioridades = ["Baixa", "Média", "Alta", "Crítica"]
data_inicio_base = datetime(2026, 1, 1, 8, 0)

chamados = []
for i in range(1, 2001):
    id_chamado = f"CH-{i:04d}"
    abertura = data_inicio_base + timedelta(
        days=random.randint(0, 300),
        hours=random.randint(0, 9),
        minutes=random.randint(0, 59),
    )
    categoria = random.choice(categorias)
    prioridade = random.choices(prioridades, weights=[35, 40, 18, 7])[0]
    id_tecnico = random.choice(df_tecnicos["id_tecnico"].tolist())
    cod_setor = random.choice(df_setores["cod_setor"].tolist())

    sla_alvo_horas = {
        "Baixa": 48,
        "Média": 24,
        "Alta": 8,
        "Crítica": 4,
    }[prioridade]

    if random.random() < 0.12:
        status = "Aberto"
        fechamento = None
        horas_resolucao = None
    else:
        status = "Fechado"
        horas_resolucao = round(random.uniform(0.5, sla_alvo_horas * 1.4), 1)
        fechamento = abertura + timedelta(hours=horas_resolucao)

    cat_exibicao = f" {categoria} " if random.random() < 0.03 else categoria

    chamados.append({
        "id_chamado": id_chamado,
        "data_abertura": abertura.strftime("%Y-%m-%d %H:%M"),
        "data_fechamento": fechamento.strftime("%Y-%m-%d %H:%M") if fechamento else "",
        "id_tecnico": id_tecnico,
        "cod_setor": cod_setor,
        "categoria": cat_exibicao,
        "prioridade": prioridade,
        "status": status,
        "sla_meta_horas": sla_alvo_horas,
        "horas_resolucao": horas_resolucao if horas_resolucao is not None else "",
    })

df_chamados = pd.DataFrame(chamados)

# Salva os arquivos CSV
df_chamados.to_csv("fChamados.csv", index=False, encoding="utf-8-sig")
df_tecnicos.to_csv("dTecnicos.csv", index=False, encoding="utf-8-sig")
df_setores.to_csv("dSetores.csv", index=False, encoding="utf-8-sig")

# Salva o arquivo Excel com as 3 abas
with pd.ExcelWriter("base_helpdesk_powerbi.xlsx", engine="openpyxl") as writer:
    df_chamados.to_excel(writer, sheet_name="fChamados", index=False)
    df_tecnicos.to_excel(writer, sheet_name="dTecnicos", index=False)
    df_setores.to_excel(writer, sheet_name="dSetores", index=False)

print("Arquivos gerados com sucesso!")
