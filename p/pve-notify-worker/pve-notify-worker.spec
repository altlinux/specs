%global _unpackaged_files_terminate_build 1
%define _libexecdir /usr/libexec

Name: pve-notify-worker
Summary: Proxmox VE notification queue worker
Version: 1.2.1
Release: alt1
License: AGPL-3.0-or-later
Group: System/Servers
Url: https://www.proxmox.com
Vcs: git://git.proxmox.com/git/proxmox-mail-forward.git
Source: %name-%version.tar

ExclusiveArch: x86_64 aarch64 loongarch64
BuildRequires(pre): rpm-macros-rust rpm-macros-systemd
BuildRequires: rpm-build-rust libacl-devel libuuid-devel libsystemd-devel
BuildRequires: pkgconfig(openssl) /proc

Requires(pre): pve-cluster

%description
This service processes notifications submitted by Proxmox VE and
delivers them to the configured notification targets.

%prep
%setup

%build
%rust_build --locked -p pve-notify-worker

%install
install -pD -m0755 target/release/pve-notify-worker \
    %buildroot%_libexecdir/proxmox/pve-notify-worker
install -pD -m0644 debian/pve-notify-worker.service \
    %buildroot%_unitdir/pve-notify-worker.service
install -pD -m0644 debian/pve-notify-worker.tmpfiles \
    %buildroot%_tmpfilesdir/pve-notify-worker.conf
install -d %buildroot%_presetdir
echo 'enable pve-notify-worker.service' > %buildroot%_presetdir/50-pve-notify-worker.preset

%check
%rust_test --locked -p pve-notify-worker

%post
%tmpfiles_create pve-notify-worker.conf
%post_systemd_postponed pve-notify-worker.service

%preun
%preun_systemd pve-notify-worker.service

%files
%doc debian/copyright
%_libexecdir/proxmox/pve-notify-worker
%_unitdir/pve-notify-worker.service
%_tmpfilesdir/pve-notify-worker.conf
%_presetdir/50-pve-notify-worker.preset

%changelog
* Tue Dec 15 2026 Sergey Konev <darisishe@altlinux.org> 1.2.1-alt1
- Initial ALT build of the PVE notification worker.
