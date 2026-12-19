# -*- coding: utf-8 -*-
"""
Teste do AOEN em um novo cenário: 30 ideias fora de SaaS x 4 abordagens.
Segue o PROTOCOLO.md. Retomável: só conta o que foi gravado e validado.

Uso (no WSL):
  python3 rodar_teste.py --conferir        # mostra os prompts e sai
  python3 rodar_teste.py --ideias 0,20     # ensaio
  python3 rodar_teste.py                   # tudo
  python3 rodar_teste.py --analisar        # tabelas e intervalos
"""
import argparse
import json
import math
import random
import re
import statistics as st
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from comum import (AQUI, AVALIADOR, GERADOR, IDEIAS, OPCOES, REPO, agora, chamar,
                   extrair, sha, versao_cli)

sys.path.insert(0, str(REPO))
import experimento_aoen as tcc   # noqa: E402  prompts originais, só leitura
import simetria                  # noqa: E402

SAIDA = AQUI / "resultados"
trava, parar = threading.Lock(), threading.Event()


def adaptar(p):
    """Única mudança nos prompts do TCC: 'produto SaaS' -> 'produto de software'."""
    novo = p.replace("produto SaaS", "produto de software")
    assert novo != p and "SaaS" not in novo
    return novo


ABORDAGENS = {
    "aoen": adaptar(tcc.ABORDAGENS["aoen"]),
    "arch_flow_rico": adaptar(simetria.ABORDAGENS["arch_flow_rico"]),
    "linha_base_rica": adaptar(simetria.ABORDAGENS["linha_base_rica"]),
    "linha_base_simples": adaptar(simetria.ABORDAGENS["linha_base_simples"]),
}
# avaliação cega: sai o nome da abordagem
AVALIACAO = tcc.PROMPT_AVALIADOR.replace("Proposta (abordagem: {abordagem}):", "Proposta:")
assert "{abordagem}" not in AVALIACAO
CRITERIOS = re.findall(r'"([a-z_]+)": <0-10', AVALIACAO)
assert len(CRITERIOS) == 9

# Segunda avaliação (adendo do PROTOCOLO.md): mesmos critérios, com uma frase de
# justificativa antes de cada nota. Fica em outra pasta; a primeira não é apagada.
JUSTIFICAR = "--justificar" in sys.argv
if JUSTIFICAR:
    AVALIACAO = re.sub(r'("[a-z_]+"): <0-10: ([^>]+)>',
                       r'\1: {{"justificativa": "<uma frase: \2>", "nota": <0-10>}}', AVALIACAO)
    FIM = "Responda APENAS o JSON com as notas numéricas, sem texto adicional."
    assert FIM in AVALIACAO and AVALIACAO.count('"nota": <0-10>') == 9
    AVALIACAO = AVALIACAO.replace(FIM, "Para cada critério, escreva primeiro a justificativa, em "
                                  "uma frase que cite o que a proposta diz, e depois a nota. "
                                  "Responda APENAS o JSON, sem texto adicional.")
SAIDA_EVAL = AQUI / ("resultados_justificado" if JUSTIFICAR else "resultados")


def notas_de(o):
    """Só as notas, nos dois formatos de avaliação."""
    return {c: o[c]["nota"] for c in CRITERIOS} if JUSTIFICAR else {c: o[c] for c in CRITERIOS}

NOMES = re.compile(
    r"Arquitetura Orgânica(?: Orientada a Estratégia de Negócios?)?|\bAOEN\b|"
    r"Architecture for Flow|Arquitetura para (?:o )?Fluxo|Susanne Kaiser|\bKaiser\b|"
    r"\bFase\s*[1-4]\b", re.I)


def cegar(resposta):
    def limpa(v):
        if isinstance(v, str):
            return NOMES.sub("[omitido]", v)
        if isinstance(v, list):
            return [limpa(x) for x in v]
        if isinstance(v, dict):
            return {k: limpa(x) for k, x in v.items()}
        return v
    return {f"item_{n:02d}": limpa(v) for n, v in enumerate(resposta.values(), 1)}


