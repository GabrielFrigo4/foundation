# ⚡ Foundation Hub

> **Orquestrador Federado de Utilitários de Sistema, Preservação Técnica & Texto Puro**<br />
> _O pilar fundacional do ecossistema de engenharia de Gabriel Frigo._<br />
> 🌐 **Site oficial:** [https://fnd.gabrielfrigo.dev.br](https://fnd.gabrielfrigo.dev.br)

<div align="center">

[![Site](https://img.shields.io/badge/Site-fnd.gabrielfrigo.dev.br-0ea5e9?logo=googlechrome&logoColor=white)](https://fnd.gabrielfrigo.dev.br)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Standards: POSIX.1](https://img.shields.io/badge/Standards-POSIX.1-success.svg?logo=ieee&logoColor=white)](https://pubs.opengroup.org/onlinepubs/9699919799/)
[![CI](https://github.com/GabrielFrigo4/foundation/actions/workflows/ci.yml/badge.svg)](https://github.com/GabrielFrigo4/foundation/actions/workflows/ci.yml)
[![Ecosystem](https://img.shields.io/badge/Ecosystem-Federated_Hub-purple.svg)](https://github.com/GabrielFrigo4)

</div>

---

## 📖 Visão Geral

O repositório **Foundation** é o ponto de entrada canônico para as ferramentas e referências essenciais do ecossistema. Inspirado na simplicidade atemporal do Unix, ele reúne três pilares complementares de software e conhecimento:

```mermaid
flowchart TD
    subgraph FH ["⚡ Foundation Hub"]
        direction LR
        SU["🛠️ Core POSIX<br/>Utilitários C99 / POSIX.1<br/>Controle via wheel (rtdo / rtgo)"]
        LB["📚 Library<br/>Acervo Curado CS & Math<br/>Preservação Digital Git + Releases"]
        RT["📝 Raw Text<br/>Manifestos, Handbooks<br/>Templates & Conhecimento Puro"]
    end
```

---

## 🧩 Os Componentes do Foundation

| Componente                        | Foco & Responsabilidade                                                        | Tecnologias Centrais    | Repositório Remoto                                                        |
| :-------------------------------- | :----------------------------------------------------------------------------- | :---------------------- | :------------------------------------------------------------------------ |
| [**`Core POSIX`**](<Core POSIX/>) | Suíte minimalista de ferramentas e elevação de privilégios (`rtdo`, `rtgo`)    | C99, POSIX.1-2008, Make | [`GabrielFrigo4/core-posix`](https://github.com/GabrielFrigo4/core-posix) |
| **`Library`**                     | Acervo atemporal e preservação digital de bibliografia essencial em computação | Markdown, LaTeX, Git    | 🔒 Privado (`GabrielFrigo4/library`)                                      |
| **`Raw Text`**                    | Base de conhecimento em texto puro, manifestos técnicos e templates            | Plain Text, POSIX Shell | 🔒 Privado (`GabrielFrigo4/raw-text`)                                     |

---

## 🚀 Como Obter e Operar

Clonagem recursiva:

```sh
git clone --recursive "https://github.com/GabrielFrigo4/foundation.git"
cd foundation
```

Clonagem simples seguida de inicialização via Makefile:

```sh
git clone "https://github.com/GabrielFrigo4/foundation.git"
cd foundation
make clone
```

### Operações com o Makefile

```sh
make status
make pull
make test
```

---

## 📜 Governança e Princípios

- **Princípios de Engenharia:** Consulte [PRINCIPLES.md](PRINCIPLES.md) para os 22 princípios canônicos aplicados.
- **AI Agent Briefing:** Instruções estritas de operação para agentes autônomos em [AGENTS.md](AGENTS.md).
