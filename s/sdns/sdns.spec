%global _unpackaged_files_terminate_build 1
%global import_path github.com/semihalev/sdns
%def_with check

Name: sdns
Version: 1.9.3
Release: alt1
Summary: Recursive DNS resolver with DNSSEC support
License: MIT
Group: System/Servers
URL: https://sdns.dev
VCS: https://github.com/semihalev/sdns

Source: %name-%version.tar
Source1: vendor.tar
Source2: %name.service
Source3: %name.sysusers
Source4: %name.sysconfig

ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-golang
BuildRequires: rpm-build-golang

%description
SDNS is a recursive DNS resolver with DNSSEC validation and caching.
It supports DNS over TLS, HTTPS and QUIC in addition to UDP and TCP.

%prep
%setup -a1

%build
export BUILDDIR=$PWD/.gopath
export IMPORT_PATH=%import_path
export GOPATH=$BUILDDIR:%go_path
export GOFLAGS=-mod=vendor
export GOPROXY=off GOTOOLCHAIN=local
%golang_prepare
cd "$BUILDDIR/src/$IMPORT_PATH"
%golang_build .

%install
install -Dm 0755 .gopath/bin/%name %buildroot%_bindir/%name
install -Dm 0644 %SOURCE2 %buildroot%_unitdir/%name.service
install -Dm 0644 %SOURCE3 %buildroot%_sysusersdir/%name.conf
install -Dm 0600 %SOURCE4 %buildroot%_sysconfdir/sysconfig/%name
install -Dm 0644 contrib/linux/sdns.conf %buildroot%_sysconfdir/sdns.conf
install -d -m 0750 %buildroot%_localstatedir/%name

install -d %buildroot%_datadir/bash-completion/completions
.gopath/bin/%name completion bash > %buildroot%_datadir/bash-completion/completions/%name
install -d %buildroot%_datadir/zsh/site-functions
.gopath/bin/%name completion zsh > %buildroot%_datadir/zsh/site-functions/_%name
install -d %buildroot%_datadir/fish/vendor_completions.d
.gopath/bin/%name completion fish > %buildroot%_datadir/fish/vendor_completions.d/%name.fish

%check
export BUILDDIR=$PWD/.gopath
export IMPORT_PATH=%import_path
export GOPATH=$BUILDDIR:%go_path
export GOFLAGS=-mod=vendor
export GOPROXY=off GOTOOLCHAIN=local
cd "$BUILDDIR/src/$IMPORT_PATH"
%gotest ./...

%pre
%sysusers_create_package %name %SOURCE3

%post
%post_service %name

%preun
%preun_service %name

%files
%_bindir/%name
%_unitdir/%name.service
%_sysusersdir/%name.conf
%config(noreplace) %_sysconfdir/sysconfig/%name
%config(noreplace) %_sysconfdir/sdns.conf
%dir %attr(0750, _sdns, _sdns) %_localstatedir/%name
%_datadir/bash-completion/completions/%name
%_datadir/zsh/site-functions/_%name
%_datadir/fish/vendor_completions.d/%name.fish

%changelog
* Fri Dec 25 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.9.3-alt1
- Updated to version 1.9.3.
- Security fixes:
  + GHSA-jjhw-6hx6-7prr: Delegation cache matched zones by hash alone.
  + GHSA-g6mx-mcv9-g6p8: DNS rebinding reached the management API.

* Sun Dec 06 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.9.2-alt1
- Updated to version 1.9.2.

* Thu Dec 03 2026 Alexander Makeenkov <amakeenk@altlinux.org> 1.9.1-alt1
- Initial build for ALT.
