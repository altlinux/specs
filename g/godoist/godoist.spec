Name:    godoist
Version: 1.9.0
Release: alt1

Summary: Todoist TUI and CLI for the terminal, written in Go
License: MIT
Group:   Office

URL:     https://github.com/biomassa/godoist
VCS:     https://github.com/biomassa/godoist

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar

ExclusiveArch: %go_arches

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
godoist is a terminal program for Todoist in Go. It has a text user interface
and a command-line interface (CLI) for scripts.

%prep
%setup -a1

%build
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
%golang_prepare
%golang_build ./cmd/godoist

%install
export BUILDDIR="$PWD/.build"
export IGNORE_SOURCES=1
%golang_install

%files
%_bindir/godoist

%changelog
* Mon Nov 30 2026 Ilya Sorochan <k0tran@altlinux.org> 1.9.0-alt1
- Initial build.
