%define _unpackaged_files_terminate_build 1
%define import_path github.com/projectdiscovery/katana

Name: katana
Version: 1.9.0
Release: alt1

Summary: Next-generation crawling and spidering framework
License: MIT
Group: Security/Networking
Url: https://github.com/projectdiscovery/katana
Vcs: https://github.com/projectdiscovery/katana

ExclusiveArch: %go_arches

Source0: %name-%version.tar
Source1: vendor.tar
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang
BuildRequires: golang >= 1.24

%description
Katana is a fast, next-generation web crawling and spidering
framework developed by ProjectDiscovery. Designed for
automation, reconnaissance, and security testing, it
supports both standard and headless crawling modes.

Key Features:
- High-speed, fully configurable crawling engine.
- JavaScript parsing, DOM rendering, and endpoint
  extraction.
- Headless browser support via Chrome for deep analysis.
- Form auto-filling, scope filtering, and regex-based
  input/output control.
- Works with stdin, URL, or file input; outputs to stdout,
  file, or JSONL.
- Advanced filtering, rate-limiting, and automation-ready
  CLI.
- Can be used both as a standalone binary and Go library.

%prep
%setup -a1
%autopatch -p1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
%golang_prepare

cd $BUILDDIR/src/%import_path
%golang_build cmd/katana

%install
export BUILDDIR="$PWD/.build"
export GOPATH="$BUILDDIR:%go_path"
export IGNORE_SOURCES=1
%golang_install

%files
%doc README* LICENSE*
%_bindir/%name

%changelog
* Sat Dec 19 2026 Denis Rastyogin <gerben@altlinux.org> 1.9.0-alt1
- Updated to 1.9.0.

* Tue Aug 25 2026 Denis Rastyogin <gerben@altlinux.org> 1.7.0-alt1
- Updated to 1.7.0.

* Tue Jul 07 2026 Denis Rastyogin <gerben@altlinux.org> 1.6.1-alt1
- Updated to 1.6.1.

* Sun Mar 22 2026 Denis Rastyogin <gerben@altlinux.org> 1.5.0-alt1
- Updated to 1.5.0.

* Tue Feb 03 2026 Denis Rastyogin <gerben@altlinux.org> 1.4.0-alt1
- Updated to 1.4.0.

* Tue Sep 16 2025 Denis Sergeev <zeff@altlinux.org> 1.2.2-alt1
- 1.2.1 -> 1.2.2.

* Fri Aug 01 2025 Denis Sergeev <zeff@altlinux.org> 1.2.1-alt1
- 1.1.3 -> 1.2.1.

* Wed May 07 2025 Denis Sergeev <zeff@altlinux.org> 1.1.3-alt1
- 1.1.2 -> 1.1.3.

* Wed Mar 26 2025 Denis Sergeev <zeff@altlinux.org> 1.1.2-alt1
- Initial build for ALT Sisyphus.
