%define _unpackaged_files_terminate_build 1
%define oname hermes-agent
%define mname hermes_agent

Name: hermes-agent
Epoch: 1
Version: 1.1.2
Release: alt1

Summary: Locally-run AI agent with tool use, web browsing, and automation
Group: Development/Other
# noVNC: MPL-2.0, fonts: OFL-1.1, codicons: CC-BY-4.0
License: MIT AND MPL-2.0 AND OFL-1.1 AND CC-BY-4.0
Url: https://github.com/NousResearch/hermes-agent
Vcs: https://github.com/NousResearch/hermes-agent.git

# Source-url: https://github.com/NousResearch/hermes-agent/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: %pyproject_deps_config_name
Patch: hermes-agent-61760.patch
Patch1: hermes-agent-version-stamp.patch
Patch2: hermes-agent-system-tools.patch
Patch3: hermes-agent-no-own-code-installs.patch
Patch4: hermes-agent-no-self-update.patch
Patch5: hermes-agent-alt-packages.patch
Patch6: hermes-agent-node-websocket.patch
Patch7: hermes-agent-shiki.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-pyproject rpm-macros-nodejs
BuildRequires: rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel
# the dashboard, Webapp and TUI are built with the vendored node_modules and the
# native bundler and CSS modules built from source in ALT
BuildRequires: /usr/bin/node /usr/bin/rolldown /usr/bin/esbuild
BuildRequires: node-lightningcss node-tailwindcss-oxide

# the lower bound of the application's package manager (pm/)
Requires: python3 >= 3.14
# tools upstream downloads on the first start
Requires: /usr/bin/ffmpeg
Requires: /usr/bin/node
Requires: /usr/bin/npm
Requires: /usr/bin/rg
Requires: /usr/bin/uv

# most modules are imported inside functions, where python3.req does not look:
# take the dependencies from the upstream metadata
# not in Sisyphus
%add_pyproject_deps_runtime_filter '^browser-harness$' '^firecrawl-anydoc$' '^quickjs-ng$' '^resvg-py$'
# optional: too old in Sisyphus (needs >= 1.0), not built for i586
%add_pyproject_deps_runtime_filter '^nemo-relay$' '^pillow-heif$'
# the C part of ruamel.yaml, packaged as ruamel-yaml.clib
%add_pyproject_deps_runtime_filter '^ruamel-yaml-clib$'
%pyproject_runtimedeps_metadata

# application: keep its modules private and provide nothing but itself
AutoProv: yes,nopython3
%add_python3_path %_datadir/%name
%add_python3_self_prov_path %buildroot%_datadir/%name
%add_findreq_skiplist %_datadir/%name/skills/* %_datadir/%name/optional-skills/*

# optional mem0ai memory plugin (extra "mem0", not in Sisyphus)
%add_python3_req_skip mem0.configs.llms.base mem0.configs.llms.openai mem0.llms.base mem0.llms.openai

%description
hermes-agent is a self-improving AI agent that creates skills from
experience, improves them during use, and runs anywhere. It supports tool
use, web browsing, automation, voice, messaging, and many integrations.

%prep
%setup -a1
%patch -p1
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1

# Bump pyproject version to match git tag (upstream forgets to sync)
sed -i 's/^version = ".*"/version = "%version"/' pyproject.toml
# Strip non-ASCII description (em-dash) that breaks sisyphus_check
sed -i 's/ - / - /g; s/—/-/g' pyproject.toml
# upstream setup.py blocks wheel builds unless this flag is set
export HERMES_NIX_BUILD=1
%pyproject_deps_resync_metadata

rm -r scripts/whatsapp-bridge

# Restore the pnpm workspace links saved by the postinstall hook.
for project in web ui-tui ui-tui/packages/* apps/desktop apps/shared; do
    mv "node_modules/.projects/$project/node_modules" "$project/"
done
ln -s ../../../node_modules/.pnpm/node_modules/shiki apps/desktop/node_modules/shiki
# esbuild's JS loader resolves the host-specific optional package. rpmgs
# stripped its executable, and the build CPU can differ from the vendor CPU.
for parent in node_modules/.pnpm/esbuild@*/node_modules; do
    bin="$parent/@esbuild/linux-$(node -p process.arch)/bin"
    mkdir -p "$bin"
    ln -s /usr/bin/esbuild "$bin/esbuild"
