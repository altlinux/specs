%define _unpackaged_files_terminate_build 1
%define oname hermes-agent
%define mname hermes_agent

Name: hermes-agent
Epoch: 1
Version: 1.0.6
Release: alt3

Summary: Locally-run AI agent with tool use, web browsing, and automation
Group: Development/Other
License: MIT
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

BuildArch: noarch

BuildRequires(pre): rpm-macros-pyproject rpm-macros-nodejs
BuildRequires: rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel
# the dashboard (web/) is built with the vendored node_modules and the
# native bundler and CSS modules built from source in ALT
BuildRequires: /usr/bin/node /usr/bin/rolldown /usr/bin/esbuild
BuildRequires: node-lightningcss node-tailwindcss-oxide

# requires-python of the application and of its package manager (pm/)
Requires: python3 >= 3.14
Requires: python3 < 3.15
# tools upstream downloads on the first start
Requires: /usr/bin/ffmpeg
Requires: /usr/bin/node
Requires: /usr/bin/npm
Requires: /usr/bin/rg
Requires: /usr/bin/uv

# most modules are imported inside functions, where python3.req does not look:
# take the dependencies from the upstream metadata
# not in Sisyphus
%add_pyproject_deps_runtime_filter '^browser-harness$' '^firecrawl-anydoc$' '^resvg-py$'
# optional: too old in Sisyphus (needs >= 0.11), not built for i586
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

# Bump pyproject version to match git tag (upstream forgets to sync)
sed -i 's/^version = ".*"/version = "%version"/' pyproject.toml
# Strip non-ASCII description (em-dash) that breaks sisyphus_check
sed -i 's/ - / - /g; s/—/-/g' pyproject.toml
# upstream setup.py blocks wheel builds unless this flag is set
export HERMES_NIX_BUILD=1
%pyproject_deps_resync_metadata

# Remove the TUI and the WhatsApp bridge (not built here)
rm -rv ui-tui scripts/whatsapp-bridge

# the links of the web/ project are kept inside the vendored node_modules
mv node_modules/.web-node_modules web/node_modules
# web/ typechecks the sources of apps/shared (vitest, typescript, @types/node),
# whose own packages are not installed: let them resolve the web/ ones
ln -s ../../web/node_modules apps/shared/node_modules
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
# the dashboard: hermes_cli/web_dist
export ESBUILD_BINARY_PATH=/usr/bin/esbuild
# the build script re-runs node with a 4 GB heap a 32-bit process cannot reserve
[ "$(getconf LONG_BIT)" = 64 ] || export HERMES_WEB_BUILD_MAX_OLD_SPACE_SIZE=1536
node scripts/build/web.mjs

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
# the built dashboard is not package data of the wheel
cp -a hermes_cli/web_dist %buildroot%_datadir/%name/hermes_cli/
install -m 0644 uv.lock %buildroot%_datadir/%name/uv.lock

# entry point scripts use the private module directory
for s in hermes:hermes_cli.main hermes-agent:agent.legacy_cli hermes-acp:acp_adapter.entry ; do
    cat >%buildroot%_bindir/${s%%%%:*} <<EOF
#!%__python3
import os
import sys
sys.path.insert(0, "%_datadir/%name")
os.environ["PYTHONPATH"] = os.pathsep.join(filter(None, ("%_datadir/%name", os.environ.get("PYTHONPATH", ""))))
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
