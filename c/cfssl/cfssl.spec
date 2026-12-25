%global _unpackaged_files_terminate_build 1
%global import_path github.com/cloudflare/cfssl

Name: cfssl
Version: 1.7.2
Release: alt1

Summary: Cloudflare's PKI and TLS toolkit
License: BSD-2-Clause
Group: Security/Networking
URL: https://cfssl.org
VCS: https://github.com/cloudflare/cfssl

Source: %name-%version.tar
Source1: vendor.tar

ExclusiveArch: %go_arches

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
CFSSL is CloudFlare's PKI/TLS swiss army knife. It is both a command line
tool and an HTTP API server for signing, verifying, and bundling TLS
certificates.

CFSSL consists of:

* a set of packages useful for building custom TLS PKI tools
* the `cfssl` program, which is the canonical command line utility
  using the CFSSL packages.
* the `multirootca` program, which is a certificate authority server
  that can use multiple signing keys.
* the `mkbundle` program is used to build certificate pool bundles.
* the `cfssljson` program, which takes the JSON output from the
  `cfssl` and `multirootca` programs and writes certificates, keys,
  CSRs, and bundles to disk.

%prep
%setup -a1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export LDFLAGS="-X %import_path/cli/version.version=%version"
%golang_prepare
%golang_build \
    ./cmd/%name \
    ./cmd/%name-bundle \
    ./cmd/%name-certinfo \
    ./cmd/%name-newkey \
    ./cmd/%name-scan \
    ./cmd/%{name}json \
    ./cmd/mkbundle \
    ./cmd/multirootca

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1
%golang_install

%check
# Skip tests that can hang or require network access.
export PATH="$PWD/.build/bin:$PATH"
%gotest -p 1 \
    -skip '^(TestLdap|TestCachedCRLSet)$' \
    $(go list ./... | grep -v "/scan/crypto")

%files
%doc README.md CHANGELOG
%_bindir/%name
%_bindir/%name-bundle
%_bindir/%name-certinfo
%_bindir/%name-newkey
%_bindir/%name-scan
%_bindir/%{name}json
%_bindir/mkbundle
%_bindir/multirootca

%changelog
* Thu Dec 24 2026 Dmitry Maksimenkov <dmaks@altlinux.org> 1.7.2-alt1
- Initial build for ALT.
