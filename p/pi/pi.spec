%define _unpackaged_files_terminate_build 1

Name: pi
Epoch:1 
Version: 1.12.0
Release: alt1

Summary: Terminal AI coding agent with read, bash, edit and write tools
License: MIT
Group: Development/Tools
Url: https://pi.dev
Vcs: https://github.com/earendil-works/pi.git

Source0: %name-%version.tar
Source1: %name-%version-node_modules.tar
Source2: %name-%version-ai-node_modules.tar
Source3: %name-%version-coding-agent-node_modules.tar
Source4: %name-%version-model-data.tar
Source5: copy-production-tree.mjs
Source6: %name-%version-chord-node_modules.tar
# pi is managed by RPM: no online version check, no self-update.
Patch0: pi-1.4.0-alt-disable-update-check.patch
# The esbuild bundle is only for npm distribution; we ship the unbundled
# dist + node_modules. Vendored esbuild is linux-x64 only and breaks the
# noarch rebuild on other arches.
Patch1: pi-1.4.0-alt-no-esbuild-bundle.patch

BuildArch: noarch

BuildRequires(pre): rpm-macros-nodejs
BuildRequires: rpm-build-nodejs
BuildRequires: node >= 22.19
BuildRequires: npm
BuildRequires: typescript-go
BuildRequires: /proc

Requires: node >= 22.19
Requires: ripgrep
Requires: fd
Requires: git-core
Requires: coreutils
# chord (experimental plugin bundling) shells out to esbuild, but the shipped
# dist excludes src/experimental (tsconfig.build.json), so nothing reaches it.
# If upstream ships the experimental server again: Requires: esbuild and
# export ESBUILD_BINARY_PATH=/usr/bin/esbuild in the wrapper.

# Vendored node_modules: do not generate Requires on bundled modules.
# nodejs.req would emit npm(@types/node) from hoisted protobufjs.
# Image resize uses photon wasm and is optional.
AutoReq: yes,nonodejs,nonodejs_native,nomono,nolua,nopython,nopython3,noshebang
AutoProv: no

# The example ships prebuilt JS and WASM. Only rebuilding it needs emcc.
%add_findreq_skiplist %nodejs_sitelib/%name/examples/extensions/doom-overlay/doom/build.sh

Provides: node-%name = %EVR
Obsoletes: pi-coding-agent

%description
pi.dev is a terminal-based AI coding agent built on the pi.dev unified LLM API.
It provides read, bash, edit and write tools, session management, an
interactive TUI and export-to-HTML.

This package builds the TypeScript monorepo offline from the upstream git
tag and ships the production JavaScript tree plus vendored npm dependencies.
It needs only a Node.js runtime at install time.

%prep
%setup -a1 -a2 -a3 -a4 -a6
%patch0 -p1
%patch1 -p1

%build
export HUSKY=0
export npm_config_ignore_scripts=true
# npm puts node_modules/.bin first. Vendored typescript@7 is a launcher for
# @typescript/typescript-linux-${arch}; npm ci only fetched the build host.
# System typescript-go is the same compiler, built per arch. Scripts call tsc.
ln -sfn /usr/bin/tsgo node_modules/.bin/tsc
ln -sfn /usr/bin/tsgo node_modules/.bin/tsgo
npm run build:offline

%install
install -d %buildroot%nodejs_sitelib/%name
node %SOURCE5 . %buildroot%nodejs_sitelib/%name
chmod 0755 %buildroot%nodejs_sitelib/%name/dist/cli.js

# Drop native addons so the noarch package does not ship arch-specific ELF.
# photon-node still works via photon_rs_bg.wasm; clipboard is optional.
# @esbuild/* ship arch-specific binaries; replaced by the system esbuild.
rm -rf %buildroot%nodejs_sitelib/%name/node_modules/@esbuild
find %buildroot%nodejs_sitelib/%name -type f -name '*.node' -delete
find %buildroot%nodejs_sitelib/%name -depth -type d \( \
	-name '*-darwin-*' -o -name '*-win32-*' -o -name '*-windows-*' \
	-o -name '*-freebsd-*' -o -name '*-android-*' \
	\) -exec rm -rf {} +

install -d %buildroot%_bindir
cat > %buildroot%_bindir/pi <<EOF
#!/bin/sh
exec /usr/bin/node %nodejs_sitelib/%name/dist/cli.js "\$@"
EOF
chmod 0755 %buildroot%_bindir/pi

%check
node packages/coding-agent/dist/cli.js --help >/dev/null

%files
%doc LICENSE README.md packages/coding-agent/CHANGELOG.md
%_bindir/pi
%nodejs_sitelib/%name/

%changelog
* Fri Jan 01 2027 Anton Farygin <rider@altlinux.org> 1:1.12.0-alt1
- 1.11.0 -> 1.12.0

* Tue Dec 22 2026 Anton Farygin <rider@altlinux.org> 1:1.11.0-alt1
- 1.10.0 -> 1.11.0

* Sat Dec 12 2026 Anton Farygin <rider@altlinux.org> 1:1.10.0-alt1
- 1.9.1 -> 1.10.0

* Fri Dec 11 2026 Anton Farygin <rider@altlinux.org> 1:1.9.1-alt1
- 1.9.0 -> 1.9.1

