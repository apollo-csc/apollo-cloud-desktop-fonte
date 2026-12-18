<!--
  - SPDX-FileCopyrightText: 2026 Apollo Solution
  - SPDX-License-Identifier: GPL-2.0-or-later
-->
# Apollo Cloud (ApolloDrive): licenças e código-fonte

O Apollo Cloud para desktop é software livre, baseado no
[Nextcloud Desktop Client](https://github.com/nextcloud/desktop), distribuído
sob a **GNU General Public License versão 2.0 ou posterior** (texto completo em
[`COPYING`](COPYING) e em [`LICENSES/GPL-2.0-or-later.txt`](LICENSES/GPL-2.0-or-later.txt)).

## Código-fonte correspondente

- Código-fonte de cada versão distribuída, com os scripts de build:
  <https://github.com/apollo-csc/apollo-cloud-desktop-fonte> (uma tag por
  versão distribuída, por exemplo `v35.0.4` e `v35.0.4-apollo.1`; o
  aplicativo aponta para a tag definida em `APPLICATION_SOURCE_TAG`, no
  `NEXTCLOUD.cmake`).
- O aplicativo mostra a frase "O Apollo Cloud é software livre, baseado no
  Nextcloud, sob a licença GNU GPL versão 2.0 ou posterior" (em português; em
  inglês nos outros idiomas) com dois links, **código-fonte desta
  versão** (a tag da versão instalada no repositório acima) e **licenças de
  terceiros** (este arquivo, na mesma tag), em dois lugares: **Configurações >
  Info** e na janela aberta pelo botão **Aviso legal** dessa mesma tela.
- O instalador leva, na pasta `licencas/`, o `COPYING`, este arquivo, a pasta
  `LICENSES/` (textos das licenças usadas no código deste repositório) e a pasta
  `terceiros/` (textos de licenças de bibliotecas de terceiros que não aparecem
  no código deste repositório, como o do Qt). Onde fica: no Windows, dentro da
  pasta de instalação; no macOS, em `Apollo Cloud.app/Contents/Resources/licencas/`.

## Como o pacote é gerado

