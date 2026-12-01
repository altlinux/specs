%define _unpackaged_files_terminate_build 1

%global import_path github.com/lexfrei/ouroboros
%global revision 7c9201ee34a17f5696a000f9764eb211b2cf31dd

Name: ouroboros
Version: 0.8.1
Release: alt1

Summary: Kubernetes hairpin-NAT proxy and controller
License: BSD-3-Clause
Group: Other
Url: https://github.com/lexfrei/ouroboros

ExclusiveArch: %go_arches

Source0: %name-%version.tar
Source1: vendor.tar

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: golang >= 1.26.4

Requires: ca-certificates

%description
Ouroboros is a Kubernetes utility that provides a controller
and a TCP proxy for handling hairpin-NAT and PROXY protocol.

%prep
%setup -a1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export CGO_ENABLED=0
export GOFLAGS="-trimpath"
export LDFLAGS="-X main.version=%version -X main.revision=%revision"
%golang_prepare
cd "$BUILDDIR/src/%import_path"
%golang_build ./cmd/ouroboros

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1
%golang_install

%check
test "$(.build/bin/ouroboros version)" = \
    "%name %version (%revision)"

%files
%doc README.md LICENSE
%_bindir/ouroboros

%changelog
* Tue Nov 24 2026 Nikita Stavtsev <nst@altlinux.org> 0.8.1-alt1
- Initial build

