%define _unpackaged_files_terminate_build 1
%global import_path github.com/JuliusBrussee/caveman

Name: caveman
Version: 5.1.0
Release: alt1

Summary: Token-saving runtime for AI coding agents: proxy, engine, MCP server, memory
License: Apache-2.0
Group: Development/Tools
Url: https://github.com/JuliusBrussee/caveman
Vcs: https://github.com/JuliusBrussee/caveman

ExclusiveArch: %go_arches

Source: %name-%version.tar
Source1: %name-%version-vendor.tar
Patch: %name-%version-alt.patch

%add_findreq_skiplist %_datadir/%name/*
%add_findprov_skiplist %_datadir/%name/*

BuildRequires(pre): rpm-build-golang

%description
Caveman makes AI coding agents say less and read less while keeping code
exact. This package contains the native Go runtime: caveman-proxy,
caveman-engine, caveman-mcp, cavemem, caveman-browse, caveman-shrink.

%prep
%setup -a1
%patch -p1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export LDFLAGS="-X main.version=%version"

%golang_prepare

cd .build/src/%import_path
%golang_build \
    proxy/cmd/caveman-proxy \
    engine/cmd/caveman-engine \
    mcp/cmd/caveman-mcp \
    mem/cmd/cavemem \
    browse/cmd/caveman-browse \
    shrink/cmd/caveman-shrink

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1
%golang_install

mkdir -p %buildroot%_datadir/%name
cp -rv skills agents commands %buildroot%_datadir/%name/

%files
%doc README.md
%_bindir/caveman-proxy
%_bindir/caveman-engine
%_bindir/caveman-mcp
%_bindir/cavemem
%_bindir/caveman-browse
%_bindir/caveman-shrink

%_datadir/%name

%changelog
* Thu Dec 24 2026 Tatyana Gagina <treza@altlinux.org> 5.1.0-alt1
- Packaged for Sisyphus.
