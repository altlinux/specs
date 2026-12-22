%define _unpackaged_files_terminate_build 1
%define jsdir %_datadir/javascript/%name

Name: d3-graphviz
Version: 5.6.0
Release: alt1

Summary: Graphviz layout visualization and transitions for D3
License: BSD-3-Clause
Group: Development/Other
URL: https://github.com/magjac/d3-graphviz
VCS: https://github.com/magjac/d3-graphviz.git

Source0: %name-%version.tar
Source1: rollup-alt.config.mjs

BuildArch: noarch
ExclusiveArch: x86_64 aarch64
BuildRequires: node
BuildRequires: rollup
BuildRequires: esbuild
Requires: d3
Requires: hpcc-js-wasm-graphviz

%description
D3-Graphviz animates Graphviz DOT graphs in browsers. D3 and the Graphviz
WebAssembly runtime are supplied by separate system packages.

%prep
%setup -q

%build
rollup --config %SOURCE1
esbuild build/d3-graphviz.js --minify --outfile=build/d3-graphviz.min.js
esbuild build/d3-graphviz.mjs --minify --format=esm \
    --outfile=build/d3-graphviz.min.mjs

%install
install -Dm0644 -t %buildroot%jsdir build/d3-graphviz.js \
    build/d3-graphviz.min.js build/d3-graphviz.mjs \
    build/d3-graphviz.min.mjs

%check
node --check build/d3-graphviz.js
node --check build/d3-graphviz.min.js
node --check build/d3-graphviz.mjs
node --check build/d3-graphviz.min.mjs
grep -Fq '@hpcc-js/wasm' build/d3-graphviz.js
grep -Fq '../hpcc-js-wasm-graphviz/graphviz.mjs' build/d3-graphviz.mjs

%files
%doc LICENSE CHANGELOG.md
%jsdir

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 5.6.0-alt1
- Initial build for ALT.