def campos(prompt):
    return len(re.findall(r'^  "([a-z0-9_]+)":', prompt, re.M))


def ok_geracao(o, ab):
    return isinstance(o, dict) and len(o) >= campos(ABORDAGENS[ab]) and all(
        v not in (None, "", [], {}) for v in o.values())


def ok_notas(o):
    if JUSTIFICAR:
        if not (isinstance(o, dict) and all(
                isinstance(o.get(c), dict) and isinstance(o[c].get("justificativa"), str)
                and len(o[c]["justificativa"].strip()) >= 15 for c in CRITERIOS)):
            return False
        o = {c: o[c].get("nota") for c in CRITERIOS}
    return isinstance(o, dict) and all(
        isinstance(o.get(c), (int, float)) and not isinstance(o.get(c), bool)
        and 0 <= o[c] <= 10 for c in CRITERIOS)


def caminho(fase, i, ab):
    return (SAIDA_EVAL if fase == "eval" else SAIDA) / f"{fase}_{i:02d}_{ab}.json"


def executar(fase, item, ab):
    i, arq = item["id"], caminho(fase, item["id"], ab)
    if arq.exists():
        return "já feito"
    if fase == "gen":
        prompt, modelo = ABORDAGENS[ab].format(ideia=item["ideia"]), GERADOR
    else:
        fonte = caminho("gen", i, ab)
        if not fonte.exists():
            return "sem geração"
        visto = cegar(json.loads(fonte.read_text(encoding="utf-8"))["resposta"])
        prompt = AVALIACAO.format(ideia=item["ideia"],
                                  resposta=json.dumps(visto, ensure_ascii=False, indent=2))
        modelo = AVALIADOR
    motivo = ""
    for n in range(1, 4):
        if parar.is_set():
            return "interrompido"
        texto, erro, dur = chamar(prompt, modelo)
        o = extrair(texto) if texto else None
        bom = ok_geracao(o, ab) if fase == "gen" else ok_notas(o)
        motivo = "" if bom else (erro or "resposta inválida")
        with trava, open(arq.parent / "tentativas.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps({"fase": fase, "ideia": i, "abordagem": ab, "tentativa": n,
                                "modelo": modelo, "segundos": round(dur, 1), "erro": motivo,
                                "resposta": "" if bom else texto, "data": agora()},
                               ensure_ascii=False) + "\n")
        if bom:
            arq.write_text(json.dumps({
                "id": i, "tipo": item["tipo"], "ideia": item["ideia"], "abordagem": ab,
                "modelo": modelo, "prompt_sha": sha(ABORDAGENS[ab] if fase == "gen" else AVALIACAO),
                "data": agora(), "resposta": o}, ensure_ascii=False, indent=2), encoding="utf-8")
            return "ok"
        if re.search(r"limit|quota|credit|429|overloaded", motivo, re.I):
            if n == 3:
                parar.set()
            parar.wait(60 * n)
        else:
            time.sleep(5 * n)
    return f"FALHA: {motivo}"


def rodar(ideias, paralelas):
    SAIDA.mkdir(exist_ok=True)
    SAIDA_EVAL.mkdir(exist_ok=True)
    (SAIDA_EVAL / "config.json").write_text(json.dumps({
        "gerador": GERADOR, "avaliador": AVALIADOR, "cli": versao_cli(), "opcoes": OPCOES,
        "prompts_sha": {k: sha(v) for k, v in ABORDAGENS.items()},
        "avaliador_sha": sha(AVALIACAO), "com_justificativa": JUSTIFICAR, "data": agora()}, ensure_ascii=False, indent=2),
        encoding="utf-8")
    t0 = time.time()
    for fase in ("gen", "eval"):
        tarefas = [(x, ab) for x in ideias for ab in ABORDAGENS
                   if not caminho(fase, x["id"], ab).exists()]
        random.Random(42).shuffle(tarefas)  # ordem misturada entre abordagens
        print(f"== {fase}: {len(tarefas)} chamadas", flush=True)
        with ThreadPoolExecutor(paralelas) as pool:
            fs = {pool.submit(executar, fase, x, ab): (x["id"], ab) for x, ab in tarefas}
            for n, f in enumerate(as_completed(fs), 1):
                r = f.result()
                if r != "ok" or n % 20 == 0 or n == len(fs):
                    print(f"  [{n}/{len(fs)}] {fs[f]} {r}", flush=True)
    print(f"tempo: {(time.time() - t0) / 60:.1f} min")


