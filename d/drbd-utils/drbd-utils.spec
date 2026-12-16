%define githash e25b7d4d17e53811c6fd57f3ae7add0b9028cced
%define gitdiff c6e62702d5e4fb2cf6b3fa27e67cb0d4b399a30b
%define _localstatedir %_var
%global optflags_lto %optflags_lto -ffat-lto-objects
# Fake unmet detection:
%filter_from_requires /^.usr.lib.lsb.init-functions/d

Name: drbd-utils
Version: 9.36.2
Release: alt1

Summary: DRBD user-land tools and scripts
License: GPLv2+
Group: System/Kernel and hardware

Url: http://www.drbd.org/
Source0: %name-%version.tar
Source1: %name-headers-%version.tar
Patch0: %name-%version-%release.patch

%define check_arches x86_64 %ix86
%ifarch %check_arches
%def_with check
%else
%def_without check
%endif


BuildRequires: docbook-style-xsl flex xsltproc
BuildRequires: gcc-c++ po4a udev libudev-devel libsystemd-devel
BuildRequires: asciidoctor resource-agents
BuildRequires: libkeyutils-devel
BuildRequires: jq
BuildRequires: rpm-build-python3
%{?!_without_check:%{?!_disable_check:BuildRequires: /proc clitest}}

Requires: linux-ha-common

Conflicts: drbd-tools drbd83-tools
Provides: %name-bash-completion = %EVR
Obsoletes: %name-bash-completion < %EVR
Obsoletes: drbd-xen <= 9.30.0
Obsoletes: drbd-rgmanager <= 9.31.0
Obsoletes: drbd-heartbeat <= 9.31.0

%description
DRBD refers to block devices designed as a building block to form high
availability (HA) clusters. This is done by mirroring a whole block device
via an assigned network. DRBD can be understood as network based raid-1.

This packages includes the DRBD administration tools.

%package pacemaker
Summary: Pacemaker resource agent for DRBD
Group: System/Kernel and hardware
Requires: %name = %version-%release
Requires: pacemaker
License: GPLv2
BuildArch: noarch

%description pacemaker
This package contains the master/slave DRBD resource agent for the
Pacemaker High Availability cluster manager.

%prep
%setup -a1
tar -xf %SOURCE1 -C drbd-headers
%autopatch -p1
(echo -e "#define GITHASH \"%githash\""; \
 echo -e "#define GITDIFF \"%gitdiff\"") > user/shared/drbd_buildtag.h
%ifarch %e2k
# lcc 1.25.15 barfs at DrbdRole.cpp:36, DrbdVolume.cpp:748
sed -i 's,-Wshadow,,' user/drbdmon/Makefile*
%endif

%build
%autoreconf
%configure \
    --with-initscripttype=both \
    --with-udev \
    --with-pacemaker \
    --with-distro=generic

# Bug in configure.ac, enabling WITH_DRBDMON anyway:
sed -i "s|WITH_DRBDMON[[:space:]]*=[[:space:]]*no|WITH_DRBDMON = yes|" \
  Makefile user/drbdmon/Makefile documentation/common/Makefile_v9_com
# Bug in compiler option:
sed -i "s|--pedantic-errors|-pedantic-errors|" user/drbdmon/Makefile

# Merged /lib and /usr/lib:
sed -i 's|)/lib/drbd/|)/usr/lib/drbd/|g' scripts/Makefile.in user/v84/Makefile.in

%make_build

%install
%makeinstall_std

rm -rf %buildroot%_mandir/ja
rm -f  %buildroot/etc/init.d/drbd	# NB: _not_ %%_initdir here
pushd scripts
%makeinstall_std
install -pDm755 drbd %buildroot%_initdir/drbd
rm -v %buildroot%_sysconfdir/init.d/drbd
rmdir -v %buildroot%_sysconfdir/init.d
popd

%post
%systemd_post drbd.service drbd-configured.target

%preun
%systemd_preun drbd.service drbd-configured.target

%check
make test

