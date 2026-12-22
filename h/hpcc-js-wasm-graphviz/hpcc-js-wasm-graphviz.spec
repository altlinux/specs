%define _unpackaged_files_terminate_build 1
%define jsdir %_datadir/javascript/%name
%define graphviz_version 16.1.3
%define expat_version 2.11.0

Name: hpcc-js-wasm-graphviz
Version: 1.32.1
Release: alt1

Summary: Graphviz layout engine for JavaScript and WebAssembly
Group: Development/Other
License: Apache-2.0 AND EPL-2.0 AND MIT AND NCSA AND Apache-2.0 WITH LLVM-exception
URL: https://hpcc-systems.github.io/hpcc-js-wasm/
VCS: https://github.com/hpcc-systems/hpcc-js-wasm.git

Source0: %name-%version.tar
Source1: graphviz-%graphviz_version-git.tar.gz
Source2: expat-%expat_version.tar.gz
Source3: build-wasm-graphviz.sh
Source4: check-wasm-graphviz.mjs
Patch0: 0001-hpcc-load-source-built-graphviz.patch
Patch1: 0002-graphviz-host-text-measurement.patch

BuildArch: noarch
ExclusiveArch: x86_64 aarch64
BuildRequires: emscripten
BuildRequires: esbuild
BuildRequires: node
BuildRequires: cmake
BuildRequires: ninja-build
BuildRequires: bison
BuildRequires: flex
BuildRequires: python3

%description
Graphviz graph layout and SVG output for JavaScript applications. The
WebAssembly module is built from Graphviz and Expat sources and used by
the standalone browser and ECMAScript modules.

%prep
%setup -q -a 1 -a 2
%patch0 -p1
patch -p1 -d graphviz-%graphviz_version < %PATCH1

%build
bash %SOURCE3 %_libdir/emscripten graphviz-%graphviz_version expat-%expat_version

%install
install -Dm0644 -t %buildroot%jsdir dist/graphviz.js dist/graphviz.min.js \
    dist/graphviz.mjs
install -Dm0644 graphviz-%graphviz_version/COPYING licenses/Graphviz-COPYING
install -Dm0644 expat-%expat_version/expat/COPYING licenses/Expat-COPYING

%check
node --input-type=module < %SOURCE4
node --check dist/graphviz.js
node --check dist/graphviz.min.js

%files
%doc LICENSE packages/graphviz/CHANGELOG.md licenses
%jsdir

%changelog
* Thu Dec 10 2026 Ivan Khanas <xeno@altlinux.org> 1.32.1-alt1
- Initial build for ALT.
