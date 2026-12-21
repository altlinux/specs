%define _unpackaged_files_terminate_build 1
%def_with check

Name: firefox-mcp
Version: 0.11.2
Release: alt1

Summary: Model Context Protocol server for Firefox
License: MIT AND Apache-2.0
Group: Development/Tools
Url: https://github.com/mozilla/firefox-mcp
VCS: https://github.com/mozilla/firefox-mcp.git
# Firefox does not support 32-bit architectures
ExcludeArch: %ix86

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Patch0: %name-%version-alt-linux.patch

Requires: firefox
Requires: geckodriver
Requires: node

BuildRequires: /proc
BuildRequires: node
BuildRequires: esbuild

%description
firefox-mcp lets Model Context Protocol clients control Firefox over
standard input and output. Clients can navigate pages, inspect the DOM,
take screenshots and debug network requests.

%prep
%setup -a1
%autopatch -p1

%build
esbuild src/index.public.ts --bundle --platform=node --format=esm --target=node20 \
	--define:__SERVER_NAME__='"@mozilla/firefox-mcp"' \
	--define:__SERVER_VERSION__='"%version"' \
	--define:process.env.NODE_ENV='"production"' \
	--banner:js='import { createRequire } from "node:module"; const require = createRequire(import.meta.url);' \
	--outfile=dist/index.mjs
esbuild src/firefox/snapshot/injected/snapshot.injected.ts --bundle \
	--global-name=__SnapshotInjected --target=es2020 --minify \
	--outfile=dist/snapshot.injected.global.js
sed -i '1c#!/usr/bin/node' dist/index.mjs

%install
install -d %buildroot%_bindir %buildroot%_datadir/firefox-mcp
install -m755 dist/index.mjs %buildroot%_datadir/firefox-mcp/
install -m644 dist/snapshot.injected.global.js %buildroot%_datadir/firefox-mcp/
ln -s %_datadir/firefox-mcp/index.mjs %buildroot%_bindir/firefox-mcp

%check
node --check %buildroot%_datadir/firefox-mcp/snapshot.injected.global.js
server=%buildroot$(readlink %buildroot%_bindir/firefox-mcp)
test "$("$server" --version)" = "%version"
"$server" > response.json <<'EOF_MCP'
{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"rpm","version":"1"}}}
EOF_MCP
node -e 'require("node:assert").strictEqual(require("./response.json").result.serverInfo.version, "%version")'

%files
%doc README.md LICENSE-MIT LICENSE-APACHE
%_bindir/firefox-mcp
%_datadir/firefox-mcp

%changelog
* Mon Dec 21 2026 Grant Makyan <karonus@altlinux.org> 0.11.2-alt1
- Initial build for ALT.