done
# Use the source-built native Node modules supplied by ALT. Replace the whole
# module, including its JavaScript loader, to keep the native ABI consistent.
for parent in node_modules/.pnpm/*/node_modules node_modules; do
    for module in rolldown lightningcss; do
        if [ -d "$parent/$module" ] || [ -L "$parent/$module" ]; then
            rm -r "$parent/$module"
            ln -s %nodejs_sitelib/$module "$parent/$module"
        fi
    done
    # Keep upstream's loader: it declares named ESM exports such as Scanner.
    # The system package supplies the Rust binding compiled for this CPU.
    if [ -d "$parent/@tailwindcss/oxide" ]; then
        binding=tailwindcss-oxide.linux-$(node -p process.arch)-gnu.node
        ln -sf %nodejs_sitelib/@tailwindcss/oxide/$binding \
            "$parent/@tailwindcss/oxide/$binding"
    fi
done
# upstream's loader knows only the prebuilt targets: let it load the system
# binding of any other Linux CPU (ia32 on i586)
sed -i 's|^\( *\)loadErrors.push(new Error(`Unsupported architecture on Linux: ${process.arch}`))|\1try { return require(`./tailwindcss-oxide.linux-${process.arch}-gnu.node`) } catch (e) { loadErrors.push(e) }|' \
    node_modules/.pnpm/@tailwindcss+oxide@*/node_modules/@tailwindcss/oxide/index.js

%build
# upstream setup.py blocks wheel builds unless this flag is set
export HERMES_NIX_BUILD=1
%pyproject_build
# Keep the renderer and its native worker pool within a 32-bit address space.
if [ "$(getconf LONG_BIT)" = 32 ]; then
    export NODE_OPTIONS=--max-old-space-size=1536 RAYON_NUM_THREADS=1
fi
node scripts/build/web.mjs
node scripts/build/tui.mjs --source "$PWD" --out "$PWD/.build/tui"
mv .build/tui/dist hermes_cli/tui_dist
mv .build/tui/package.json hermes_cli/tui_dist/
node scripts/build/webapp.mjs --source "$PWD" --out "$PWD/apps/desktop/dist-webapp"

# Parse every emitted script as ESM, irrespective of the nearest package.json.
find hermes_cli/web_dist hermes_cli/tui_dist apps/desktop/dist-webapp -type f -name '*.js' -exec sh -ec '
    for file do
        cp "$file" .build/check.mjs
        node --check .build/check.mjs || { echo "Invalid JavaScript in $file" >&2; exit 1; }
    done
' sh {} +

%install
%pyproject_install
# move the application modules to a private directory
mkdir -p %buildroot%_datadir
mv %buildroot%python3_sitelibdir %buildroot%_datadir/%name
# stamp the installed tree with the upstream release version
stamp_path=$(PYTHONPATH=%buildroot%_datadir/%name python3 -c 'from pm.paths import install_stamp_path; from pathlib import Path; print(install_stamp_path(Path("%buildroot%_datadir/%name")))')
python3 scripts/write_install_stamp.py \
	--output "$stamp_path" \
	--display-version %version --base-version %version \
	--distribution alt --update-mechanism external
# the system Python modules are the dependency environment of the application
# (both library dirs: the package is noarch)
mkdir -p %buildroot%_datadir/%name/pm-runtime
python3 - "$stamp_path" %buildroot%_datadir/%name/pm-runtime/pm-runtime.json <<EOF
import json, sys
noarch = "/usr/lib/python3/site-packages"
with open(sys.argv[1]) as f:
    stamp = json.load(f)
stamp["pythonPath"] = ["%_datadir/%name", "/usr/lib64/python3/site-packages", noarch]
stamp["pmRuntime"] = "%_datadir/%name/pm-runtime"
for path, data in (sys.argv[1], stamp), (sys.argv[2], {"python": "%__python3", "sitePackages": noarch}):
    with open(path, "w") as f:
        f.write(json.dumps(data, indent=2) + "\n")
