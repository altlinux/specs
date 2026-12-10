%define _unpackaged_files_terminate_build 1

Name: git-cache-proxy
Version: 0.3.1
Release: alt1

Summary: Read-only caching proxy for Git repositories
License: Apache-2.0
Group: Networking/Other
Url: https://github.com/rolandjitsu/git-cache-proxy
Vcs: https://github.com/rolandjitsu/git-cache-proxy.git

Source0: %name-%version.tar
Source1: vendor.tar
Source2: %name.service
Source3: %name.sysconfig
Source4: %name.sysusers

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires(pre): rpm-macros-systemd
BuildRequires: rpm-build-systemd
Requires: git-core ca-certificates

%description
git-cache-proxy is a read-only caching proxy for Git repositories.
It serves clone and fetch requests from local bare mirrors and refreshes
them incrementally from an upstream Git server. Push requests are refused.

%prep
%setup -q -a1
%rust_prep

%build
%rust_build --locked --bin %name

%install
%rust_install %name

install -pDm0644 %SOURCE2 %buildroot%_unitdir/%name.service
install -pDm0600 %SOURCE3 %buildroot%_sysconfdir/sysconfig/%name
install -pDm0644 %SOURCE4 %buildroot%_sysusersdir/%name.conf

install -d -m0750 %buildroot/var/cache/%name

%pre
%sysusers_create_package %name %SOURCE4

%post
%post_systemd %name.service

%preun
%preun_systemd %name.service

%files
%doc LICENSE README.md CHANGELOG.md SECURITY.md
%_bindir/%name
%_unitdir/%name.service
%_sysusersdir/%name.conf
%config(noreplace) %attr(0600,root,root) %_sysconfdir/sysconfig/%name
%attr(0750,%name,%name) %dir /var/cache/%name

%changelog
* Tue Dec 08 2026 Olesya Shuster <lesyafox@altlinux.org> 0.3.1-alt1
- New version 0.3.1.
- Refresh vendored dependencies.

* Tue Dec 01 2026 Olesya Shuster <lesyafox@altlinux.org> 0.3.0-alt1
- New version 0.3.0.

* Mon Oct 26 2026 Olesya Shuster <lesyafox@altlinux.org> 0.2.6-alt1
- Initial build for Sisyphus.
