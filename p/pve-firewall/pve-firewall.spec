%global _unpackaged_files_terminate_build 1

Name: pve-firewall
Summary: Proxmox VE Firewall
Version: 6.0.9
Release: alt1
License: AGPL-3.0+
Group: System/Servers
Url: https://www.proxmox.com
Vcs: git://git.proxmox.com/git/pve-firewall.git
Source: %name-%version.tar

ExclusiveArch: x86_64 aarch64 loongarch64

# from debian/control
#Conflicts: ulogd

Requires: ebtables ipset iptables iptables-ipv6 iptables-nft iproute2
Requires: proxmox-firewall-data >= 0.1
Requires: pve-network >= 1.6.8

BuildRequires(pre): rpm-macros-systemd
BuildRequires: pve-access-control libpve-cluster-perl pve-common pve-cluster pve-doc-generator pve-network >= 1.6.8
BuildRequires: proxmox-firewall-data >= 0.1
BuildRequires: pkgconfig(libnetfilter_log) pkgconfig(libnetfilter_conntrack) pkgconfig(glib-2.0)
BuildRequires: perl(IO/Zlib.pm)

%description
%summary.
This package contains the Proxmox VE Firewall.

%prep
%setup

%build
%make_build -C src

%install
%makeinstall_std -C src
mkdir -p %buildroot{%_unitdir,%_logrotatedir,%_tmpfilesdir,%_modulesloaddir,%_localstatedir/%name}

install -m0644 debian/*.service %buildroot%_unitdir/
install -m0644 debian/pve-firewall.logrotate %buildroot%_logrotatedir/%name

cat << __EOF__ > %buildroot%_tmpfilesdir/%name.conf
f /var/lock/pvefw-logger.lck 0644 root root
__EOF__

cat << __EOF__ > %buildroot%_modulesloaddir/%name.conf
br_netfilter
__EOF__

%post
#%%post_service pve-firewall
%post_systemd_postponed pvefw-logger

%preun
#%%preun_service pve-firewall
%preun_systemd pvefw-logger

%files
%doc debian/copyright
%_tmpfilesdir/%name.conf
%_datadir/bash-completion/completions/*
%_datadir/zsh/vendor-completions/*
%_logrotatedir/%name
%_sysctldir/%name.conf
%_modulesloaddir/pve-firewall.conf
%_unitdir/*
%_sbindir/*
%perl_vendor_privlib/PVE/*.pm
%perl_vendor_privlib/PVE/API2/Firewall
%perl_vendor_privlib/PVE/Firewall
%perl_vendor_privlib/PVE/Service/*.pm
%_localstatedir/%name
%_man8dir/*

%changelog
* Tue Dec 15 2026 Sergey Konev <darisishe@altlinux.org> 6.0.9-alt1
- 6.0.9.
- Include upstream support for nomatch entries on current kernels.

* Tue Nov 10 2026 Sergey Konev <darisishe@altlinux.org> 6.0.7-alt1
- 6.0.7
- Require firewall name databases.

* Thu Sep 03 2026 Sergey Konev <darisishe@altlinux.org> 6.0.5-alt4
- Use nftables-compatible ebtables tools (Closes: 60373)

* Sun Aug 30 2026 Sergey Konev <darisishe@altlinux.org> 6.0.5-alt3
- Include ipset bucketsize in generated rules (Closes: 60162)

* Wed Aug 19 2026 Sergey Konev <darisishe@altlinux.org> 6.0.5-alt2
- Handle unquoted PVESIG comments (Closes: 60162)
- Simulator: handle disabled firewall (Closes: 60163)

* Wed Jul 22 2026 Sergey Konev <darisishe@altlinux.org> 6.0.5-alt1
- pve-firewall.service: remove obsolete update-alternatives calls (Closes: 57025)

* Thu Jan 22 2026 Sergey Konev <darisishe@altlinux.org> 6.0.4-alt1
- 6.0.4

* Tue Aug 19 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 6.0.3-alt1
- 6.0.3

* Fri Jul 11 2025 Ivan A. Melnikov <iv@altlinux.org> 5.1.1-alt2
- NMU: bootstrap on loongarch64

* Mon Apr 14 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 5.1.1-alt1
- 5.1.1 

* Thu Nov 28 2024 Alexey Shabalin <shaba@altlinux.org> 5.1.0-alt1
- 5.1.0

* Thu Aug 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 5.0.7-alt1
- 5.0.7

* Mon Jun 24 2024 Andrew A. Vasilyev <andy@altlinux.org> 5.0.3-alt1.1
- FTBFS: fix sysctl.d path

* Thu Feb 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 5.0.3-alt1
- 5.0.3

* Mon Feb 05 2024 Andrew A. Vasilyev <andy@altlinux.org> 4.3.5-alt1
- 4.3-5

* Thu May 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 4.3.2-alt1
- 4.3-2
- add copyright file

* Wed May 03 2023 Andrew A. Vasilyev <andy@altlinux.org> 4.3.1-alt2
- use %%preun_systemd/%%post_systemd_postponed

* Mon Mar 20 2023 Andrew A. Vasilyev <andy@altlinux.org> 4.3.1-alt1
- 4.3-1

* Tue Feb 28 2023 Andrew A. Vasilyev <andy@altlinux.org> 4.2.6-alt3
- ipset: support old 5.10 kernel too, no bucketsize

* Mon Oct 24 2022 Alexey Shabalin <shaba@altlinux.org> 4.2.6-alt2
- delete conflicts with ulogd

* Mon Oct 03 2022 Alexey Shabalin <shaba@altlinux.org> 4.2.6-alt1
- 4.2-6

* Wed Mar 09 2022 Alexey Shabalin <shaba@altlinux.org> 4.2.5-alt1
- 4.2-5
- build as separate package