O build usa o [KDE Craft](https://community.kde.org/Craft), configurado em
[`craftmaster.ini`](craftmaster.ini), e os workflows em
[`.github/workflows/`](.github/workflows/) (`apollo-release.yml` para Windows,
`apollo-release-macos.yml` para macOS). O `craftmaster.ini` fixa a revisão do
Craft (`CraftRevision`) e as versões do Qt e do brotli; as receitas (blueprints)
de cada dependência, que dizem a versão exata e de onde vem o código-fonte, são
lidas do **branch** `stable-35.0` destes repositórios, que pode mudar com o
tempo:

- <https://github.com/nextcloud/craft-blueprints-kde> (branch `stable-35.0`)
- <https://github.com/nextcloud/craft-blueprints-nextcloud> (branch `stable-35.0`)
- <https://github.com/nextcloud/craft> (commit fixado em `CraftRevision` no `craftmaster.ini`)

O workflow também ajusta a receita `nextcloud-client` antes do build (passo
"Patch upstream blueprint"); esse ajuste está no próprio workflow.

### Revisões das receitas por versão distribuída

| Versão | Commit deste repositório | craft-blueprints-kde | craft-blueprints-nextcloud |
|---|---|---|---|
| 35.0.4 | `9ecb062` (build de 14/12/2026) | [`0a90cd0`](https://github.com/nextcloud/craft-blueprints-kde/commit/0a90cd063b15a90d52b20108f5f22cd2b7841cd6) | [`d982927`](https://github.com/nextcloud/craft-blueprints-nextcloud/commit/d9829275a569d3cf83e42ad9c50140074d01dd9f) |
| 35.0.4 (tag `v35.0.4-apollo.1`) | o da tag `v35.0.4-apollo.1` no repositório do código-fonte (build com os links de código-fonte e licenças) | [`0a90cd0`](https://github.com/nextcloud/craft-blueprints-kde/commit/0a90cd063b15a90d52b20108f5f22cd2b7841cd6) | [`d982927`](https://github.com/nextcloud/craft-blueprints-nextcloud/commit/d9829275a569d3cf83e42ad9c50140074d01dd9f) |

A partir da `v35.0.4-apollo.1`, o workflow de build confere as duas revisões
antes de compilar (`admin/conferir-receitas-craft.sh`) e falha se forem outras:
a linha da tabela vale para o pacote distribuído. Para a 35.0.4 de 14/12/2026,
os commits acima eram a ponta do branch `stable-35.0` na data do build (os dois branches não receberam commits entre 03/12/2026 e a publicação
do pacote). Para obter a revisão de outro build: no log do workflow, ou na
máquina de build, `git -C <CRAFT_TARGET>/etc/blueprints/locations/<receita> rev-parse HEAD`.
Para reproduzir, use `craft --add-blueprint-repository "<url>|stable-35.0|<commit>"`
(terceiro campo = revisão) com o commit da tabela.

## Componentes de terceiros

Como saber as versões e o tipo de ligação: o Craft baixa cada dependência já
compilada do cache público do Nextcloud
(`Packager/RepositoryUrl` e `Packager/CacheVersion` no `craftmaster.ini`) e só
aceita a entrada cuja versão é igual à da receita (`fetchBinary` em
`bin/Package/PackageBase.py` do Craft); sem ela, compila a mesma versão a partir
do código-fonte. A receita `libs/openssl` do Craft `6e68448` fixa a versão
3.6.5 (`defaultTarget`) e o build compartilhado (`shared`); o `craftmaster.ini`
fixa o Qt 6.11.2 e não pede build estático, e o manifesto do cache traz
`buildStatic: False` para `libs/openssl` e `libs/qt6/*` no Windows e no macOS.
Um build feito com outra revisão do Craft precisa de linha nova aqui.

| Componente | Uso | Licença | Código-fonte |
|---|---|---|---|
| Nextcloud Desktop Client 35.0.4 | base do aplicativo | GPL-2.0-or-later (partes LGPL-2.1-or-later) | <https://github.com/nextcloud/desktop/commit/841e550e03eedbfa508293397dbf7c4e0456e8f0> (commit da 35.0.4; no repositório do Nextcloud tem a tag `v35.0.4_DO_NOT_USE`) |
| Qt 6.11.2 (Core, Gui, Widgets, Network, Xml, Sql, Svg, Qml, Quick, QuickControls2, QuickWidgets, WebSockets, Concurrent, Core5Compat, DBus), ligado dinamicamente (DLLs no Windows, bibliotecas dinâmicas no macOS) | interface e rede | LGPL-3.0-only (texto em `terceiros/Qt/LICENSE-LGPL-3.0-only.txt`, cópia sem alteração do texto que acompanha o código-fonte do Qt 6.11.2; a LGPL-3.0 complementa a GPL-3.0, cujo texto está em `LICENSES/GPL-3.0-or-later.txt`) | <https://download.qt.io/archive/qt/6.11/6.11.2/single/> |
| OpenSSL 3.6.5 (receita `libs/openssl` do Craft `6e68448`), ligado dinamicamente (libssl e libcrypto) | criptografia TLS | Apache-2.0 | <https://openssl.org/source/openssl-3.6.5.tar.gz> |
| zlib | compressão | Zlib | <https://zlib.net/> |
| SQLite | banco local de sincronização | domínio público | <https://sqlite.org/download.html> |
| brotli 1.1.1 | compressão | MIT | <https://github.com/google/brotli/tree/v1.1.1> |
| QtKeychain (Qt6Keychain) | cofre de senhas do sistema | BSD-3-Clause | <https://github.com/frankosterfeld/qtkeychain> |
| KDSingleApplication | instância única | MIT | <https://github.com/KDAB/KDSingleApplication> |
| KDE Frameworks 6: KArchive, KGuiAddons, KDBusAddons, Extra CMake Modules | arquivos, utilitários de interface | LGPL-2.0-or-later / LGPL-2.1-or-later / BSD-3-Clause | <https://invent.kde.org/frameworks> |
| Kirigami (trecho em `src/3rdparty/kirigami`) | componentes de interface | LGPL-2.0-or-later | neste repositório |
| KMessageWidget (trecho em `src/3rdparty/kmessagewidget`) | avisos na interface | LGPL-2.1-or-later | neste repositório |
| libp11 (macOS) | tokens PKCS#11 | LGPL-2.1-or-later | <https://github.com/OpenSC/libp11> |
| Sparkle (macOS, se ativado no build) | atualizações | MIT | <https://github.com/sparkle-project/Sparkle> |
| Fonte Inter (`theme/fonts/InterVariable.ttf`) | tipografia da marca | OFL-1.1 (`LICENSES/OFL-1.1.txt`) | <https://github.com/rsms/inter> |

Os textos das licenças estão na pasta [`LICENSES/`](LICENSES/). A lista acima
cobre as dependências declaradas no `CMakeLists.txt` e no `craftmaster.ini`;
dependências indiretas trazidas pelo Craft seguem as licenças declaradas nos
respectivos blueprints.

Marcas: "Nextcloud" e o logotipo Nextcloud são marcas da Nextcloud GmbH
(`LICENSES/LicenseRef-NextcloudTrademarks.txt`). O Apollo Cloud não é um
produto da Nextcloud GmbH.