def ic95(d):
    """Média e meia largura do IC95 pareado. t só tabelado para n=30."""
    t = {30: 2.0452}.get(len(d))
    return st.mean(d), (t * st.stdev(d) / math.sqrt(len(d)) if t else float("nan"))


def analisar(ideias):
    notas = {}
    for x in ideias:
        for ab in ABORDAGENS:
            arq = caminho("eval", x["id"], ab)
            if not arq.exists():
                sys.exit(f"falta {arq.name}; não analiso resultado incompleto")
            notas[x["id"], ab] = notas_de(json.loads(arq.read_text(encoding="utf-8"))["resposta"])
    media = {k: st.mean(v[c] for c in CRITERIOS) for k, v in notas.items()}
    ids = [x["id"] for x in ideias]
    res = {"n": len(ids), "medias": {}, "comparacoes": {}, "criterios": {}, "tipos": {}}
    print(f"\n{'abordagem':20s} média  dp")
    for ab in ABORDAGENS:
        v = [media[i, ab] for i in ids]
        res["medias"][ab] = [st.mean(v), st.stdev(v)]
        print(f"{ab:20s} {st.mean(v):5.2f} {st.stdev(v):5.2f}")
    print("\nAOEN menos...")
    for ab in list(ABORDAGENS)[1:]:
        d = [media[i, "aoen"] - media[i, ab] for i in ids]
        m, h = ic95(d)
        v, e, p = sum(x > 1e-9 for x in d), sum(abs(x) <= 1e-9 for x in d), sum(x < -1e-9 for x in d)
        res["comparacoes"][ab] = {"dif": m, "ic": [m - h, m + h], "vit_emp_der": [v, e, p]}
        print(f"{ab:20s} {m:+.3f}  IC95 [{m-h:+.3f}; {m+h:+.3f}]  {v} vitórias, {e} empates, {p} derrotas")
    print("\n" + " " * 26 + " ".join(f"{a[:17]:>18s}" for a in ABORDAGENS))
    for c in CRITERIOS:
        l = [st.mean(notas[i, ab][c] for i in ids) for ab in ABORDAGENS]
        res["criterios"][c] = dict(zip(ABORDAGENS, l))
        print(f"{c:26s}" + " ".join(f"{x:18.2f}" for x in l))
    print()
    for t in dict.fromkeys(x["tipo"] for x in ideias):
        l = [st.mean(media[x["id"], ab] for x in ideias if x["tipo"] == t) for ab in ABORDAGENS]
        res["tipos"][t] = dict(zip(ABORDAGENS, l))
        print(f"{t[:25]:26s}" + " ".join(f"{x:18.2f}" for x in l))
    if len(ids) == 30:
        (AQUI / ("resultado_justificado.json" if JUSTIFICAR else "resultado.json")).write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--ideias"); a.add_argument("--paralelas", type=int, default=6)
    a.add_argument("--justificar", action="store_true")
    a.add_argument("--conferir", action="store_true"); a.add_argument("--analisar", action="store_true")
    a = a.parse_args()
    ideias = json.loads(IDEIAS.read_text(encoding="utf-8"))
    if a.ideias:
        quais = {int(x) for x in a.ideias.split(",")}
        ideias = [x for x in ideias if x["id"] in quais]
    if a.conferir:
        for k, v in ABORDAGENS.items():
            print(f"{k:20s} {campos(v)} campos, {len(v)} caracteres")
        print(AVALIACAO)
    elif a.analisar:
        analisar(ideias)
    else:
        rodar(ideias, a.paralelas)
