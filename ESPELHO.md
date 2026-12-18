<!--
  - SPDX-FileCopyrightText: 2026 Apollo Solution
  - SPDX-License-Identifier: GPL-2.0-or-later
-->
# Código-fonte do Apollo Cloud para desktop (ApolloDrive)

Este repositório é o **espelho público do código-fonte** de cada versão
distribuída do Apollo Cloud para desktop, como exige a GNU GPL versão 2.0 ou
posterior. Cada versão é um commit com uma tag (`v35.0.4`, `v35.0.4-apollo.1`, ...).

- **Versão desta tag:** `v35.0.4-apollo.1`, versão do aplicativo 35.0.4
  (instalador Windows `ApolloCloud` e app macOS `Apollo Cloud.app`), o build
  que mostra no aplicativo os links do código-fonte e das licenças. A tag
  `v35.0.4` continua sendo o build de 14/12/2026, sem esses links.
- **Base:** [Nextcloud Desktop Client 35.0.4](https://github.com/nextcloud/desktop/commit/841e550e03eedbfa508293397dbf7c4e0456e8f0),
  commit `841e550e03eedbfa508293397dbf7c4e0456e8f0` ("chore: bump version to
  35.0.4"; no repositório do Nextcloud esse commit tem a tag `v35.0.4_DO_NOT_USE`).
- **Licença:** GPL-2.0-or-later, ver [`COPYING`](COPYING). Componentes de
  terceiros e suas licenças: [`LICENCAS-TERCEIROS.md`](LICENCAS-TERCEIROS.md)
  e pasta [`LICENSES/`](LICENSES/).

## O que a Apollo mudou em relação ao Nextcloud 35.0.4

- Marca: nome, ícones, imagens do instalador, fonte Inter e cores
  (`NEXTCLOUD.cmake`, `theme/`, `theme.qrc.in`, `admin/win/nsi/`).
- `src/gui/application.cpp` e `src/gui/systray.cpp`: ajustes de interface
  (por exemplo, "Adicionar conta" no menu do ícone da bandeja).
- `src/libsync/theme.cpp`, `src/libsync/theme.h`, `CMakeLists.txt`,
  `config.h.in` e a tradução `translations/client_pt_BR.ts`: aviso de software
  livre com os links do código-fonte e das licenças desta versão (Configurações >
  Info e Aviso legal).
- Licenças: `LICENCAS-TERCEIROS.md`, `LICENSES/`, `terceiros/` (texto da LGPL do
  Qt) e linhas `SPDX-FileCopyrightText: 2026 Apollo Solution` nos arquivos alterados.
- Build: `craftmaster.ini`, os workflows `.github/workflows/apollo-release.yml`
  (Windows) e `.github/workflows/apollo-release-macos.yml` (macOS), que levam as
  licenças para o pacote e conferem as revisões das receitas
  (`admin/conferir-receitas-craft.sh`), e o workflow de testes Linux.

## Arquivos modificados

Modificados pela Apollo Solution entre 10/07/2026 e 18/12/2026.

Datas conferidas no histórico do repositório interno: o primeiro commit da
Apollo sobre o Nextcloud ("Apollo Cloud desktop client — branded fork") é de
10/07/2026, e os últimos commits desta versão (links do código-fonte e das
licenças, APOLLO-541) são de 18/12/2026.

Lista completa (55 arquivos) em relação ao Nextcloud Desktop 35.0.4
(commit `841e550e`), gerada com
`git diff --name-status -M 841e550e03eedbfa508293397dbf7c4e0456e8f0 v35.0.4-apollo.1`.
Legenda: `A` adicionado, `M` modificado, `R` renomeado (com a similaridade em %).

| Situação | Arquivo |
|---|---|
| `A` | `.github/workflows/apollo-release-macos.yml` |
| `A` | `.github/workflows/apollo-release.yml` |
| `M` | `.github/workflows/linux-clang-compile-tests.yml` |
| `M` | `CMakeLists.txt` |
| `A` | `ESPELHO.md` |
| `A` | `LICENCAS-TERCEIROS.md` |
| `A` | `LICENSES/OFL-1.1.txt` |
| `M` | `NEXTCLOUD.cmake` |
| `M` | `REUSE.toml` |
| `A` | `admin/conferir-receitas-craft.sh` |
| `M` | `admin/win/nsi/installer.ico` |
| `M` | `admin/win/nsi/page_header.bmp` |
| `M` | `admin/win/nsi/welcome.bmp` |
| `M` | `config.h.in` |
| `M` | `config.h.in.license` |
| `M` | `craftmaster.ini` |
| `M` | `src/gui/application.cpp` |
| `M` | `src/gui/systray.cpp` |
| `M` | `src/libsync/theme.cpp` |
| `M` | `src/libsync/theme.h` |
| `A` | `terceiros/Qt/LICENSE-LGPL-3.0-only.txt` |
| `A` | `test/apollo_licencas_check.py` |
| `M` | `test/testtheme.cpp` |
| `M` | `theme.qrc.in` |
| `M` | `theme.qrc.in.license` |
| `R086` | `theme/nextcloud.VisualElementsManifest.xml` → `theme/apollocloud.VisualElementsManifest.xml` |
| `R071` | `theme/nextcloud.VisualElementsManifest.xml.license` → `theme/apollocloud.VisualElementsManifest.xml.license` |
| `M` | `theme/black/nextcloud/state-offline.svg` |
| `M` | `theme/black/nextcloud/state-ok.svg` |
| `M` | `theme/black/nextcloud/state-pause.svg` |
| `M` | `theme/colored/Nextcloud-icon-square.svg` |
| `M` | `theme/colored/Nextcloud-icon.svg` |
| `M` | `theme/colored/Nextcloud-macOS-icon.svg` |
| `M` | `theme/colored/Nextcloud-w10startmenu.svg` |
| `M` | `theme/colored/Nextcloud-w10starttile.png` |
| `M` | `theme/colored/icons/Nextcloud-icon-win-folder.svg` |
| `M` | `theme/colored/state-error.svg` |
| `M` | `theme/colored/state-offline.svg` |
| `M` | `theme/colored/state-ok.svg` |
| `M` | `theme/colored/state-pause.svg` |
| `M` | `theme/colored/state-sync.svg` |
| `M` | `theme/colored/state-warning.svg` |
| `M` | `theme/colored/wizard_logo.png` |
| `M` | `theme/colored/wizard_logo.svg` |
| `M` | `theme/colored/wizard_logo@2x.png` |
| `A` | `theme/fonts/InterVariable.ttf` |
| `A` | `theme/fonts/InterVariable.ttf.license` |
| `M` | `theme/white/nextcloud/state-error.svg` |
| `M` | `theme/white/nextcloud/state-info.svg` |
| `M` | `theme/white/nextcloud/state-offline.svg` |
| `M` | `theme/white/nextcloud/state-ok.svg` |
| `M` | `theme/white/nextcloud/state-pause.svg` |
| `M` | `theme/white/nextcloud/state-sync.svg` |
| `M` | `theme/white/nextcloud/state-warning.svg` |
| `M` | `translations/client_pt_BR.ts` |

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
