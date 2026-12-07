%global import_path github.com/git-pkgs/proxy
%global _unpackaged_files_terminate_build 1
%global upstream_commit 47d7d29ca33dc8c211e34997cf31a5c4c6f8ae4d

Name: git-pkgs-proxy
Version: 0.12.0
Release: alt1

Summary: Caching proxy for software package registries
License: GPL-3.0-or-later
Group: System/Servers
Url: https://github.com/git-pkgs/proxy
Vcs: https://github.com/git-pkgs/proxy.git

Source0: %name-%version.tar
Source1: vendor.tar
Source2: %name.service
Source3: %name.sysusers

Patch0: %name-%version-fix-tests-on-32bit.patch
Patch1: %name-%version-alt-config.patch

BuildRequires(pre): rpm-macros-systemd rpm-macros-golang
BuildRequires: golang >= 1.27.4
BuildRequires: rpm-build-golang
BuildRequires: git-core

Requires: ca-certificates
Requires: git-core
Requires: systemd
Requires(pre): shadow-utils glibc-utils

%description
git-pkgs proxy is a caching HTTP proxy for software
package registries. It supports package caching,
metadata management and vulnerability scanning.

%prep
%setup -a 1

%patch0 -p1
%patch1 -p1

%build
export GOTOOLCHAIN=local
export GOWORK=off
export GOPROXY=off
export GOSUMDB=off
export GOFLAGS="-mod=vendor -trimpath -buildvcs=false"

export BUILDDIR="$PWD/.gopath"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"
export LDFLAGS="-X main.Version=%version -X main.Commit=%upstream_commit"

%golang_prepare

pushd $BUILDDIR/src/%import_path
%gobuild -o %name ./cmd/proxy

%install
export BUILDDIR="$PWD/.gopath"

install -d -m0750 %buildroot%_sysconfdir/%name
install -d -m0750 %buildroot%_localstatedir/%name
install -d -m0750 %buildroot%_localstatedir/%name/artifacts
install -d -m0750 %buildroot%_cachedir/%name

install -Dm644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dm644 %SOURCE3 %buildroot%_sysusersdir/%name.conf
install -Dm640 config.example.yaml %buildroot%_sysconfdir/%name/config.yaml
install -Dm755 $BUILDDIR/src/%import_path/%name \
    %buildroot%_bindir/%name

%pre
if ! getent group %name >/dev/null; then
    groupadd -r %name || exit 1
fi
if ! getent passwd %name >/dev/null; then
    useradd -r -g %name -d %_localstatedir/%name -s /dev/null \
        -c "Git-Pkgs registry proxy" %name || exit 1
fi

%post
%post_systemd %name.service

%preun
%preun_systemd %name.service

%check
export GOTOOLCHAIN=local
export GOWORK=off
export GOPROXY=off
export GOSUMDB=off
export GOFLAGS="-mod=vendor -trimpath -buildvcs=false"

export BUILDDIR="$PWD/.gopath"
export IMPORT_PATH="%import_path"
export GOPATH="$BUILDDIR:%go_path"

%gotest ./...

%files
%doc LICENSE README.md docs
%_bindir/%name
%_unitdir/%name.service
%_sysusersdir/%name.conf
%dir %attr(0750,root,%name) %_sysconfdir/%name
%config(noreplace) %attr(0640,root,%name) %_sysconfdir/%name/config.yaml
%dir %attr(0750,%name,%name) %_localstatedir/%name
%dir %attr(0750,%name,%name) %_localstatedir/%name/artifacts
%dir %attr(0750,%name,%name) %_cachedir/%name

%changelog
* Fri Dec 04 2026 Aleksandr Gamzin <gamzin@altlinux.org> 0.12.0-alt1
- 0.12.0.
- Added 32-bit test compatibility fixes.
- Switched to ALT Go build macros.
- Switched to upstream example configuration.
- Added separate directory for application cache.
- Switched to dynamic linking using system toolchain.
- Hardened systemd service configuration.

* Wed Nov 11 2026 Olesya Shuster <lesyafox@altlinux.org> 0.11.0-alt1
- Initial build for ALT Linux Sisyphus.
