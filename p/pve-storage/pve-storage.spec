%def_enable check
%define _unpackaged_files_terminate_build 1

Name: pve-storage
Summary: PVE storage management library
Version: 9.1.26
Release: alt1
License: AGPL-3.0+
Group: Development/Perl
Url: https://git.proxmox.com/
Source: %name-%version.tar
Patch: %name-%version.patch

ExclusiveArch: x86_64 aarch64 loongarch64

Provides: libpve-storage-perl = %EVR
Requires: bzip2 lzop zstd
Requires: gdisk parted hdparm
Requires: multipath-tools nvme lvm2 thin-provisioning-tools
Requires: ceph-common >= 12.2.1 ceph-fuse rbd-nbd
Requires: cifs-utils samba-client
Requires: cstream
Requires: zfs-utils
Requires: nfs-clients nfs-utils
Requires: /usr/bin/iscsi-ls open-iscsi
Requires: proxmox-backup-client >= 2.1.10 proxmox-backup-file-restore
Requires: smartmontools
Requires: pve-esxi-import-tools >= 0.6.0
Requires: pve-cluster >= 9.1.14 libpve-cluster-perl >= 9.1.14
Requires: pve-common >= 9.2.14
Requires: skopeo

Conflicts: pve-container < 6.1.22
Conflicts: pve-manager < 9.2.38
# Todo: 9.2.10
Conflicts: pve-qemu-server < 9.2.17

BuildRequires: librados2-perl pve-common >= 9.2.14 pve-cluster >= 9.1.14 libpve-cluster-perl >= 9.1.14
BuildRequires: pve-doc-generator >= 5.3.3 pve-access-control >= 8.1.2 pve-apiclient xmlto
BuildRequires: perl(File/chdir.pm) perl(Net/DBus.pm) perl(POSIX/strptime.pm)
BuildRequires: perl(PVE/DataCenterConfig.pm)
BuildRequires: perl(XML/LibXML.pm)
%if_enabled check
BuildRequires: /proc open-iscsi perl(Test/More.pm) perl(Test/MockModule.pm)
%endif

%define __spec_autodep_custom_pre export PERL5OPT='-I%buildroot%perl_vendor_privlib -MPVE::Storage'; export TZ=UTC
%set_perl_req_method relaxed

%description
This package contains the storage management library used by PVE

%prep
%setup
%patch -p1

%install
pushd src
%makeinstall_std

mkdir -p %buildroot%_sysconfdir/modules-load.d
cat << __EOF__ > %buildroot%_sysconfdir/modules-load.d/pve-storage.conf
rbd
__EOF__

%check
%if_enabled check
%make -C src/test test_iscsi test_multipath test_san_taint test_nvmeof
%endif

