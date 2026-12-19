# -*- coding: utf-8 -*-
"""Funções usadas pelos dois scripts do teste em novo cenário."""
import hashlib, json, os, signal, subprocess, sys, tempfile, time
from datetime import datetime, timezone
from pathlib import Path

sys.dont_write_bytecode = True  # não deixa __pycache__ no repositório original
AQUI = Path(__file__).resolve().parent
REPO = Path(os.environ.get("AOEN_REPO", AQUI.parent))   # raiz do repositório aoen-experiment
IDEIAS = AQUI / "ideias_novo_cenario.json"
GERADOR = "claude-sonnet-5"
AVALIADOR = "claude-opus-5-5"
# sem memória do usuário, sem ferramentas, sem gravar sessão
OPCOES = ["--safe-mode", "--tools", "", "--no-session-persistence"]
PASTA_VAZIA = tempfile.mkdtemp(prefix="aoen_vazio_")


def agora():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def sha(texto):
    return hashlib.sha256(texto.encode("utf-8")).hexdigest()[:12]


def versao_cli():
    return subprocess.run(["claude", "--version"], capture_output=True,
                          text=True, timeout=60).stdout.strip()


def chamar(prompt, modelo, timeout=300):
    """Uma chamada ao claude. Devolve (texto, erro, segundos)."""
    t0 = time.time()
    p = subprocess.Popen(["claude", "-p", "--model", modelo, *OPCOES],
                         stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True, encoding="utf-8",
                         cwd=PASTA_VAZIA, start_new_session=True)
    try:
        out, err = p.communicate(prompt, timeout=timeout)
    except subprocess.TimeoutExpired:
        os.killpg(p.pid, signal.SIGKILL)
        p.communicate()
        return "", "tempo esgotado", time.time() - t0
    dur = time.time() - t0
    if p.returncode != 0 or not out.strip():
        return "", (err.strip() or out.strip() or f"código {p.returncode}")[:400], dur
    return out.strip(), "", dur


def extrair(texto, abre="{", fecha="}"):
    i, j = texto.find(abre), texto.rfind(fecha) + 1
    try:
        return json.loads(texto[i:j]) if i >= 0 and j > i else None
    except json.JSONDecodeError:
        return None
