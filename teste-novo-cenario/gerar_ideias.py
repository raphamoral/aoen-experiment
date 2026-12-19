# -*- coding: utf-8 -*-
"""
Gera as 30 ideias do teste em novo cenário, com uma chamada ao claude no WSL.

Guarda o pedido, o modelo, a data e a resposta original, para que a origem das
ideias possa ser conferida. Não é o script das 100 ideias do TCC.

Uso (no WSL):  python3 gerar_ideias.py
"""
import json
import re
import sys
import unicodedata
from comum import AQUI, GERADOR, IDEIAS, OPCOES, REPO, agora, chamar, extrair, versao_cli

TIPOS = [
    "jogo digital",
    "programa de computador instalado, vendido por licença única",
    "aplicativo de celular que funciona sem internet",
    "ferramenta ou biblioteca para desenvolvedores",
    "software embarcado em equipamento físico",
    "sistema interno de uso exclusivo de uma organização",
]
POR_TIPO = 5

PEDIDO = f"""Gere {len(TIPOS) * POR_TIPO} ideias de produtos de software que NÃO sejam SaaS, ou seja, que não sejam serviços on-line vendidos por assinatura.

Gere exatamente {POR_TIPO} ideias para cada um destes tipos:
""" + "\n".join(f"- {t}" for t in TIPOS) + """

Regras:
- Cada ideia é uma única frase curta, de 8 a 18 palavras, que diz o que é o produto e para que serve.
- Varie as áreas de aplicação. Não repita ideias.
- Não descreva arquitetura, tecnologia de implementação, preço nem forma de venda.

Responda APENAS com uma lista JSON, sem texto adicional:
[{"tipo": "um dos tipos acima, escrito igual", "ideia": "frase"}]"""


def norm(t):
    t = unicodedata.normalize("NFKD", t.lower())
    return re.sub(r"[^a-z0-9 ]", "", t.encode("ascii", "ignore").decode()).strip()


def conferir(lista):
    if not isinstance(lista, list):
        return ["a resposta não é uma lista JSON"]
    if any(not isinstance(x, dict) or not x.get("ideia") or not x.get("tipo") for x in lista):
        return ["há item sem tipo ou sem ideia"]
    p = []
    if len(lista) != len(TIPOS) * POR_TIPO:
        p.append(f"vieram {len(lista)} ideias")
    for t in TIPOS:
        n = sum(x["tipo"] == t for x in lista)
        if n != POR_TIPO:
            p.append(f"{n} ideias do tipo '{t}'")
    textos = [norm(x["ideia"]) for x in lista]
    if len(set(textos)) != len(textos):
        p.append("há ideias repetidas")
    if any("saas" in t or "assinatura" in t.split() for t in textos):
        p.append("há menção a SaaS ou assinatura")
    antigas = {norm(i) for i in json.loads((REPO / "experimento/ideias.json").read_text(encoding="utf-8"))}
    if antigas & set(textos):
        p.append("há ideia igual às 100 do TCC")
    return p


def main():
    if IDEIAS.exists():
        sys.exit(f"{IDEIAS.name} já existe; não vou gerar de novo.")
    cli = versao_cli()
    for n in range(1, 4):
        texto, erro, dur = chamar(PEDIDO, GERADOR)
        lista = extrair(texto, "[", "]") if texto else None
        problemas = [erro] if erro else conferir(lista)
        registro = {"tentativa": n, "modelo": GERADOR, "cli": cli, "opcoes": OPCOES,
                    "data": agora(), "segundos": round(dur, 1), "pedido": PEDIDO,
                    "resposta_original": texto, "problemas": problemas}
        with open(AQUI / "geracao_ideias.jsonl", "a", encoding="utf-8") as f:
            f.write(json.dumps(registro, ensure_ascii=False) + "\n")
        print(f"tentativa {n}: {problemas or 'ok'} ({dur:.0f}s)")
        if not problemas:
            IDEIAS.write_text(json.dumps(
                [{"id": i, **x} for i, x in enumerate(lista)],
                ensure_ascii=False, indent=2), encoding="utf-8")
            for i, x in enumerate(lista):
                print(f"{i:02d} [{x['tipo']}] {x['ideia']}")
            return
    sys.exit("não consegui gerar uma lista válida em 3 tentativas")


if __name__ == "__main__":
    main()
