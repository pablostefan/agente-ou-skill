"""Roda o NVIDIA SkillSpector em versão fixa, sem IA e sem passar as chaves da pessoa."""

import json
import os
import subprocess
import tempfile
from dataclasses import dataclass, field
from pathlib import Path

from regras import nome_seguro

VERSAO = "2.14.0"
DEPENDENCIAS_ATE = "2026-12-16"
LIMITE_SEGUNDOS = 300
COMANDO = [
    "uvx", "--no-config", "--python", "3.13", "--exclude-newer", DEPENDENCIAS_ATE,
    "--from", f"skillspector=={VERSAO}", "skillspector",
]
# Só o necessário para o uv funcionar: chave de API que estiver no terminal fica de fora.
VARIAVEIS = ("PATH", "HOME", "TMPDIR", "LANG", "SSL_CERT_FILE", "HTTPS_PROXY", "HTTP_PROXY",
             "NO_PROXY", "UV_CACHE_DIR", "SYSTEMROOT", "USERPROFILE", "LOCALAPPDATA", "APPDATA", "TEMP")


@dataclass
class Laudo:
    recomendacao: str = ""
    completo: bool = False
    itens: list[str] = field(default_factory=list)
    falha: str = ""


def verificar(alvo: Path) -> Laudo:
    ambiente = {nome: os.environ[nome] for nome in VARIAVEIS if nome in os.environ}
    ambiente["LANGSMITH_TRACING"] = "false"
    # Pasta vazia: o alvo não consegue plantar configuração nem módulo para o verificador carregar.
    with tempfile.TemporaryDirectory(prefix="skillspector-") as vazia:
        # A proteção do Codex bloqueia a pasta padrão de ferramentas do uv.
        ambiente["UV_TOOL_DIR"] = str(Path(vazia) / "uv")
        comando = [*COMANDO, "scan", str(alvo), "--no-llm", "--format", "json"]
        try:
            fim = subprocess.run(comando, cwd=vazia, env=ambiente, capture_output=True, timeout=LIMITE_SEGUNDOS)
        except FileNotFoundError:
            return Laudo(falha="o uv não está instalado (https://docs.astral.sh/uv/)")
        except subprocess.TimeoutExpired:
            return Laudo(falha=f"passou de {LIMITE_SEGUNDOS // 60} minutos; confira uma pasta menor")
    if not fim.stdout.strip():
        return Laudo(falha="não gerou laudo; ele precisa de internet na primeira vez e de gravar no cache do uv")
    try:
        return ler_laudo(json.loads(fim.stdout))
    except (ValueError, KeyError, TypeError, AttributeError):
        return Laudo(falha="o laudo veio num formato inesperado")


def ler_laudo(dados: dict) -> Laudo:
    if dados["execution_successful"] is not True:
        return Laudo(falha="não conseguiu ler o alvo; a proteção da sua ferramenta pode ter bloqueado")
    itens = [
        f"{i['severity']}: {i['category']} em {nome_seguro(str(i['location']['file']))}:{i['location']['start_line']}"
        for i in dados["issues"]
    ]
    return Laudo(
        recomendacao=dados["risk_assessment"]["recommendation"],
        completo=dados["analysis_completeness"]["is_complete"] is True,
        itens=itens,
    )
