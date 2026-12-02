%define upstream_commit 15789d40bb47556b05c2e142c3923d5290c3544f

Name: git-pkgs-proxy
Version: 0.11.0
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
Source4: %name.yaml

BuildRequires(pre): rpm-macros-systemd
BuildRequires: golang >= 1.26.7
BuildRequires: rpm-build-golang
BuildRequires: git-core

Requires: ca-certificates
Requires: git-core
Requires: systemd
Requires(pre): shadow-utils glibc-utils

ExclusiveArch: x86_64 aarch64

%description
git-pkgs proxy is a caching HTTP proxy for software
package registries. It supports package caching,
metadata management and vulnerability scanning.

%prep
%setup -q -a1

%build
export CGO_ENABLED=0
export GOTOOLCHAIN=local
export GOWORK=off
export GOPROXY=off
export GOSUMDB=off
export GOFLAGS="-mod=vendor -trimpath -buildvcs=false"

go build -v \
    -ldflags="-X main.Version=%version -X main.Commit=%upstream_commit" \
    -o %name ./cmd/proxy

%install
install -Dm755 %name %buildroot%_bindir/%name
install -Dm644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dm644 %SOURCE3 %buildroot%_sysusersdir/%name.conf
install -Dm640 %SOURCE4 %buildroot%_sysconfdir/%name/config.yaml
install -d -m750 %buildroot/var/lib/%name

%pre
if ! getent group %name >/dev/null; then
    groupadd -r %name || exit 1
fi
if ! getent passwd %name >/dev/null; then
    useradd -r -g %name -d /var/lib/%name -s /dev/null \
        -c "Git-Pkgs registry proxy" %name || exit 1
fi

%post
%post_systemd %name.service

%preun
%preun_systemd %name.service

%files
%doc LICENSE README.md docs config.example.yaml
%_bindir/%name
%_unitdir/%name.service
%_sysusersdir/%name.conf
%dir %attr(0750,root,%name) %_sysconfdir/%name
%config(noreplace) %attr(0640,root,%name) %_sysconfdir/%name/config.yaml
%dir %attr(0750,%name,%name) /var/lib/%name

%changelog
* Wed Nov 11 2026 Olesya Shuster <lesyafox@altlinux.org> 0.11.0-alt1
- Initial build for ALT Linux Sisyphus.
