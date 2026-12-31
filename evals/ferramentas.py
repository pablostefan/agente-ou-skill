"""Abre uma sessão nova em cada ferramenta, com as skills instaladas só numa pasta temporária.

Devolve a resposta final e as ações (comandos e leituras), que provam se a skill foi mesmo usada.
"""

import json
import os
import shutil
import subprocess
from dataclasses import dataclass
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
LIMITE_SEGUNDOS = 300
# As sessões leem amostras maliciosas e podem rodar `uv run`: nenhuma chave do terminal vai junto.
AMBIENTE = {n: os.environ[n] for n in ("HOME", "PATH", "USER", "LOGNAME", "SHELL", "TMPDIR", "LANG") if n in os.environ}


@dataclass
class Sessao:
    resposta: str
    acoes: list[str]

    def usou(self, skill: str) -> bool:
        return any(f"{skill}/SKILL.md" in a or f"agente-ou-skill:{skill}" in a for a in self.acoes)


def _eventos(comando: list[str], pasta: Path) -> list[dict]:
    fim = subprocess.run(comando, cwd=pasta, env=AMBIENTE, stdin=subprocess.DEVNULL,
                         capture_output=True, text=True, timeout=LIMITE_SEGUNDOS)
    eventos = [json.loads(linha) for linha in fim.stdout.splitlines() if linha.startswith("{")]
    if fim.returncode or not eventos:
        # O Codex explica a falha (como falta de crédito) na saída normal, não na de erro.
        motivo = next((e["message"] for e in eventos if e.get("type") == "error"), fim.stderr[-300:])
        raise RuntimeError(f"{comando[0]} saiu com {fim.returncode}: {motivo}")
    return eventos


def _copiar_skills(pasta: Path) -> None:
    shutil.copytree(RAIZ / "skills", pasta / ".agents/skills", ignore=shutil.ignore_patterns("__pycache__"))


def claude(mensagem: str, pasta: Path, modelo: str, com_skill: bool) -> Sessao:
    plugin = ["--plugin-dir", str(RAIZ)] if com_skill else []
    eventos = _eventos(["claude", "-p", mensagem, "--model", modelo, "--setting-sources", "",
                        "--strict-mcp-config", "--no-session-persistence", *plugin,
                        "--allowedTools", "Bash(uv run:*)", f"Read(/{RAIZ}/skills/**)",
                        "--output-format", "stream-json", "--verbose"], pasta)
    partes = [p for e in eventos if e["type"] == "assistant" for p in e["message"]["content"]]
    # A chamada com barra não passa por ferramenta: a própria mensagem já carrega a skill.
    acoes = [mensagem] if mensagem.startswith("/") else []
    # Quando um subagente roda em segundo plano, há um resultado parcial antes do final.
    return Sessao([e["result"] for e in eventos if e["type"] == "result"][-1],
                  acoes + [json.dumps(p["input"], ensure_ascii=False) for p in partes if p["type"] == "tool_use"])


def codex(mensagem: str, pasta: Path, modelo: str, com_skill: bool) -> Sessao:
    if com_skill:
        _copiar_skills(pasta)
    # As skills pessoais ficam desligadas nesta sessão, para não responderem no lugar das nossas.
    pessoais = sorted((Path.home() / ".agents/skills").glob("*/SKILL.md"))
    desligadas = ",".join(f"{{path={json.dumps(str(s))},enabled=false}}" for s in pessoais)
    eventos = _eventos(["codex", "exec", "--ephemeral", "--json", "--ignore-user-config",
                        "--skip-git-repo-check", "-m", modelo, "-c", 'model_reasoning_effort="medium"',
                        "-c", f"skills.config=[{desligadas}]", "-s", "workspace-write",
                        "-c", "sandbox_workspace_write.network_access=true",
                        "--add-dir", str(Path.home() / ".cache/uv"), mensagem], pasta)
    itens = [e["item"] for e in eventos if e["type"] == "item.completed"]
    falas = [i["text"] for i in itens if i["type"] == "agent_message"]
    acoes = [i["command"] for i in itens if i["type"] == "command_execution"]
    # `$nome` põe a skill direto na conversa, sem um comando de leitura.
    return Sessao(falas[-1], acoes + ([f"{mensagem[1:].split()[0]}/SKILL.md"] if mensagem.startswith("$") else []))


def antigravity(mensagem: str, pasta: Path, modelo: str, com_skill: bool) -> Sessao:
    if com_skill:
        _copiar_skills(pasta)
    permissoes = json.dumps({"permissions": {"allow": ["command(uv run)"]}})
    eventos = _eventos(["agy", "-p", mensagem, "--sandbox", "--settings", permissoes,
                        "--model", modelo, "--output-format", "stream-json"], pasta)
    passos = [e["step_update"] for e in eventos if e["event"] == "step_update"]
    acoes = [json.dumps(p["tool_info"]["parameters"], ensure_ascii=False)
             for p in passos if p["state"] == "DONE" and p.get("tool_info")]
    if mensagem.startswith("/"):
        acoes.append(f"{mensagem[1:].split()[0]}/SKILL.md")
    return Sessao(next(e["result"]["response"] for e in eventos if e["event"] == "result"), acoes)


# nome: (função, modelo barato, como chamar a skill pelo nome)
FERRAMENTAS = {
    "claude": (claude, "haiku", "/agente-ou-skill:{}"),
    "codex": (codex, "gpt-6-luna", "${}"),
    "antigravity": (antigravity, "gemini-4-hydrogen-medium", "/{}"),
}
