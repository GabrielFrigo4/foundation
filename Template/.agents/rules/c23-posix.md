---
description: Regras de domínio Foundation Hub para código C23, utilitários POSIX.1-2024, zero dependências externas e portabilidade estrita.
globs: "**/*"
always_on: true
---

# Padrões de Domínio — Foundation Hub (C23 & POSIX)

Projetos derivados do `Foundation/Template` formam a camada fundacional do ecossistema: utilitários de sistema, bibliotecas base, especificações e texto técnico de referência.

## 1. Disciplina de C23 & Segurança de Tipos

- Compile com padrão explícito e alertas rígidos: `-std=c23 -Wall -Wextra -Wpedantic -Wconversion -Wshadow`.
- Prefira inteiros de largura fixa (`stdint.h`), aritmética checada (`stdckdint.h`) e checagem explícita de retorno em toda chamada de sistema.
- Valide caminhos críticos sob sanitizers (`-fsanitize=address,undefined`) durante desenvolvimento e CI quando suportado pelo compilador.

## 2. Portabilidade POSIX.1-2024

- Scripts de automação e hooks usam exclusivamente `#!/usr/bin/env sh` com sintaxe POSIX estrita (sem bashismos, arrays ou `[[ ... ]]`).
- Evite `sed -i` (incompatível entre GNU, FreeBSD, OpenBSD e macOS); prefira substituições atômicas via Python stdlib ou `awk` + arquivo temporário + `mv -f`.
- Makefiles começam com `.POSIX:` e `.SILENT:`, encapsulando chamadas recursivas em subshells `(cd dir && $(MAKE) target)`.

## 3. Dependências, Permissões & Hermetismo

- Zero dependências externas desnecessárias no núcleo de runtime: priorize C puro + libc POSIX ou Python 3.11+ stdlib.
- Preserve modos octais exatos no índice Git (`0755` apenas para entrypoints executáveis e hooks; `0644` para bibliotecas *sourced*, código-fonte e documentação).
- Garanta hermetismo total: remover `.agents/` não pode quebrar build, testes, hooks ou execução em produção.

## 4. Documentação, Testes & Revisão

- Documente contratos públicos, códigos de saída e limites de entrada no `README.md` e nas docstrings/cabeçalhos de módulo.
- Cubra casos de borda, entradas vazias, falhas de I/O e limites numéricos com testes determinísticos sem rede.
- Execute `make ci` (ou `make test` + `make audit`) antes de commitar e confirme pipelines verdes após o push.