%files
%doc scripts/drbd.conf.example COPYING ChangeLog README.md scripts/fence-peer
%config(noreplace) %_sysconfdir/drbd.conf
%dir %_sysconfdir/drbd.d
%config(noreplace) %_sysconfdir/drbd.d/global_common.conf
%dir %_sysconfdir/drbd.d/fence-peer
%dir %_sysconfdir/drbd.d/fence-peer/peers
%config(noreplace) %_sysconfdir/multipath/conf.d/drbd.conf
%_initdir/drbd
%_presetdir/50-drbd.preset
%_unitdir/drbd.service
%_unitdir/drbd-graceful-disconnect.service
%_unitdir/drbd-graceful-down.service
%_unitdir/drbd-lvchange@.service
%_unitdir/drbd-promote@.service
%_unitdir/drbd-reconfigure-suspend-or-error@.service
%_unitdir/drbd-demote-or-escalate@.service
%_unitdir/drbd-services@.target
%_unitdir/drbd-wait-promotable@.service
%_unitdir/drbd@.service
%_unitdir/drbd@.target
%_unitdir/drbd-configured.target
%_tmpfilesdir/drbd.conf
%_sbindir/drbdsetup
%_sbindir/drbdadm
%_sbindir/drbdmeta
%_sbindir/drbdmon
%_sbindir/drbd-events-log-supplier
%dir /usr/lib/drbd
/usr/lib/drbd/drbdadm-*
/usr/lib/drbd/drbdsetup-*
%dir /usr/lib/drbd/scripts
/usr/lib/drbd/scripts/drbd
/usr/lib/drbd/scripts/drbd-service-shim.sh
/usr/lib/drbd/scripts/drbd-wait-promotable.sh
/usr/lib/udev/rules.d/65-drbd.rules
%exclude /usr/lib/drbd/crm-*fence-peer.sh
%exclude /usr/lib/drbd/stonith_admin-fence-peer.sh
/usr/lib/drbd/*.sh
/usr/lib/drbd/tnf-drbd-fence.py
%dir %_var/lib/drbd
%_man8dir/drbd*
%_man7dir/*
%exclude %_man7dir/ocf_linbit_drbd.*
%exclude %_man7dir/ocf_linbit_drbd-attr.*
%_man5dir/drbd*
%_datadir/bash-completion/completions/drbdadm

%files pacemaker
%dir /usr/lib/ocf/resource.d/linbit
/usr/lib/ocf/resource.d/linbit/drbd
/usr/lib/ocf/resource.d/linbit/drbd.shellfuncs.sh
/usr/lib/ocf/resource.d/linbit/drbd-attr
/usr/lib/drbd/crm-*fence-peer.sh
/usr/lib/drbd/stonith_admin-fence-peer.sh
%_man7dir/ocf_linbit_drbd.*
%_man7dir/ocf_linbit_drbd-attr.*

%changelog
* Wed Dec 16 2026 Andrew A. Vasilyev <andy@altlinux.org> 9.36.2-alt1
- 9.36.2

* Thu Nov 19 2026 Andrew A. Vasilyev <andy@altlinux.org> 9.36.0-alt1
- 9.36.0

* Wed Sep 30 2026 Andrew A. Vasilyev <andy@altlinux.org> 9.35.0-alt1
- 9.35.0

* Fri Mar 20 2026 Andrew A. Vasilyev <andy@altlinux.org> 9.34.0-alt1
- 9.34.0

* Wed Nov 05 2025 Andrew A. Vasilyev <andy@altlinux.org> 9.33.0-alt1
- 9.33.0

* Wed Aug 13 2025 Andrew A. Vasilyev <andy@altlinux.org> 9.32.0-alt1
- 9.32.0
- drop rgmanager and heartbeat support

* Thu Apr 10 2025 Andrew A. Vasilyev <andy@altlinux.org> 9.31.0-alt1
- 9.31.0
- drop xen support

* Thu Jan 23 2025 Andrew A. Vasilyev <andy@altlinux.org> 9.30.0-alt1
- 9.30.0

* Tue Oct 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 9.29.0-alt1
- 9.29.0

* Mon Jun 24 2024 Andrew A. Vasilyev <andy@altlinux.org> 9.28.0-alt1.2
- FTBFS: fix udev.d path, change /lib to /usr/lib

* Sat Jun 08 2024 Michael Shigorin <mike@altlinux.org> 9.28.0-alt1.1
- fix build on Elbrus through respecting CXXFLAGS (proposed upstream)

* Mon May 06 2024 Andrew A. Vasilyev <andy@altlinux.org> 9.28.0-alt1
- 9.28.0

* Fri Dec 22 2023 Andrew A. Vasilyev <andy@altlinux.org> 9.27.0-alt1
- 9.27.0

* Mon Oct 30 2023 Andrew A. Vasilyev <andy@altlinux.org> 9.26.0-alt1
- 9.26.0

* Wed Jul 26 2023 Andrew A. Vasilyev <andy@altlinux.org> 9.25.0-alt1
- 9.25.0

* Thu Jun 15 2023 Andrew A. Vasilyev <andy@altlinux.org> 9.24.0-alt1
- 9.24.0

* Tue Mar 14 2023 Andrew A. Vasilyev <andy@altlinux.org> 9.23.1-alt1
- 9.23.1

* Wed Jan 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 9.23.0-alt1
- 9.23.0

* Wed Sep 21 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.22.0-alt1
- 9.22.0

* Mon Jul 18 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.21.4-alt1
- 9.21.4

* Tue Jul 12 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.21.3-alt1
- 9.21.3

* Wed Jun 08 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.21.2-alt1
- 9.21.2

* Thu Apr 28 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.21.1-alt1
- 9.21.1

* Tue Apr 26 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.21.0-alt1
- 9.21.0

* Mon Jan 31 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.20.2-alt1
- 9.20.2

* Thu Jan 13 2022 Andrew A. Vasilyev <andy@altlinux.org> 9.20.0-alt1
- 9.20.0

* Fri Dec 03 2021 Egor Ignatov <egori@altlinux.org> 9.19.1-alt4
- drbd.ocf: change type name 'numeric' to 'integer'

* Mon Nov 29 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.19.1-alt3
- add Provides and Obsoletes for bash-completion package

* Mon Nov 29 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.19.1-alt2
- remove journalctl and systemctl direct requirements (closes: #41454)
- move bash completion to main package

* Mon Nov 22 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.19.1-alt1
- 9.19.1

* Mon Oct 04 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.19.0-alt1
- 9.19.0
- add %%check for x86_64 and %%ix86

* Thu Aug 05 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.18.2-alt1
- 9.18.2

* Wed Jul 21 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.18.1-alt1
- 9.18.1
- add systemd templates and ocf RA wrapper script

* Fri Jun 18 2021 Michael Shigorin <mike@altlinux.org> 9.17.0-alt1.1
- E2K: ftbfs workaround

* Thu Apr 29 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.17.0-alt1
- 9.17.0

* Fri Feb 19 2021 Andrew A. Vasilyev <andy@altlinux.org> 9.16.0-alt1
- 9.16.0

* Wed Dec 30 2020 Andrew A. Vasilyev <andy@altlinux.org> 9.15.1-alt1
- 9.15.1

* Thu May 14 2020 Andrew A. Vasilyev <andy@altlinux.org> 9.13.1-alt1
- 9.13.1

* Mon Apr 20 2020 Andrew A. Vasilyev <andy@altlinux.org> 9.12.2-alt1
- 9.12.2

* Tue Mar 24 2020 Andrew A. Vasilyev <andy@altlinux.org> 9.12.1-alt1
- 9.12.1

* Sat Mar 07 2020 Andrew A. Vasilyev <andy@altlinux.org> 9.12.0-alt1.1
- Avoid undocumented option form (for lcc on e2k actually) (mike@)
- Minor spec cleanup (mike@)

* Wed Feb 19 2020 Andrew A. Vasilyev <andy@altlinux.org> 9.12.0-alt1
- 9.12.0

* Tue Apr 04 2017 Valery Inozemtsev <shrek@altlinux.ru> 8.9.6-alt1
- 8.9.6

* Fri May 27 2016 Mikhail Efremov <sem@altlinux.org> 8.9.0-alt3
- Disable xen support.

* Tue Jan 26 2016 Lenar Shakirov <snejok@altlinux.ru> 8.9.0-alt2
- Fixed build (man page packaging)

* Mon Sep 01 2014 Lenar Shakirov <snejok@altlinux.ru> 8.9.0-alt1
- First build for ALT as separate package "drbd-utils" (based on Fedora 8.9.0-8.fc21.src)

