%define _unpackaged_files_terminate_build 1
%def_with check

Name: wireproxy-awg
Version: 1.0.18
Release: alt1

Summary: Userspace AmneziaWG client with SOCKS5 and HTTP proxy support
License: ISC
Group: System/Configuration/Other
Url: https://github.com/artem-russkikh/wireproxy-awg
Vcs: https://github.com/artem-russkikh/wireproxy-awg.git

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: %name@.service
Source3: README.ALT

BuildRequires(pre): rpm-build-golang
BuildRequires: golang >= 1.26

%description
wireproxy-awg connects to an AmneziaWG or WireGuard peer and exposes
local proxy listeners or tunnels without creating a host network interface.
Each systemd service instance uses a separate configuration file.

%prep
%setup -a1
cp -p %SOURCE3 README.ALT

%build
export GOTOOLCHAIN=local GOFLAGS=-mod=vendor
LDFLAGS="-X main.version=%version-%release"
%gobuild ./cmd/wireproxy

%install
install -Dpm755 wireproxy %buildroot%_bindir/%name
install -Dpm644 %SOURCE2 %buildroot%_unitdir/%name@.service
install -dm700 %buildroot%_sysconfdir/%name

%check
%if_with check
export GOTOOLCHAIN=local GOFLAGS=-mod=vendor
%gotest ./...
%endif

%files
%doc LICENSE README.md README.ALT
%_bindir/%name
%_unitdir/%name@.service
%dir %attr(0700,root,root) %_sysconfdir/%name

%changelog
* Mon Dec 07 2026 Egor Ignatov <egori@altlinux.org> 1.0.18-alt1
- Initial build for Sisyphus.
- Add a systemd template for configurations in /etc/wireproxy-awg/.
