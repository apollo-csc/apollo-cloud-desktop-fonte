#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Apollo Solution
# SPDX-License-Identifier: GPL-2.0-or-later
"""APOLLO-541: confere, sem precisar de Qt/CMake, a ligacao do link para o
codigo-fonte (GPL) e das licencas dentro do pacote.

Uso: python3 test/apollo_licencas_check.py   (a partir da raiz do repositorio)
Sai com codigo 1 se alguma verificacao falhar.
"""

import pathlib
import re
import sys
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED_REPO = "https://github.com/apollo-csc/apollo-cloud-desktop-fonte"

falhas = []


def check(cond, msg):
    print(("ok    " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def read(rel):
    return (ROOT / rel).read_text(encoding="utf-8")


def cmake_set(text, name):
    m = re.search(r'set\(\s*' + re.escape(name) + r'\s+"([^"]*)"', text)
    return m.group(1) if m else None


# 1. Variaveis de build
nextcloud_cmake = read("NEXTCLOUD.cmake")
repo = cmake_set(nextcloud_cmake, "APPLICATION_SOURCE_REPOSITORY_URL")
check(repo == EXPECTED_REPO, f"NEXTCLOUD.cmake aponta para o espelho ({repo})")
source_tag = cmake_set(nextcloud_cmake, "APPLICATION_SOURCE_TAG")
# A v35.0.4 do espelho e o build de 14/12/2026, sem os links: o build com eles precisa de tag propria.
check(bool(source_tag) and source_tag != "v35.0.4", f"APPLICATION_SOURCE_TAG definido e diferente da v35.0.4 ({source_tag})")

version = read("VERSION.cmake")
ver = [re.search(r"set\(\s*MIRALL_VERSION_" + p + r"\s+(\d+)", version).group(1) for p in ("MAJOR", "MINOR", "PATCH")]
tag = source_tag or "v" + ".".join(ver)
cmakelists = read("CMakeLists.txt")
i_version = cmakelists.find("include(${CMAKE_SOURCE_DIR}/VERSION.cmake)")
i_source = cmakelists.find('set(APPLICATION_SOURCE_URL "${_apollo_source_repo}/tree/${_apollo_source_tag}")')
i_config = cmakelists.find("configure_file(config.h.in")
check(0 <= i_version < i_source < i_config, "URL calculada depois de VERSION.cmake e antes de config.h")
check('"v${MIRALL_VERSION_MAJOR}.${MIRALL_VERSION_MINOR}.${MIRALL_VERSION_PATCH}"' in cmakelists, "tag padrao = v<major>.<minor>.<patch>")
check("/blob/${_apollo_source_tag}/LICENCAS-TERCEIROS.md" in cmakelists, "URL das licencas de terceiros aponta para a mesma tag")
print(f"      link esperado no app: {EXPECTED_REPO}/tree/{tag}")

# Linha da tag na tabela de revisoes, com as mesmas receitas que o workflow confere.
licencas = read("LICENCAS-TERCEIROS.md")
receitas = read("admin/conferir-receitas-craft.sh")
linha = next((l for l in licencas.splitlines() if l.startswith("|") and f"`{tag}`" in l), "")
check(bool(linha), f"LICENCAS-TERCEIROS.md tem linha da tag {tag} na tabela de revisoes")
for receita in ("craft-blueprints-kde", "craft-blueprints-nextcloud"):
    m = re.search(receita + r"=([0-9a-f]{40})", receitas)
    check(bool(m) and m.group(1) in linha, f"{receita} da linha {tag} = a conferida no workflow")
for wf in (".github/workflows/apollo-release.yml", ".github/workflows/apollo-release-macos.yml"):
    check("admin/conferir-receitas-craft.sh" in read(wf), f"{wf} confere as receitas")

config_h = read("config.h.in")
for macro in ("APPLICATION_SOURCE_URL", "APPLICATION_THIRD_PARTY_LICENSES_URL"):
    check(f'#cmakedefine {macro} "@{macro}@"' in config_h, f"config.h.in define {macro}")

# 2. Texto no app (Configuracoes > Info e Aviso legal)
theme_cpp = read("src/libsync/theme.cpp")
theme_h = read("src/libsync/theme.h")
for fn in ("sourceCodeUrl", "thirdPartyLicensesUrl", "sourceCodeNotice"):
    check(f"QString {fn}() const;" in theme_h and f"QString Theme::{fn}() const" in theme_cpp, f"Theme::{fn} declarado e implementado")


def body(fn):
    m = re.search(r"QString Theme::" + fn + r"\(\) const\n\{(.*?)\n\}", theme_cpp, re.S)
    return m.group(1) if m else ""


check("sourceCodeNotice()" in body("about"), "about() (painel Info) mostra o aviso com o link")
check("sourceCodeNotice()" in body("aboutDetails"), "aboutDetails() (Aviso legal) mostra o aviso com o link")

# 3. Traducao pt_BR das frases novas, com os mesmos marcadores
notice = body("sourceCodeNotice")
sources = [s.replace('\\"', '"') for s in re.findall(r'tr\("((?:[^"\\]|\\.)*)"\)', notice)]
check(len(sources) == 3, f"3 frases traduziveis no aviso (achei {len(sources)})")
check(all("//:" in notice.split(s.replace('"', '\\"'))[0].rsplit("tr(", 1)[0][-200:] for s in sources), "cada frase tem comentario //: para o tradutor")
ts = ET.parse(ROOT / "translations/client_pt_BR.ts")
msgs = {m.findtext("source"): m.findtext("translation") for c in ts.getroot().iter("context") if c.findtext("name") == "OCC::Theme" for m in c.iter("message")}
for s in sources:
    t = msgs.get(s)
    ok = bool(t) and sorted(re.findall(r"%\d", s)) == sorted(re.findall(r"%\d", t)) and s.count("href=") == t.count("href=")
    check(ok, "pt_BR traduz: " + s[:60] + "...")

# 4. Licencas dentro do pacote
for f in ("COPYING", "LICENCAS-TERCEIROS.md", "LICENSES/GPL-2.0-or-later.txt", "LICENSES/OFL-1.1.txt", "theme/fonts/InterVariable.ttf.license", "terceiros/Qt/LICENSE-LGPL-3.0-only.txt"):
    check((ROOT / f).is_file() and (ROOT / f).stat().st_size > 0, f"arquivo presente: {f}")
check("set(APOLLO_LICENSE_FILES COPYING LICENCAS-TERCEIROS.md)" in cmakelists, "install() leva COPYING e LICENCAS-TERCEIROS.md")
check("install(DIRECTORY LICENSES/ DESTINATION ${APOLLO_LICENSE_DESTINATION}/LICENSES)" in cmakelists, "install() leva a pasta LICENSES")
check("install(DIRECTORY terceiros/ DESTINATION ${APOLLO_LICENSE_DESTINATION}/terceiros)" in cmakelists, "install() leva a pasta terceiros (licenca do Qt)")
check("${OWNCLOUD_OSX_BUNDLE}/Contents/Resources/licencas" in cmakelists, "macOS: licencas dentro do .app")
check(re.search(r"elseif\(WIN32 AND BUILD_CLIENT\)\n\s*set\(APOLLO_LICENSE_DESTINATION licencas\)", cmakelists) is not None, "Windows: pasta licencas na instalacao")

terceiros = read("LICENCAS-TERCEIROS.md")
for ref in sorted(set(re.findall(r"LICENSES/([\w.+-]+\.txt)", terceiros))):
    check((ROOT / "LICENSES" / ref).is_file(), f"LICENCAS-TERCEIROS.md cita LICENSES/{ref} e ele existe")
for ref in sorted(set(re.findall(r"terceiros/([\w./+-]+\.txt)", terceiros))):
    check((ROOT / "terceiros" / ref).is_file(), f"LICENCAS-TERCEIROS.md cita terceiros/{ref} e ele existe")
check("LGPL-3.0-only (texto em `terceiros/Qt/LICENSE-LGPL-3.0-only.txt`" in terceiros, "linha do Qt aponta para o texto LGPL-3.0-only")
for ps1 in ("terceiros\\Qt\\LICENSE-LGPL-3.0-only.txt",):
    check(ps1 in read(".github/workflows/apollo-release.yml"), "workflow Windows confere a licenca do Qt")
check("terceiros/Qt/LICENSE-LGPL-3.0-only.txt" in read(".github/workflows/apollo-release-macos.yml"), "workflow macOS confere a licenca do Qt")

# 5. Gates no CI
check('licencas/$f' in read(".github/workflows/apollo-release-macos.yml"), "workflow macOS barra pacote sem licencas")
check("Check licenses in package (APOLLO-541)" in read(".github/workflows/apollo-release.yml"), "workflow Windows barra pacote sem licencas")

# 6. Nada de nome de cliente no codigo que vai ao espelho publico.
# Os nomes nao ficam no codigo: vem de APOLLO_NOMES_PROIBIDOS (separados por virgula),
# definida so no ambiente de quem roda o teste. Sem ela, este item e pulado.
import os
proibidos = [n.strip() for n in os.environ.get("APOLLO_NOMES_PROIBIDOS", "").split(",") if n.strip()]
if proibidos:
    systray = read("src/gui/systray.cpp")
    achados = [n for n in proibidos if re.search(re.escape(n), systray, re.I)]
    check(not achados, f"systray.cpp sem nome de cliente ({len(proibidos)} nome(s) conferido(s))")
else:
    print("  -- APOLLO_NOMES_PROIBIDOS vazia: verificacao de nomes de cliente pulada")

print()
if falhas:
    print(f"{len(falhas)} falha(s)")
    sys.exit(1)
print("todas as verificacoes passaram")
