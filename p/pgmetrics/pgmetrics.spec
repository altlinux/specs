%global import_path github.com/rapidloop/pgmetrics

Name:    pgmetrics
Version: 1.20.0
Release: alt2

Summary: pgmetrics collects and displays various information and statistics
License: Apache-2.0
Group:   Databases
URL:     https://github.com/rapidloop/pgmetrics

BuildRequires(pre): rpm-build-golang
BuildRequires: golang /proc
ExclusiveArch: %go_arches

Source: %name-%version.tar
Patch0: %name-%version-alt.patch

%description
pgmetrics collects and displays various information and statistics from a
running PostgreSQL server to aid in troubleshooting, monitoring and automation.

%prep
%setup
%patch0 -p1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export GOFLAGS="-mod=vendor"

%golang_prepare

export LDFLAGS="-X main.version=%version"

cd .build/src/%import_path
%golang_build ./cmd/pgmetrics

%install
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export IGNORE_SOURCES=1
%golang_install ./cmd/pgmetrics

%files
%doc LICENSE README.md
%_bindir/*

%changelog
* Tue Dec 29 2026 Alexei Takaseev <taf@altlinux.org> 1.20.0-alt2
- Fix show version with -V

* Mon Dec 21 2026 Alexei Takaseev <taf@altlinux.org> 1.20.0-alt1
- Initial build for Sisyphus.
