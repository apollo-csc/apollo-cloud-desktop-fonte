<!--
  - SPDX-FileCopyrightText: 2026 Apollo Solution
  - SPDX-License-Identifier: GPL-2.0-or-later
-->
# Código-fonte do Apollo Cloud para desktop (ApolloDrive)

Este repositório é o **espelho público do código-fonte** de cada versão
distribuída do Apollo Cloud para desktop, como exige a GNU GPL versão 2.0 ou
posterior. Cada versão é um commit com uma tag (`v35.0.4`, ...).

- **Versão desta tag:** 35.0.4 (instalador Windows `ApolloCloud` e app macOS
  `Apollo Cloud.app`).
- **Base:** [Nextcloud Desktop Client 35.0.4](https://github.com/nextcloud/desktop/tree/v35.0.4).
- **Licença:** GPL-2.0-or-later, ver [`COPYING`](COPYING). Componentes de
  terceiros e suas licenças: [`LICENCAS-TERCEIROS.md`](LICENCAS-TERCEIROS.md)
  e pasta [`LICENSES/`](LICENSES/).

## O que a Apollo mudou em relação ao Nextcloud 35.0.4

- Marca: nome, ícones, imagens do instalador, fonte Inter e cores
  (`NEXTCLOUD.cmake`, `theme/`, `theme.qrc.in`, `admin/win/nsi/`).
- `src/gui/application.cpp` e `src/gui/systray.cpp`: ajustes de interface
  (por exemplo, "Adicionar conta" no menu do ícone da bandeja).
- Build: `craftmaster.ini` e os workflows `.github/workflows/apollo-release.yml`
  (Windows) e `.github/workflows/apollo-release-macos.yml` (macOS).

## Como gerar o pacote

O pacote é gerado com o [KDE Craft](https://community.kde.org/Craft),
configurado em `craftmaster.ini` (revisão do Craft, Qt e brotli fixados). As
receitas (blueprints) das dependências vêm do branch `stable-35.0` de
`github.com/nextcloud/craft-blueprints-kde` e
`github.com/nextcloud/craft-blueprints-nextcloud`; os commits usados no build
desta versão estão em [`LICENCAS-TERCEIROS.md`](LICENCAS-TERCEIROS.md)
(seção "Revisões das receitas por versão distribuída"). Os passos exatos usados
para gerar o instalador estão nos dois workflows acima e podem ser executados no GitHub
Actions de um fork deste repositório. Instruções gerais de build do cliente:
[`README.md`](README.md) e a documentação do Nextcloud Desktop Client.

O pacote distribuído não é assinado com certificado de desenvolvedor; nenhuma
chave de assinatura faz parte deste código.
