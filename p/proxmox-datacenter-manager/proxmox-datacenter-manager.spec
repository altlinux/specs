%global _unpackaged_files_terminate_build 1
%define _libexecdir /usr/libexec

Name: proxmox-datacenter-manager
Version: 1.2.1
Release: alt1
License: AGPL-3.0
Summary: Manage multiple Proxmox VE cluster and other Proxmox projects
Group: System/Servers
Url: https://github.com/proxmox/proxmox-datacenter-manager
Vcs: git://git.proxmox.com/git/proxmox-datacenter-manager.git

ExclusiveArch: x86_64 aarch64 loongarch64
Source: %name-%version.tar

# Git submodule
Source12: pwt-assets.tar

Source13: basealt_logo.png
Source14: basealt_favicon.ico
Source15: basealt_logo-128.png

# PAM config for PDM authentication
Source16: proxmox-datacenter-auth

BuildRequires(pre): rpm-macros-rust rpm-macros-systemd
BuildRequires: rpm-build-rust clang-devel rust
BuildRequires: openssl-devel
BuildRequires: git rust-wasm32-unknown-unknown-target
BuildRequires: libapt-devel gcc-c++
BuildRequires: libudev-devel libssl-devel libacl-devel libsystemd-devel libpam-devel libfuse3-devel libuuid-devel
BuildRequires: lld20.1
BuildRequires: python3-module-sphinx
BuildRequires: proxmox-widget-toolkit-dev
BuildRequires: texlive-dist
BuildRequires: fonts-ttf-google-lato
BuildRequires: fonts-ttf-open-sans
BuildRequires: fonts-ttf-dejavu
BuildRequires: libnettle-devel

Requires: proxmox-mini-journalreader
Requires: pve-xtermjs
Requires: proxmox-acme
Requires: pve-novnc
Requires: ethtool
Requires: iproute2
Requires: procps

%description
This package provides the API daemons of the Proxmox Datacenter Manager (PDM)
which allows one to add multiple Proxmox VE and Proxmox Backup Server
instances to manage them centrally.

%package client
Summary: CLI Client for the Proxmox Datacenter Manager
Group: System/Servers

%description client
This package provides the CLI client that can interface with a Proxmox
Datacenter Manager (PDM) instance.

%package ui
Summary: Web UI to for the Proxmox Datacenter Manager
Group: System/Servers
BuildRequires: esbuild
BuildRequires: grass-sass
BuildRequires: proxmox-wasm-builder
BuildRequires: fonts-font-awesome
BuildRequires: iso-codes

Requires: pve-xtermjs
Requires: fonts-font-awesome
Requires: pdm-i18n

%description ui
This package provides the web UI of the Proxmox Datacenter Manager (PDM)
which allows one to add multiple Proxmox VE and Proxmox Backup Server
remotes and to manage these remotes from a central UI.

%prep
%setup

tar -xf %SOURCE12 -C ui/pwt-assets

%build
%make_build BUILD_MODE=release
%make_build -C ui BUILD_MODE=release

%install
export BUILD_MODE=release
%makeinstall_std
%makeinstall_std -C ui

install -d %buildroot%_sysconfdir/pam.d
install -m0644 %SOURCE13 %buildroot%_datadir/javascript/%name/images/basealt_logo.png
install -m0644 %SOURCE14 %buildroot%_datadir/javascript/%name/images/favicon.ico
install -m0644 %SOURCE15 %buildroot%_datadir/javascript/%name/images/logo-128.png

install -m0644 %SOURCE16 %buildroot%_sysconfdir/pam.d/proxmox-datacenter-auth

# Cleanup
rm -f %buildroot%_unitdir/%name-banner.service
rm -f %buildroot%_unitdir/%name-daily-update.service
rm -f %buildroot%_unitdir/%name-daily-update.timer

%post
if [ -d %_sysconfdir/%name ]; then
    chown root:www-data %_sysconfdir/%name
fi
if [ -f %_sysconfdir/%name/access/token.shadow ]; then
    chown root:www-data %_sysconfdir/%name/access/token.shadow ||:
    chmod 0640 %_sysconfdir/%name/access/token.shadow ||:
fi
if [ -d %_logdir/%name/api ]; then
    chmod 0700 %_logdir/%name/api
fi
%post_systemd_postponed proxmox-datacenter-api.service proxmox-datacenter-privileged-api.service

%preun
%preun_systemd proxmox-datacenter-api.service proxmox-datacenter-privileged-api.service

%pre
%_sbindir/groupadd -r -f www-data 2>/dev/null ||:
%_sbindir/useradd -r -g www-data -M -d /var/www -c 'www-data' -s '/sbin/nologin' www-data 2>/dev/null ||:

%files
%doc debian/copyright
%_man1dir/pdmAtoB.1.*
%_man1dir/proxmox-datacenter-api.1.*
%_man1dir/proxmox-datacenter-manager-admin.1.*
%_man1dir/proxmox-datacenter-privileged-api.1.*
%_man5dir/folders.cfg.5.*
%_man5dir/remotes.cfg.5.*
%_man5dir/views.cfg.5.*
%_unitdir/proxmox-datacenter-api.service
%_unitdir/proxmox-datacenter-privileged-api.service
%dir %_systemd_dir/network/99-default.link.d
%_systemd_dir/network/99-default.link.d/pdm-mac-address-policy.conf
%_sbindir/%name-admin
%_sbindir/pdmAtoB
%_datadir/bash-completion/completions/%name-admin.bash
%_datadir/zsh/vendor-completions/_%name-admin
%_libexecdir/proxmox/*
%config(noreplace) %_sysconfdir/pam.d/proxmox-datacenter-auth

%files client
%_man1dir/proxmox-datacenter-manager-client.1.*
%_bindir/%name-client
%_datadir/bash-completion/completions/%name-client.bash
%_datadir/zsh/vendor-completions/_%name-client

%files ui
%_datadir/doc/%name
%doc debian/copyright
%_datadir/javascript/%name/

%changelog
* Thu Dec 10 2026 Alexander Burmatov <thatman@altlinux.org> 1.2.1-alt1
- new version

* Mon Nov 30 2026 Alexander Burmatov <thatman@altlinux.org> 1.1.10-alt1
- new version

* Wed Jul 22 2026 Vladislav Tsarev <tyaplyapych@altlinux.org> 1.1.7-alt1
- new version

* Mon Jul 06 2026 Vladislav Tsarev <tyaplyapych@altlinux.org> 1.1.6-alt1
- new version

* Tue Mar 10 2026 Vladislav Tsarev <tyaplyapych@altlinux.org> 1.0.2-alt1.1
- adapt package upgrade
- remove subscription/support cmds from report

* Thu Feb 12 2026 Vladislav Tsarev <tyaplyapych@altlinux.org> 1.0.2-alt1
- new version

* Wed Oct 22 2025 Ivan A. Melnikov <iv@altlinux.org> 0.9.1-alt1.1
- NMU: build on loongarch64

* Thu Oct 16 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 0.9.1-alt1
- 0.9.1
- Provide PAM config for PDM authentication
- Disable symlink follow in fchownat
- Fix FIDO2 bindings to use libc::c_char
- Replace Proxmox branding with BaseALT assets
- Update links to BaseALT in ui
- Use grass instead of rust-grass in ui/Makefile
