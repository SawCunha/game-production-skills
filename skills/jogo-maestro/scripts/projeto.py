#!/usr/bin/env python3
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Cria e lê os documentos de um projeto de jogo.

  uv run projeto.py iniciar  --raiz . --trilha rapida|completa --engine "Unity 6000.7"
  uv run projeto.py situacao --raiz .
  uv run projeto.py nova tarefa|correcao|mudanca|entrega "Nome" --raiz . [--entrega E01] [--gravidade alta]

Nunca sobrescreve um arquivo que já existe. Só usa a biblioteca padrão.
"""
import argparse
import datetime
import pathlib
import re
import sys
import unicodedata

FASES = ["ideia", "plano", "construcao", "lancamento", "evolucao", "encerrado"]
EST_TRABALHO = ["fila", "pronta", "fazendo", "revisar", "feita", "cancelada"]
TIPOS = {
    "entrega": ("entregas", "E", 2, ["fila", "fazendo", "feita", "cancelada"]),
    "tarefa": ("tarefas", "T", 3, EST_TRABALHO),
    "correcao": ("correcoes", "C", 3, EST_TRABALHO),
    "mudanca": ("mudancas", "M", 3, ["proposta", "aceita", "recusada"]),
}
GRAVIDADES = ["bloqueia", "alta", "media", "baixa"]
FIM = {"feita", "cancelada"}

MODELOS = {
    "tarefa": """## Resultado
Quem joga passa a poder:

## Pronto quando
- [ ] Dado ___, quando ___, então ___

## Contexto
Documentos e decisões que valem aqui:

## Passos
1.

## Fora desta tarefa

## Evidência
""",
    "correcao": """## O que acontece
Versão, plataforma e onde:

## O que deveria acontecer

## Como repetir
1.

## Causa

## Conserto

## Evidência
""",
    "mudanca": """## O que motivou
Evidência:

## O que muda
| Documento ou tarefa | De | Para |
|---|---|---|

## Opções
| Opção | Ganha | Perde |
|---|---|---|

## Decisão e motivo
""",
    "entrega": """## O que dá para jogar no fim

## Pronto quando
- [ ]

## Tarefas
Ver docs/producao/tarefas com este id de entrega.

## Fechamento
Funcionou:
Atrapalhou:
Próxima entrega muda:
""",
}


def cabecalho(caminho):
    linhas = caminho.read_text(encoding="utf-8-sig").splitlines()
    dados = {}
    if linhas and linhas[0].strip() == "---":
        for linha in linhas[1:]:
            if linha.strip() == "---":
                break
            chave, sep, valor = linha.partition(":")
            if sep:
                dados[chave.strip()] = valor.split(" #")[0].strip().strip("\"'")
    return dados


def secao(texto, titulo):
    m = re.search(rf"^## {titulo}\s*\n(.*?)(?=^## |\Z)", texto, re.M | re.S)
    return m.group(1).strip() if m else ""


def pasta(raiz, tipo):
    return raiz / "docs" / "producao" / TIPOS[tipo][0]


def arquivos(raiz, tipo):
    return sorted(pasta(raiz, tipo).glob("*.md"))


def escrever(caminho, texto):
    if caminho.exists():
        print(f"mantido  {caminho}")
        return
    caminho.parent.mkdir(parents=True, exist_ok=True)
    caminho.write_text(texto, encoding="utf-8")
    print(f"criado   {caminho}")


def iniciar(a, raiz):
    if not raiz.is_dir():
        sys.exit(f"Erro: a pasta {raiz} não existe.")
    d = raiz / "docs"
    hoje = datetime.date.today().isoformat()
    escrever(d / "ESTADO.md", f"""---
trilha: {a.trilha}
fase: ideia
engine: {a.engine}
versao_publicada: nenhuma
---
# Estado do jogo

## Decisões travadas
| Data | Decisão | Motivo |
|---|---|---|

## Dúvidas abertas

