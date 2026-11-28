%global import_path github.com/1player/host-spawn

%define _unpackaged_files_terminate_build 1

Name: host-spawn
Version: 1.6.2
Release: alt1

Summary: Run commands on your host from inside your toolbox or flatpak sandbox
License: MIT-0
Group: Other
URL: https://github.com/1player/host-spawn
VCS: https://github.com/1player/host-spawn.git

ExclusiveArch: %go_arches

Source: %name-%version.tar
Source10: vendor.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
%summary.

Originally started as a reimplementation of flatpak-spawn --host.

%prep
%setup -a10
%autopatch -p1

%build
export GOROOT="%_libexecdir/golang"
export BUILDDIR="$PWD/.build"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

%golang_prepare
%golang_build ./

%install
export IGNORE_SOURCES=1
export GOROOT="%_libexecdir/golang"
export BUILDDIR="$PWD/.build"

%golang_install

%files
%_bindir/%name

%changelog
* Sun Nov 29 2026 Vladimir Romanov <rirusha@altlinux.org> 1.6.2-alt1
- Initial build.

