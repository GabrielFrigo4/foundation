# 🚀 {{PROJECT_NAME}}

> {{PROJECT_DESCRIPTION}}

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](#)
[![C23 Standard](https://img.shields.io/badge/Standard-C23-informational.svg)](#)
[![POSIX.1-2024](https://img.shields.io/badge/POSIX.1--2024-Compatible-success.svg)](#)

---

## 📖 Visão Geral

O **{{PROJECT_NAME}}** é um repositório fundacional do hub `Foundation`, projetado sob os 22 princípios soberanos de engenharia com foco em C23 estrito, portabilidade POSIX.1-2024, especificações autocontidas e zero dependências externas desnecessárias.

### 🌟 Destaques de Arquitetura

- **C23 e POSIX.1-2024:** Compilação estrita (`-std=c23 -Wall -Wextra -Wpedantic -Wconversion`), sanitizers em testes (`-fsanitize=address,undefined`) e scripts `sh` portáveis sem bashismos ou `sed -i`.
- **Zero Dependências Ocultas:** Código de produção compilável com toolchain C/POSIX padrão; hooks, tarefas e auditorias usam apenas Python `3.11+` (`stdlib`).
- **Quality Gates Nativos:** Shims POSIX `sh` em `.githooks/` delegando para `.scripts/{lib,hooks,tasks}/` em fonte única com `ci.yml` e `Makefile`, mais suíte de auditoria em `.scripts/audit/`.
- **Orquestração Padronizada:** `Makefile` híbrido (`.POSIX:` e `.SILENT:`) com slots `template:sync:local` e entrypoint `py -3 -B .scripts/tasks` no Windows nativo sem `make`.

---

## ⚡ Início Rápido

### Pré-requisitos

- Compilador C com suporte a C23 (`clang` ou `gcc` moderno) e linker/toolchain POSIX (`make` compatível com `.POSIX:`).
- Shell POSIX (`sh`, FreeBSD `sh`, OpenBSD `ksh`, `dash` ou `bash`).
- Git e Python `3.11+` (`stdlib`) para hooks, tarefas e auditorias.
- [Prettier](https://prettier.io/) (opcional, para formatação de Markdown e configs).

### Inicialização a partir do Template

```sh
./init.sh "MeuProjeto" "Descrição concisa do projeto"
make hooks
make ci
```

No Windows nativo sem `make`:

```sh
py -3 -B .scripts/tasks hooks
py -3 -B .scripts/tasks help
py -3 -B .scripts/tasks test
```

---

## 🛠️ Catálogo de Comandos do Makefile

```text
    make help                   Exibe o catálogo de comandos disponíveis
    make build                  Compila os artefatos de produção em bin/
    make dev                    Executa o projeto em modo interativo
    make check                  Valida integridade e sintaxe de shell scripts
    make test                   Executa a suíte de testes automatizados e doctests
    make doctest                Executa doctests Python filtrados via AST
    make audit                  Executa a suíte canônica de auditoria estática
    make format                 Formata código e documentação
    make prettier               Formata arquivos suportados com Prettier
    make lint                   Valida formatação com Prettier sem alterar arquivos
    make lint-format            Alias para lint (verificação Prettier)
    make hooks                  Configura e aplica permissões em .githooks/
    make ci                     Executa pipeline completa de validação local
    make clean                  Remove artefatos de build e arquivos temporários
```

---

## 🗂️ Estrutura do Repositório

```text
.
├── .agents/
│   └── rules/
├── .githooks/
├── .github/
│   └── workflows/
├── .scripts/
│   ├── audit/
│   ├── hooks/
│   ├── lib/
│   ├── tasks/
│   ├── _compat.py
│   ├── _ui.py
│   ├── actions.py
│   └── ui.sh
├── tests/
├── .editorconfig
├── .gitattributes
├── .gitignore
├── .prettierignore
├── .prettierrc
├── AGENTS.md
├── CONTRIBUTING.md
├── init.sh
├── LICENSE
├── Makefile
├── PRINCIPLES.md
├── README.md
├── TODO.md
└── VERSION
```

- **`.agents/rules/`:** regras canônicas para agentes de IA (`clean-code`, `principles`, `c23-posix`).
- **`.githooks/` e `.github/workflows/`:** shims POSIX `sh` finos (`pre-commit`, `commit-msg`) e workflow `ci.yml`.
- **`.scripts/`:** auditoria estática (`audit/`), motor compartilhado de hooks, CI e tarefas (`lib/`, `hooks/`, `tasks/`), utilitários (`actions.py`, `ui.sh`) e camadas _opt-in_ (`_compat.py`, `_ui.py`).
- **`tests/`:** smoke tests `unittest` do scaffold (`test_template_smoke.py`), executados via `make test`.
- **`init.sh` e `Makefile`:** inicializador POSIX sem `sed -i` e orquestrador silencioso híbrido (`# template:sync`).

---

## 📜 Governança & Licença

Este projeto segue os princípios definidos em [PRINCIPLES.md](PRINCIPLES.md) e [AGENTS.md](AGENTS.md).

Distribuído sob licença aberta [MIT](LICENSE).