EOF
# hermes update names the system package manager
echo alt > %buildroot%_datadir/%name/.install_method
# the wheel does not ship runtime data; installed code resolves these dirs next to its modules
cp -a locales skills optional-skills plugin-catalog %buildroot%_datadir/%name/
# The three frontend bundles are built after the wheel.
mkdir -p %buildroot%_datadir/%name/apps/desktop
cp -a apps/desktop/dist-webapp %buildroot%_datadir/%name/apps/desktop/
cp -a hermes_cli/tui_dist hermes_cli/web_dist %buildroot%_datadir/%name/hermes_cli/
# receipts of the build scripts record the build CPU: the package is noarch
rm -v %buildroot%_datadir/%name/{apps/desktop/dist-webapp,hermes_cli/tui_dist,hermes_cli/web_dist}/hermes-build.json
# licenses of the components bundled into Webapp (the fonts have theirs)
licenses=%buildroot%_datadir/%name/apps/desktop/dist-webapp/licenses
mkdir -p $licenses/novnc $licenses/codicons
novnc=$(echo node_modules/.pnpm/@novnc+novnc@*/node_modules/@novnc/novnc)
install -m 0644 $novnc/LICENSE.txt $novnc/docs/LICENSE.MPL-2.0 $licenses/novnc/
install -m 0644 node_modules/.pnpm/@vscode+codicons@*/node_modules/@vscode/codicons/LICENSE $licenses/codicons/
install -m 0644 uv.lock %buildroot%_datadir/%name/uv.lock

# entry point scripts use the private module directory
for s in hermes:hermes_cli.main hermes-agent:agent.legacy_cli hermes-acp:acp_adapter.entry ; do
    cat >%buildroot%_bindir/${s%%%%:*} <<EOF
#!%__python3
import os
import sys
sys.path.insert(0, "%_datadir/%name")
os.environ["PYTHONPATH"] = os.pathsep.join(filter(None, ("%_datadir/%name", os.environ.get("PYTHONPATH", ""))))
os.environ.setdefault("HERMES_WEBAPP_DIST", "%_datadir/%name/apps/desktop/dist-webapp")
from ${s#*:} import main
sys.exit(main())
EOF
done

%files
%doc README.md LICENSE SECURITY.md
%_bindir/hermes
%_bindir/hermes-agent
%_bindir/hermes-acp
%_datadir/%name/

%changelog
* Wed Dec 30 2026 Vitaly Lipatov <lav@altlinux.ru> 1:1.1.2-alt1
- new version 1.1.2
- fix dashboard JavaScript with Vite 8.4.1 (closes: #62189)
- build and install the Webapp renderer (closes: #62187)
- bundle the terminal UI for system Node.js (closes: #62191)
- drop the upper bound of the python3 version
- list the licenses of the bundled Webapp components

* Fri Dec 25 2026 Vitaly Lipatov <lav@altlinux.ru> 1:1.0.6-alt3
- allow the downloads needed by the features the user turns on:
  language servers, speech models, Python and npm tools
- keep the background install of default plugins and the frontend
  rebuild disabled
- require uv

* Wed Dec 23 2026 Vitaly Lipatov <lav@altlinux.ru> 1:1.0.6-alt2
- do not download binaries into ~/.hermes (closes: #62065):
  + use python3, uv, node, npm, pnpm, ripgrep, ffmpeg and chromium
    from the system (based on the patch by iv@)
  + use the system Python modules, never build a private environment
  + disable all downloads: tools, PyPI and npm packages, language
    servers, speech models, background install of default plugins
- remove the self-update code: hermes update points to epm
- install espeak-ng for NeuTTS with epm or apt-get
- require python3 3.14 explicitly
- require ffmpeg, node, npm and ripgrep
- require the Python modules listed in the upstream metadata

* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 1:1.0.6-alt1
- new version 1.0.6 (closes: #61944)

* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 1:0.23.6-alt1
- new version 0.23.6
- build and package the web dashboard of hermes dashboard (closes: #61761):
  + added BuildRequires: /usr/bin/node, /usr/bin/rolldown, /usr/bin/esbuild,
    node-lightningcss, node-tailwindcss-oxide (native modules from ALT),
    rpm-macros-nodejs, rpm-macros-pyproject (in place of rpm-build-pyproject
    in BuildRequires(pre))
- fix the import from Claude Code and Codex CLI on the first run
  (closes: #61760):
  + ship uv.lock needed to enable a catalog plugin
  + pass the private module directory to child processes
  + skip the import when the plugin could not be enabled

* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 1:0.23.4-alt1
- new version 0.23.4 (upstream moved to semantic versions: Epoch 1)
- set the install stamp from the upstream v0.23.4 tag
- avoid pinning an upstream commit in the install stamp
- add the automatic ruamel.yaml dependency (closes: #61236)

* Sun Oct 11 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.9.24-alt1
- new version 2026.9.24
- move application modules out of python3 site-packages to %%_datadir/%%name
  (provide only the package itself)

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.7.7.2-alt1
- new version 2026.7.7.2

* Mon May 04 2026 Vitaly Lipatov <lav@altlinux.ru> 2026.4.30-alt1
- initial build for ALT Sisyphus