* Thu Dec 10 2026 Anton Farygin <rider@altlinux.org> 1:1.9.0-alt1
- 1.8.0 -> 1.9.0

* Thu Dec 03 2026 Anton Farygin <rider@altlinux.org> 1:1.8.0-alt1
- 1.7.0 -> 1.8.0

* Sat Nov 28 2026 Anton Farygin <rider@altlinux.org> 1:1.7.0-alt1
- 1.6.1 -> 1.7.0

* Wed Nov 25 2026 Anton Farygin <rider@altlinux.org> 1:1.6.1-alt1
- 1.6.0 -> 1.6.1

* Sat Nov 21 2026 Anton Farygin <rider@altlinux.org> 1:1.6.0-alt1
- 1.5.2 -> 1.6.0

* Tue Nov 10 2026 Anton Farygin <rider@altlinux.org> 1:1.5.2-alt1
- 1.5.1 -> 1.5.2

* Tue Nov 10 2026 Anton Farygin <rider@altlinux.org> 1:1.5.1-alt1
- 1.5.0 -> 1.5.1

* Fri Nov 06 2026 Anton Farygin <rider@altlinux.org> 1:1.5.0-alt1
- 1.4.0 -> 1.5.0

* Thu Oct 22 2026 Anton Farygin <rider@altlinux.org> 1:1.4.0-alt1
- 1.3.0 -> 1.4.0

* Fri Oct 16 2026 Anton Farygin <rider@altlinux.org> 1:1.3.0-alt1
- 1.2.0 -> 1.3.0

* Tue Oct 13 2026 Anton Farygin <rider@altlinux.org> 1:1.2.0-alt1
- 1.1.0 -> 1.2.0

* Thu Oct 08 2026 Anton Farygin <rider@altlinux.org> 1:1.1.0-alt1
- 1.0.4 -> 1.1.0

* Tue Oct 06 2026 Anton Farygin <rider@altlinux.org> 1:1.0.4-alt1
- 1.0.3 -> 1.0.4

* Mon Oct 05 2026 Anton Farygin <rider@altlinux.org> 1:1.0.3-alt1
- 1.0.2 -> 1.0.3

* Sun Oct 04 2026 Anton Farygin <rider@altlinux.org> 1:1.0.2-alt1
- 1.0.1 -> 1.0.2

* Sat Oct 03 2026 Anton Farygin <rider@altlinux.org> 1:1.0.1-alt1
- 1.0.0 -> 1.0.1

* Fri Oct 02 2026 Anton Farygin <rider@altlinux.org> 1:1.0.0-alt1
- 0.99.2 -> 1.0.0
- Refreshed the no-esbuild patch: upstream dropped session-backends/sqlite-node from the build chain.

* Thu Oct 01 2026 Anton Farygin <rider@altlinux.org> 1:0.99.2-alt1
- 0.87.1 -> 0.99.2
- Dropped the ES2024 tsconfig patch: upstream already targets ES2024.
- Refreshed the no-esbuild patch for the codemode/mcp build:offline chain.
- Vendor unhoisted workspace node_modules so the offline build resolves the same copies as npm ci.
- Build with system tsgo: vendored tsc is a host-only native launcher.

* Thu Sep 24 2026 Anton Farygin <rider@altlinux.org> 1:0.87.1-alt1
- 0.87.0 -> 0.87.1

* Tue Sep 22 2026 Anton Farygin <rider@altlinux.org> 1:0.87.0-alt1
- 0.86.1 -> 0.87.0

* Mon Sep 21 2026 Anton Farygin <rider@altlinux.org> 1:0.86.1-alt1
- 0.86.0 -> 0.86.1

* Sun Sep 20 2026 Anton Farygin <rider@altlinux.org> 1:0.86.0-alt1
- 0.85.1 -> 0.86.0

* Tue Sep 08 2026 Anton Farygin <rider@altlinux.org> 1:0.85.1-alt2
- Dropped Requires: esbuild, the shipped build never runs it (closes: 60461).

* Sun Sep 06 2026 Anton Farygin <rider@altlinux.org> 1:0.85.1-alt1
- 0.84.4 -> 0.85.1

* Tue Sep 01 2026 Anton Farygin <rider@altlinux.org> 1:0.84.4-alt1
- 0.84.3 -> 0.84.4

* Wed Aug 26 2026 Anton Farygin <rider@altlinux.org> 1:0.84.3-alt2
- Added Requires: fd to avoid runtime download from GitHub (closes: 60282).

* Tue Aug 25 2026 Anton Farygin <rider@altlinux.org> 1:0.84.3-alt1
- 0.84.2 -> 0.84.3
- Disabled online version check and self-update: pi is managed by RPM
  (override with PI_FORCE_VERSION_CHECK / PI_FORCE_SELF_UPDATE).

* Wed Aug 19 2026 Anton Farygin <rider@altlinux.org> 1:0.84.2-alt2
- Build with system typescript-go (tsgo 7.0.2) instead of vendored native-preview.
- Target ES2024 so tsgo 7.0.2 accepts /v regexes in packages/tui.

* Tue Aug 18 2026 Anton Farygin <rider@altlinux.org> 0.84.2-alt1
- Initial build for ALT Sisyphus.
