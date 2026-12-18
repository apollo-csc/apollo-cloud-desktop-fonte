#!/usr/bin/env bash
# SPDX-FileCopyrightText: 2026 Apollo Solution
# SPDX-License-Identifier: GPL-2.0-or-later
#
# [apollo] APOLLO-541: confere que as receitas do Craft usadas no build são as
# da linha da versão na tabela "Revisões das receitas por versão distribuída"
# do LICENCAS-TERCEIROS.md. Se um branch stable-35.0 andou, o build falha aqui:
# atualize a tabela (e os valores abaixo) antes de distribuir.
#
# Uso: admin/conferir-receitas-craft.sh <pasta-onde-procurar>...
set -euo pipefail

# "receita=commit" (sem array associativo: o bash do macOS é 3.2)
ESPERADO="craft-blueprints-kde=0a90cd063b15a90d52b20108f5f22cd2b7841cd6
craft-blueprints-nextcloud=d9829275a569d3cf83e42ad9c50140074d01dd9f"

[ "$#" -gt 0 ] || { echo "uso: $0 <pasta>..." >&2; exit 2; }

falhou=0
for par in $ESPERADO; do
  receita=${par%%=*}
  esperado=${par#*=}
  dir=""
  for base in "$@"; do
    [ -d "$base" ] || continue
    dir=$(find "$base" -maxdepth 7 -type d -path "*/etc/blueprints/locations/$receita" 2>/dev/null | head -n 1)
    [ -n "$dir" ] && break
  done
  if [ -z "$dir" ]; then
    echo "[apollo] FALHOU: receita $receita não encontrada em: $*" >&2
    falhou=1
    continue
  fi
  atual=$(git -C "$dir" rev-parse HEAD)
  echo "[apollo] $receita: $atual ($dir)"
  if [ "$atual" != "$esperado" ]; then
    echo "[apollo] FALHOU: $receita está em $atual; a tabela do LICENCAS-TERCEIROS.md diz $esperado" >&2
    falhou=1
  fi
done
exit "$falhou"