## Histórico
| Data | O que mudou | Evidência |
|---|---|---|
| {hoje} | Projeto iniciado, trilha {a.trilha} | |
""")
    escrever(d / "melhorias.md", "# Melhorias\n\nIdeias e pedidos ainda não escolhidos. Escolha com a skill jogo-melhoria.\n\n"
             "| Data | De onde veio | O quê | Por quê | Quantos pediram |\n|---|---|---|---|---|\n")
    escrever(raiz / "CHANGELOG.md", "# Novidades\n\n## Próxima versão\n")
    for t in TIPOS:
        if t != "entrega" or a.trilha == "completa":
            pasta(raiz, t).mkdir(parents=True, exist_ok=True)


def nova(a, raiz):
    if not (raiz / "docs" / "ESTADO.md").exists():
        sys.exit("Erro: não achei docs/ESTADO.md. Rode 'iniciar' primeiro ou confira --raiz.")
    _, letra, casas, _ = TIPOS[a.tipo]
    nome = a.nome.strip()
    if not nome:
        sys.exit("Erro: dê um nome.")
    if a.entrega and not any(cabecalho(f).get("id") == a.entrega for f in arquivos(raiz, "entrega")):
        sys.exit(f"Erro: a entrega {a.entrega} não existe.")
    usados = [int(m.group(1)) for f in arquivos(raiz, a.tipo) if (m := re.match(rf"{letra}(\d+)", f.name))]
    ident = f"{letra}{max(usados, default=0) + 1:0{casas}d}"
    limpo = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    limpo = re.sub(r"[^a-z0-9]+", "-", limpo).strip("-")[:50].strip("-") or "sem-nome"
    campos = [f"id: {ident}", f"estado: {'proposta' if a.tipo == 'mudanca' else 'fila'}"]
    if a.tipo == "tarefa":
        campos.append(f"entrega: {a.entrega or 'nenhuma'}")
        campos.append("skills: a escolher")
    if a.tipo == "correcao":
        campos.append(f"gravidade: {a.gravidade}")
    campos.append(f"criada: {datetime.date.today().isoformat()}")
    escrever(pasta(raiz, a.tipo) / f"{ident}-{limpo}.md",
             "---\n" + "\n".join(campos) + f"\n---\n# {ident} {nome}\n\n" + MODELOS[a.tipo])


def carregar(raiz, avisos):
    itens = {}
    for tipo, (_, _, _, validos) in TIPOS.items():
        itens[tipo] = []
        vistos = set()
        for f in arquivos(raiz, tipo):
            c = cabecalho(f)
            texto = f.read_text(encoding="utf-8-sig")
            m = re.search(r"^# (.+)$", texto, re.M)
            c.update(arquivo=f.name, titulo=m.group(1) if m else f.stem, texto=texto)
            c.setdefault("id", f.stem)
            if c.get("estado") not in validos:
                avisos.append(f"{f.name}: estado '{c.get('estado', 'vazio')}' não existe. Use: {', '.join(validos)}")
                c["estado"] = validos[0]
            if tipo == "correcao" and c.get("gravidade") not in GRAVIDADES:
                avisos.append(f"{f.name}: gravidade precisa ser {', '.join(GRAVIDADES)}")
            if c["id"] in vistos:
                avisos.append(f"{f.name}: o id {c['id']} está repetido")
            vistos.add(c["id"])
            itens[tipo].append(c)
    return itens


def situacao(a, raiz):
    d = raiz / "docs"
    if not (d / "ESTADO.md").exists():
        existe = (raiz / "ProjectSettings" / "ProjectVersion.txt").exists() or any(raiz.glob("*.uproject"))
        print("Não há docs/ESTADO.md.\nPróximo passo: " + ("este projeto já existe e ainda não usa as skills. Use jogo-adotar para converter."
              if existe else "jogo novo, rode 'iniciar'. Jogo que já existe, use jogo-adotar."))
        return
    avisos = []
    est = cabecalho(d / "ESTADO.md")
    trilha, fase = est.get("trilha"), est.get("fase")
    if trilha not in ("rapida", "completa"):
        sys.exit("Erro: em ESTADO.md, trilha precisa ser rapida ou completa.")
    if fase not in FASES:
        sys.exit(f"Erro: em ESTADO.md, fase precisa ser uma de: {', '.join(FASES)}.")
    it = carregar(raiz, avisos)
    tarefas, corr, entregas = it["tarefa"], it["correcao"], it["entrega"]
    trab = corr + tarefas
    abertas = [i for i in trab if i["estado"] not in FIM]
    propostas = [m for m in it["mudanca"] if m["estado"] == "proposta"]

    fazendo = [i for i in trab if i["estado"] == "fazendo"]
    if len(fazendo) > 1:
        avisos.append(f"{len(fazendo)} itens em 'fazendo' ({', '.join(i['id'] for i in fazendo)}). Termine um antes, ou confirme que são pessoas diferentes")
    for i in trab:
        if i["estado"] == "feita" and not secao(i["texto"], "Evidência"):
            avisos.append(f"{i['id']} está feita sem evidência")
        if i["estado"] in ("pronta", "fazendo", "revisar") and "___" in i["texto"]:
            avisos.append(f"{i['id']} está em '{i['estado']}' com a ficha incompleta")
    ids = {e["id"]: e for e in entregas}
    for t in tarefas:
        e = t.get("entrega", "nenhuma")
        if e not in ("nenhuma", "") and e not in ids:
            avisos.append(f"{t['id']} aponta para a entrega {e}, que não existe")
        elif e in ids and ids[e]["estado"] in FIM and t["estado"] not in FIM:
            avisos.append(f"{t['id']} está aberta em uma entrega já encerrada ({e})")
    if trilha == "rapida" and len(abertas) > 10:
        avisos.append(f"{len(abertas)} itens abertos na trilha rápida. Considere cortar ou passar para a completa")

    docs = {
        ("ideia", "rapida"): [("design/jogo.md", "gd-ideia se ainda não pesquisou parecidos, depois gd-conceito e gd-loop-mecanicas")],
        ("ideia", "completa"): [("design/ideia.md", "gd-ideia"), ("design/conceito.md", "gd-conceito"), ("design/loop.md", "gd-loop-mecanicas")],
        ("plano", "completa"): [("design/escopo.md", "gd-escopo-producao"), ("tecnico/arquitetura.md", "jogo-arquitetura")],
    }
    faltam = []
    for f in FASES[:FASES.index(fase) + 1]:
        faltam += [(c, s) for c, s in docs.get((f, trilha), []) if not (d / c).exists()]
    adotado = (d / "tecnico" / "raio-x.md").exists()
    if adotado:
        tem = any((d / "design" / n).exists() for n in ("jogo.md", "conceito.md"))
        faltam = [] if tem else [("design/jogo.md", "jogo-adotar")]
        if "A completar" in (d / "tecnico" / "raio-x.md").read_text(encoding="utf-8"):
            avisos.append("docs/tecnico/raio-x.md ainda tem partes 'A completar' (jogo-adotar)")
    elif fase in ("evolucao", "encerrado"):
        faltam = []

    ordem = {g: n for n, g in enumerate(GRAVIDADES)}
    corr_ab = sorted((c for c in corr if c["estado"] not in FIM), key=lambda c: ordem.get(c.get("gravidade"), 9))
    por = lambda e: [i for i in trab if i["estado"] == e]
    fechar = [e for e in entregas if e["estado"] not in FIM and (ts := [t for t in tarefas if t.get("entrega") == e["id"]])
              and all(t["estado"] in FIM for t in ts)]
    vazias = [e for e in entregas if e["estado"] not in FIM and not any(t.get("entrega") == e["id"] for t in tarefas)]
    lanc = sorted((d / "lancamentos").glob("v*.md"))
    testou = any((d / "design" / "playtests").glob("*.md"))
    skill = lambda i: "jogo-correcao" if i["id"].startswith("C") else "jogo-tarefa"

    if fase == "encerrado":
        passo = "Projeto encerrado." if (d / "encerramento.md").exists() else "Escrever docs/encerramento.md (jogo-maestro)"
    elif corr_ab and corr_ab[0].get("gravidade") == "bloqueia":
        passo = f"Consertar {corr_ab[0]['titulo']}, que bloqueia o jogo (jogo-correcao)"
    elif propostas:
        passo = f"Decidir a mudança {propostas[0]['titulo']} (jogo-mudanca)"
    elif por("revisar"):
        i = por("revisar")[0]
        passo = f"Conferir no jogo {i['titulo']} ({skill(i)})"
    elif fazendo:
        passo = f"Terminar {fazendo[0]['titulo']} ({skill(fazendo[0])})"
    elif faltam:
        passo = f"Escrever docs/{faltam[0][0]} ({faltam[0][1]})"
    elif fechar:
        passo = f"Fechar a entrega {fechar[0]['titulo']} (jogo-entregas)"
    elif corr_ab and corr_ab[0].get("gravidade") == "alta":
        passo = f"Consertar {corr_ab[0]['titulo']} (jogo-correcao)"
    elif por("pronta"):
        i = por("pronta")[0]
        passo = f"Fazer {i['titulo']} ({skill(i)})"
    elif [t for t in tarefas if t["estado"] == "fila"]:
        passo = f"Preparar {[t for t in tarefas if t['estado'] == 'fila'][0]['titulo']} (jogo-tarefa)"
    elif vazias and fase in ("plano", "construcao"):
        passo = f"Quebrar em tarefas a entrega {vazias[0]['titulo']} (jogo-entregas)"
    elif fase == "ideia":
        passo = ("Se a dúvida mortal foi respondida, mudar a fase para plano (jogo-maestro)" if testou
                 else "Testar o protótipo com pessoas (gd-playtest). Se ainda não há protótipo, crie uma tarefa para ele")
    elif fase == "plano":
        feito = any(t["estado"] == "feita" for t in tarefas)
        passo = "Escolher as próximas tarefas e passar para construcao (jogo-entregas)" if feito or not tarefas else "Passar para construcao (jogo-maestro)"
    elif fase == "construcao":
        passo = "Dá para jogar do início ao fim? Se sim, playtest completo e fase lancamento. Se não, novas tarefas (jogo-entregas)"
    elif fase == "lancamento":
        publicada = any(cabecalho(x).get("estado") == "publicada" for x in lanc)
        passo = "Mudar a fase para evolucao (jogo-maestro)" if publicada else "Preparar e publicar a versão (jogo-lancamento)"
    else:
        passo = "Escolher o que entra na próxima versão (jogo-melhoria)"
    if fase == "plano" and passo.startswith(("Fazer", "Preparar")):
        passo += ". O plano já tem trabalho pronto: passe a fase para construcao"

    parte = {"ideia": "INÍCIO", "plano": "INÍCIO", "construcao": "MEIO", "lancamento": "FIM"}.get(fase, "DEPOIS")
    print(f"{parte} | fase: {fase} | trilha: {trilha} | {est.get('engine', '')} | publicada: {est.get('versao_publicada', 'nenhuma')}\n")
    for nome, lista in (("Tarefas", tarefas), ("Correções", corr)):
        cont = [f"{e} {n}" for e in EST_TRABALHO if (n := sum(i["estado"] == e for i in lista))]
        print(f"{nome}: {', '.join(cont) or 'nenhuma'}")
    for e in entregas:
        ts = [t for t in tarefas if t.get("entrega") == e["id"] and t["estado"] != "cancelada"]
        print(f"  {e['titulo']} [{e['estado']}] {sum(t['estado'] == 'feita' for t in ts)}/{len(ts)} tarefas")
    print("\nEm andamento:")
    vivos = [i for i in trab if i["estado"] in ("fazendo", "revisar", "pronta")]
    print("\n".join(f"  {i['estado']:<8} {i['titulo']}" for i in vivos) or "  nada")
    if faltam:
        print("\nDocumentos que faltam nesta fase: " + ", ".join(c for c, _ in faltam))
    if avisos:
        print("\nAvisos:")
        print("\n".join(f"  - {x}" for x in avisos))
    alvo = next((i for i in fazendo + por("revisar") + por("pronta") if i["id"] in passo), None)
    print(f"\nPróximo passo: {passo}")
    if alvo and alvo.get("skills", "a escolher") not in ("a escolher", ""):
        print(f"Skills já escolhidas na ficha: {alvo['skills']}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    s = p.add_subparsers(dest="acao", required=True)
    i = s.add_parser("iniciar")
    i.add_argument("--trilha", choices=["rapida", "completa"], default="rapida")
    i.add_argument("--engine", default="a definir")
    n = s.add_parser("nova")
    n.add_argument("tipo", choices=list(TIPOS))
    n.add_argument("nome")
    n.add_argument("--entrega")
    n.add_argument("--gravidade", choices=GRAVIDADES, default="media")
    sit = s.add_parser("situacao")
    for x in (i, n, sit):
        x.add_argument("--raiz", default=".")
    a = p.parse_args()
    {"iniciar": iniciar, "nova": nova, "situacao": situacao}[a.acao](a, pathlib.Path(a.raiz))


if __name__ == "__main__":
    main()