%files
%doc debian/copyright
%config(noreplace) %_sysconfdir/modules-load.d/pve-storage.conf
%_sbindir/pvesm
%_udevrulesdir/*.rules
%_prefix/libexec/ceph-rbdnamer-pve
%perl_vendor_privlib/PVE/*
%_datadir/bash-completion/completions/*
%_datadir/zsh/vendor-completions/*
%_man1dir/pvesm.1*

%changelog
* Tue Dec 15 2026 Sergey Konev <darisishe@altlinux.org> 9.1.26-alt1
- 9.1.26.
- Use ALT utility paths and the nvme package for SAN storage.
- Check iSCSI, multipath and NVMe support during the build.

* Thu Nov 26 2026 Sergey Konev <darisishe@altlinux.org> 9.1.15-alt2
- Reverted kernel CephFS AES client and RBD AES256K workarounds.

* Wed Nov 11 2026 Alexey Shabalin <shaba@altlinux.org> 9.1.15-alt1
- 9.1.15.
- Created filesystem-scoped AES clients for managed kernel CephFS.
- Used rbd-nbd for AES256K RBD mappings on older kernels.

* Thu Nov 05 2026 Alexey Shabalin <shaba@altlinux.org> 9.1.13-alt1
- 9.1.13
- vitastor: detect vitastor OSD partitions in disk list (parttype e7009fac)

* Wed Nov 04 2026 Sergey Konev <darisishe@altlinux.org> 9.1.9-alt1
- 9.1.9 (Closes: 61334)

* Thu Aug 13 2026 Sergey Konev <darisishe@altlinux.org> 9.1.6-alt2
- zfspool: pass 'zfs send -U' only if zfs supports it (Closes: 60145)

* Tue Jun 09 2026 Sergey Konev <darisishe@altlinux.org> 9.1.6-alt1
- 9.1.6

* Tue Feb 10 2026 Sergey Konev <darisishe@altlinux.org> 9.1.0-alt2
- Use OVA file itself as path to diskimage (Closes: 54360)

* Thu Jan 22 2026 Sergey Konev <darisishe@altlinux.org> 9.1.0-alt1
- 9.1.0

* Wed Aug 13 2025 Sergey Konev <darisishe@altlinux.org> 9.0.13-alt1
- 9.0.13

* Fri Jul 11 2025 Ivan A. Melnikov <iv@altlinux.org> 8.3.6-alt2
- NMU: build on loongarch64

* Tue Apr 15 2025 Konstantin Kozoriz <kozorizki@altlinux.org> 8.3.6-alt1
- 8.3.6 

* Tue Feb 11 2025 Alexey Shabalin <shaba@altlinux.org> 8.3.3-alt1
- 8.3.3

* Mon Dec 16 2024 Sergey Konev <darisishe@altlinux.org> 8.3.2-alt1
- 8.3.2
- unbootstrap

* Mon Dec 16 2024 Sergey Konev <darisishe@altlinux.org> 8.3.2-alt0.1
- 8.3.2
- bootstrap

* Thu Nov 28 2024 Alexey Shabalin <shaba@altlinux.org> 8.2.9-alt1
- 8.2.9

* Wed Oct 16 2024 Alexey Shabalin <shaba@altlinux.org> 8.2.5-alt1
- 8.2.5

* Thu Aug 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.2.3-alt1
- 8.2.3

* Wed Jul 10 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.5-alt2
- fix udev rules path

* Tue Apr 16 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.5-alt1
- 8.1.5

* Fri Mar 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.4-alt1
- 8.1.4

* Wed Mar 13 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.1.0-alt1
- 8.1.0

* Wed Feb 28 2024 Andrew A. Vasilyev <andy@altlinux.org> 8.0.5-alt1
- 8.0.5

* Mon Feb 05 2024 Andrew A. Vasilyev <andy@altlinux.org> 7.4.3-alt1
- 7.4-3

* Thu May 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.2-alt2
- add copyright file

* Fri Mar 24 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.4.2-alt1
- 7.4-2

* Fri Mar 10 2023 Andrew A. Vasilyev <andy@altlinux.org> 7.3.2-alt1
- 7.3-2

* Wed Nov 23 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.12-alt1
- 7.2-12

* Tue Oct 18 2022 Alexey Shabalin <shaba@altlinux.org> 7.2.10-alt2
- add ceph requires

* Mon Oct 03 2022 Alexey Shabalin <shaba@altlinux.org> 7.2.10-alt1
- 7.2-10

* Wed Jul 06 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.5-alt1
- 7.2-5

* Thu May 05 2022 Andrew A. Vasilyev <andy@altlinux.org> 7.2.2-alt1
- 7.2-2

* Mon Mar 07 2022 Alexey Shabalin <shaba@altlinux.org> 7.1.1-alt1
- 7.1-1
- update requires

* Thu Sep 23 2021 Valery Inozemtsev <shrek@altlinux.ru> 7.0.10-alt1
- 7.0-10

* Wed Jul 28 2021 Valery Inozemtsev <shrek@altlinux.ru> 7.0.9-alt1
- 7.0-9

* Mon Dec 07 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.3.3-alt1
- 6.3-3

* Mon Nov 30 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.3.1-alt1
- 6.3-1

* Tue Jul 14 2020 Valery Inozemtsev <shrek@altlinux.ru> 6.1.7-alt1
- 6.1-7

* Thu Jun 04 2020 Andrew A. Vasilyev <andy@altlinux.org> 6.0.9-alt2
- add Linstor plugin support for DRBD

* Tue Nov 26 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.9-alt1
- 6.0-9

* Wed Sep 18 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.8-alt1
- 6.0-8

* Mon Aug 26 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.7-alt1
- 6.0-7

* Tue Jul 30 2019 Valery Inozemtsev <shrek@altlinux.ru> 6.0.6-alt1
- 6.0-6

* Mon May 20 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.0.43-alt1
- 5.0-43

* Wed Jan 16 2019 Valery Inozemtsev <shrek@altlinux.ru> 5.0.36-alt1
- 5.0-36

* Thu Dec 06 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.0.33-alt1
- 5.0-33

* Mon Nov 19 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.0.31-alt1
- 5.0-31

* Thu Sep 27 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.0.23-alt2
- fixed parse RBD size format

* Wed Jul 18 2018 Valery Inozemtsev <shrek@altlinux.ru> 5.0.23-alt1
- 5.0-23

* Tue Dec 12 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.17-alt1
- 5.0-17

* Mon Oct 23 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.16-alt1
- 5.0-16

* Tue Oct 10 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.15-alt1
- 5.0-15

* Mon Sep 25 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.14-alt0.M80C.1
- backport to c8 branch

* Wed Sep 06 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.14-alt1
- 5.0-14

* Thu Jul 13 2017 Valery Inozemtsev <shrek@altlinux.ru> 5.0.12-alt1
- 5.0-12

* Wed Jul 12 2017 Valery Inozemtsev <shrek@altlinux.ru> 4.0.70-alt2
- update requires

* Mon Dec 05 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.70-alt1
- 4.0-70

* Wed Nov 23 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.68-alt1
- 4.0-68

* Fri Oct 21 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.67-alt1
- 4.0-67

* Thu Oct 13 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.66-alt2
- added requires zfs-utils

* Sun Oct 09 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.66-alt1
- 4.0-66

* Mon Oct 03 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.63-alt1
- 4.0-63

* Fri Sep 16 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.61-alt1
- 4.0-61

* Mon Aug 22 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.57-alt1
- 4.0-57

* Sun Jun 26 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.55-alt1
- 4.0-55

* Wed Jun 15 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.54-alt1
- 4.0-54

* Wed Jun 08 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.52-alt1
- 4.0-52

* Wed Jun 01 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.50-alt1
- 4.0-50

* Mon Feb 08 2016 Valery Inozemtsev <shrek@altlinux.ru> 4.0.40-alt1
- 4.0-40

* Thu Dec 03 2015 Valery Inozemtsev <shrek@altlinux.ru> 4.0.35-alt1
- initial release

