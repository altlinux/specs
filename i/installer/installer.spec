Name: installer
Version: 1.16.43
Release: alt1

Summary: Installer common parts
License: GPL-2.0-or-later
Group: System/Configuration/Other

URL: http://www.altlinux.org/Installer
Source: %name-%version.tar

BuildRequires: glibc-devel-static
BuildRequires: libatomic-devel-static

%description
This package contains common installer parts.

%package common-functions
Summary: Installer shell function libraries
Group: System/Configuration/Other
BuildArch: noarch

%description common-functions
This package contains the install2 shell function libraries. Besides the
installer stage2 itself, they are used by the tools which apply installer
features to an already installed system, where the whole stage2 is neither
present nor needed.

%package common-scripts
Summary: Installer common scripts
Group: System/Configuration/Other
Requires: installer-common-functions = %EVR

%description common-scripts
This package contains common installer scripts.

%package common-base-stage2
Summary: Installer common stage2 without dependency on Xorg
Group: System/Configuration/Other
Requires: installer-common-scripts = %EVR

# filter out unnecessary dependency
%filter_from_requires /^alterator-wizardface-usermode/d

# because of replace /var/run/alteratord -> /run/alteratord
Requires: alterator >= 5.4.3
# installer-preinstall.desktop
Requires: alterator-preinstall >= 0.9-alt1
# scripts/install2
Requires: alterator-wizardface
Requires: glibc-locales
Requires: installer-scripts-remount-stage2 >= 0.6.8
# scripts/postinstall
Requires: eject
# initinstall.d/10-vt.sh
Requires: bash console-vt-tools
# initinstall.d/25-setup-dhcp.sh
Requires: alterator-hw-functions >= 0.7.8-alt1

# needed for lvm binary, see 11-remount.sh
Requires: libdevmapper-event

Requires: hostinfo iproute2

Conflicts: alterator-pkg < 1.2-alt1
Conflicts: alterator-sysconfig < 0.6-alt1
Conflicts: alterator-datetime < 4.3.0-alt1

Provides: installer-feature-autohostname
Obsoletes: installer-feature-autohostname
Provides: installer-feature-autohostname-stage2
Obsoletes: installer-feature-autohostname-stage2

Provides: installer-feature-cmdline-parameters-stage2
Obsoletes: installer-feature-cmdline-parameters-stage2

Provides: installer-feature-services
Obsoletes: installer-feature-services

Provides: installer-feature-copy-udev-rules-stage3
Obsoletes: installer-feature-copy-udev-rules-stage3

Provides: installer-feature-systemd
Obsoletes: installer-feature-systemd

Provides: installer-feature-setup-network-stage2
Obsoletes: installer-feature-setup-network-stage2

Provides: installer-feature-setup-bootloader-stage2
Obsoletes: installer-feature-setup-bootloader-stage2

%description common-base-stage2
This package contains common installer stage2 files without dependency on Xorg.

%package common-stage2
Summary: Installer common stage2 with dependency on Xorg
Group: System/Configuration/Other
Provides: %name-stage2 = %version-%release
Provides: %name-common-x11-stage2 = %EVR
Obsoletes: %name-stage2 < %version-%release
Requires: installer-common-base-stage2 = %EVR
Requires: alterator-backend-x11 >= 0.21-alt2
Requires: xinit
Requires: xinitrc
Requires: xorg-server
Requires: xorg-drv-video
Requires: xorg-xvfb
Requires: x11vnc

%description common-stage2
This package contains common installer stage2 files with dependency on Xorg.

%package common-wayland-stage2
Summary: Wayland support on installer
Group: System/Configuration/Other
BuildArch: noarch
Requires: %name-common-base-stage2 = %EVR
Requires: cage
Requires: wayvnc
# to run alterator-browser-qt in native wayland mode
Requires: qt6-wayland

%description common-wayland-stage2
This package contains common installer stage2 files with dependency on  Wayland.
Also this package add VNC support to Wayland via wayvnc.

%package common-stage3
Summary: Installer common stage3
Group: System/Configuration/Other
BuildArch: noarch
Provides: %name-stage3 = %version-%release
Obsoletes: %name-stage3 < %version-%release
Requires: alterator-notes

Provides: installer-feature-eth-by-mac-stage3
Obsoletes: installer-feature-eth-by-mac-stage3

Provides: installer-feature-setup-network-stage3
Obsoletes: installer-feature-setup-network-stage3
Requires: alterator-net-eth chkconfig etcnet

%description common-stage3
This package contains common installer stage3 files and dependencies.

%package common-desktop
Summary: Installer files for run on Desktop
Group: System/Configuration/Other
BuildArch: noarch
Requires: installer-common-base-stage2 = %EVR
Requires: icon-theme-hicolor
Requires: polkit
Requires: installer-alterator-livecd-stage2
Conflicts: livecd-install

%description common-desktop
This package contains installer files for run on Desktop.

%prep
%setup

%build
%make_build

%install
%makeinstall

# install systemd units
pushd systemd
mkdir -p %buildroot/%_unitdir/install2.target.wants
install -m644 install2.target %buildroot/%_unitdir/install2.target
install -m644 install2.service %buildroot/%_unitdir/install2.service
ln -s %_unitdir/install2.service \
	%buildroot/%_unitdir/install2.target.wants/install2.service
popd

touch %buildroot%_datadir/installer-livecd-steps

%files common-functions
%_sbindir/install2-action-functions
%_sbindir/install2-init-functions
%_sbindir/install2-sh-functions

%files common-scripts
%dir %_datadir/install2
%_datadir/install2/initinstall.d
%_datadir/install2/preinstall.d
%_datadir/install2/postinstall.d
%exclude %_datadir/install2/preinstall.d/30-setup-network.sh
%exclude %_datadir/install2/preinstall.d/31-enable-networkmanager.sh

%files common-base-stage2
%_datadir/install2/steps/
%ghost %_datadir/install2/variables
%_prefix/libexec/install2
%_prefix/lib/systemd/system/install2.service
%_unitdir/install2.target
%dir %_unitdir/install2.target.wants
%_unitdir/install2.target.wants/install2.service
%exclude %_datadir/install2/livecd-fininstall.d/

%files common-stage2
%files common-wayland-stage2

%files common-stage3
%_datadir/install2/preinstall.d/30-setup-network.sh
%_datadir/install2/preinstall.d/31-enable-networkmanager.sh

%files common-desktop
%_sysconfdir/profile.d/zdg-user-dirs-install.sh
%_bindir/install2-desktop
%_desktopdir/install2.desktop
%_iconsdir/hicolor/*/apps/alterator-install.*
%dir %_datadir/install2/livecd-fininstall.d/
%ghost %_datadir/installer-livecd-steps

%changelog
* Wed Dec 30 2026 Anton Midyukov <antohami@altlinux.org> 1.16.43-alt1
- install2-desktop: remove exec before privilege escalation commands.

* Sun Dec 20 2026 Anton Midyukov <antohami@altlinux.org> 1.16.42-alt1
- install2-desktop.sh: Try run0 first, falling back to pkexec.

* Tue Dec 15 2026 Pavel Mitrofanov <cobalt@altlinux.org> 1.16.41-alt1
- install2.desktop: Use alterator-install icon.
- Add alterator-install icon.

* Wed Dec 09 2026 Dmitry Terekhin <jqt4@altlinux.org> 1.16.40-alt1
- install2.service: add systemd-udev-settle.service to Wants

* Wed Nov 11 2026 Anton Midyukov <antohami@altlinux.org> 1.16.39-alt3
- Add build dependency on libatomic-devel-static (Fix FTBFS).

* Sun Nov 08 2026 Anton Midyukov <antohami@altlinux.org> 1.16.39-alt2
- Split the install2 shell scripts (initinstall, preinstall, postinstall) into
  installer-common-sripts (Closes: 61348).

* Wed Oct 14 2026 Mikhail Efremov <sem@altlinux.org> 1.16.39-alt1
- install2-sh-functions: Don't fail if $datadir/variables is absent.
- install2-sh-functions: Add rootfs method support.

* Mon Jul 13 2026 Ajrat Makhmutov <rauty@altlinux.org> 1.16.38-alt1
- Split the install2 shell functions into installer-common-functions.
- Allow install2 functions to work with the running root as destination.

* Tue Jul 07 2026 Anton Midyukov <antohami@altlinux.org> 1.16.37-alt1
- install2: Always use software rendering when running on Wayland.

* Sat Jun 20 2026 Anton Midyukov <antohami@altlinux.org> 1.16.36-alt1
- install2: don' use option "-m last" in cage.
- install: fix debug shell with systemd 257.

* Mon Apr 06 2026 Anton Midyukov <antohami@altlinux.org> 1.16.35-alt1
- install: use last monitor on wayland.

* Sat Dec 20 2025 Fedor Moseichuck <phobos@altlinux.org> 1.16.34-alt1
- steps/pkg-radiogroups: fix X-Alterator-Help file parameter

* Fri Dec 19 2025 Anton Midyukov <antohami@altlinux.org> 1.16.33-alt1
- install2: fix xinit args.

* Sat Dec 13 2025 Anton Midyukov <antohami@altlinux.org> 1.16.32-alt1
- Add Wayland support (thx romenskiy@).
- Add VNC of Wayland support (thx romenskiy@).
- New subpackage installer-common-wayland-stage2, installer-common-base-stage2.
- installer-common-stage2 provide installer-common-x11-stage2.
- install2: start alteratord again when Wayland or Xorg is running.

* Tue Dec 02 2025 Anton Midyukov <antohami@altlinux.org> 1.16.31-alt1
- postinstall.d/00-remove-installer-pkgs.sh: fix for alterator-kopidel

* Thu Nov 13 2025 Fedor Moseichuck <phobos@altlinux.org> 1.16.30-alt1
- steps: add pkg-radiogroups

* Thu Nov 06 2025 Dmitry Terekhin <jqt4@altlinux.org> 1.16.29-alt1
- 45-mdadm.sh: create mdadm.conf if RAID is created (Closes: 56699)

* Wed Sep 24 2025 Ajrat Makhmutov <rauty@altlinux.org> 1.16.28-alt1
- steps: add sysconfig-proxy

* Tue Sep 23 2025 Anton Midyukov <antohami@altlinux.org> 1.16.27-alt1
- 30-setup-network.sh, 31-enable-networkmanager.sh: fix conditions
- 30-setup-network.sh: simplify conditions

* Mon Sep 22 2025 Anton Midyukov <antohami@altlinux.org> 1.16.26-alt1
- 30-setup-network.sh: create configs for all eth interfaces

* Thu Sep 11 2025 Oleg Solovyov <mcpain@altlinux.org> 1.16.25-alt1
- 08-crypttab.sh: remove duplicates (Closes: #55172) 

* Mon Aug 11 2025 Anton Midyukov <antohami@altlinux.org> 1.16.24-alt1
- 40-autohostname.sh: skip if HOSTNAME already set

* Thu Jul 03 2025 Mikhail Efremov <sem@altlinux.org> 1.16.23-alt1
- common-desktop: Add livecd-fininstall.d hooks support.
- preinstall hooks: Use alterator-hw-functions.

* Mon Jun 30 2025 Anton Midyukov <antohami@altlinux.org> 1.16.22-alt1
- install2: fix exit, when installer closed
- install2: do not restart xinit, if alterator-wizard was launched
- initinstall.d: setup network when systemd, but network subsystem is not set

* Mon Jun 16 2025 Dmitry Terekhin <jqt4@altlinux.org> 1.16.21-alt1
- final-notes.desktop: fix value of Icon field

* Sun May 25 2025 Anton Midyukov <antohami@altlinux.org> 1.16.20-alt1
- preinstall.d/30-setup-network.sh: major refactoring
  + filter wireless interfaces
  + do not reconfigure existing config interfaces
  + configure only one network interface statically under the following
    conditions: this is the same interface that was configured statically
    in stage1, the directory from stage1 was copied
  + static interface settings are transferred by copying from the stage1
    interface
  + do not use alterator-net-eth to configure static interface
- initinstall.d, preinstall.d: save|restore /etc/apt before|after during
  install
- install2: create and remove destdir before and after installation
- install2-desktop.sh: small improvements

* Fri Apr 18 2025 Dmitry Terekhin <jqt4@altlinux.org> 1.16.19-alt1
- steps: add final-notes.desktop

* Thu Apr 03 2025 Anton Midyukov <antohami@altlinux.org> 1.16.18-alt1
- install2-desktop.sh: do not use $XDG_RUNTIME_DIR
- use two additional steps in install2-desktop (Closes: 53674)
- replace 86-all-groups from postinstall.d to preinstall.d
- postinstall.d/10-increase-raid-limit.sh: fix shebang
- preinstall.d/90-setup-bootloader.sh: fix script
- common-desktop: copy install2.desktop to $XDG_DESKTOP_DIR for first user
- postinstall.d/65-setup-services.sh: use variable $datadir
- postinstall.d/66-setup-mdmon.sh: use exec_chroot function
- steps: add livecd-start.desktop, livecd-finish.desktop
- convert License tag to SPDX-format

* Sat Mar 29 2025 Anton Midyukov <antohami@altlinux.org> 1.16.17-alt1
- install2-sh-functions: source /run/stage1/vars

* Wed Mar 26 2025 Anton Midyukov <antohami@altlinux.org> 1.16.16-alt1
- 31-enable-networkmanager.sh: setup wired connections as
  NetworkManager(etcnet)

* Sat Mar 22 2025 Anton Midyukov <antohami@altlinux.org> 1.16.15-alt1
- initinstall: fix repeat run 3x-* scripts

* Thu Mar 20 2025 Anton Midyukov <antohami@altlinux.org> 1.16.14-alt1
- install2.service: add altlinux-resolv.path to Wants

* Fri Mar 14 2025 Anton Midyukov <antohami@altlinux.org> 1.16.13-alt1
- Run service x11presetdrv, if it is present (Closes: 53448)

* Mon Mar 10 2025 Anton Midyukov <antohami@altlinux.org> 1.16.12-alt1
- install2-init-functions: fix stop_splash for run systemd-vconsole-setup
- install2-init-functions: run setsyfont as fallback in stop_splash

* Fri Mar 07 2025 Anton Midyukov <antohami@altlinux.org> 1.16.11-alt1
- install2-init-functions: run systemd-vconsole-setup after plymouth quit
- systemd/install2.service: StandardError=tty
- install2: Fix out to stderr in instdebug (case INSTALL2_INIT is not set)

* Thu Feb 27 2025 Anton Midyukov <antohami@altlinux.org> 1.16.10-alt1
- preinstall.d/05-initrd-fsck.sh: Bypass for multipath (thanks jqt4@)

* Wed Feb 26 2025 Anton Midyukov <antohami@altlinux.org> 1.16.9-alt1
- install2: stop_splash before all cases of interactivity (Closes: 53223)
- install2: open tty2, tty3 after stop_splash

* Wed Feb 19 2025 Anton Midyukov <antohami@altlinux.org> 1.16.8-alt1
- Add preinstall.d/05-set_active.sh (Closes: 53151)

* Tue Feb 18 2025 Anton Midyukov <antohami@altlinux.org> 1.16.7-alt1
- Add systemd units for boot with systemd.unit=install2.target
- initinstall.d/10-vt.sh: do not run script, when run X or Wayland only

* Tue Feb 04 2025 Anton Midyukov <antohami@altlinux.org> 1.16.6-alt1
- install2.desktop: change Icon=alterator

* Tue Jan 28 2025 Anton Midyukov <antohami@altlinux.org> 1.16.5-alt1
- install2-desktop.sh: do not setup QT_QPA_PLATFORMTHEME

* Thu Jan 23 2025 Anton Midyukov <antohami@altlinux.org> 1.16.4-alt1
- install2-common-desktop: replace consolehelper with pkexec
- Check variable WAYLAND_DISPLAY in conditions for run on desktop

* Thu Jan 16 2025 Anton Midyukov <antohami@altlinux.org> 1.16.3-alt1
- Replace all binaries and scripts to %%_prefix/libexec/install2, except
  functions
- postinstall.d/00-remove-installer-pkgs.sh: add hack for alterator-kopidel
- install2: fix unmount destination
- Remove zdg-user-dirs-install.sh
- Remove conflict stage2 with stage3 (required for alterator-kopidel)

* Wed Jan 15 2025 Anton Midyukov <antohami@altlinux.org> 1.16.2-alt1
- install2: Do not unmount /mnt/destination before saving log
- install2: create empty logs with strict rights
- install2: stderr >/tmp/install2.log
- zdg-user-dirs-install.sh: fix mistake when copypaste from livecd-install
- zdg-user-dirs-install.sh: install to /etc/profile.d (for wayland support)
- zdg-user-dirs-install.sh: fix incorrect value of the specified parameter gio

* Mon Jan 13 2025 Anton Midyukov <antohami@altlinux.org> 1.16.1-alt1
- Add subpackage installer-common-desktop

* Sun Jan 12 2025 Anton Midyukov <antohami@altlinux.org> 1.16.0-alt1
- install2: adapt for works without install2-init and run in graphical session
- Do not run scripts, which do not need...
- initinstall.d: add script for create /mnt/destination

* Fri Nov 29 2024 Anton Midyukov <antohami@altlinux.org> 1.15.16-alt1
- 90-firsttime.sh: do'nt create /etc/firsttime.flag, if /etc/firsttime.d/
  is empty

* Mon Nov 25 2024 Anton Midyukov <antohami@altlinux.org> 1.15.15-alt1
- Do not dependency stage2 subpackage on etcnet (through alterator-net-functions)
  (request by shaba@ for build distribution with PVE).
- Replace initial setup of hostname from 30-setup-network.sh to
  40-autohostname.sh
- postinstall.d: remove alterator-preinstall also

* Mon Nov 18 2024 Anton Midyukov <antohami@altlinux.org> 1.15.14-alt1
- preinstall.d/10-xorg.sh: do not copy xorg config from installer
  (Closes: 46226)

* Wed Oct 30 2024 Anton Midyukov <antohami@altlinux.org> 1.15.13-alt1
- postinstall.d: add 95-dconf-update

* Fri Oct 25 2024 Mikhail Efremov <sem@altlinux.org> 1.15.12-alt1
- preinstall.d/05-initrd-fsck.sh: Add shebang.

* Fri Oct 25 2024 Mikhail Efremov <sem@altlinux.org> 1.15.11-alt1
- preinstall: Add initrd feature fsck by default.

* Tue Oct 15 2024 Anton Midyukov <antohami@altlinux.org> 1.15.10-alt2
- steps/notes-license.desktop: fix typo in Name[ru]

* Thu Sep 12 2024 Anton Midyukov <antohami@altlinux.org> 1.15.10-alt1
- preinstall.d/00-cp-diskinfo.sh: fix exit from script, if .disk/info do not
  exist
- install2, alterator-install2: add support /etc/locale.conf
- install2-action-functions: do not use /etc/sysconfig/init
- install2: set variable LANG instead LC_ALL in language configs
- install2: do not setup unicode console on tty's
- alterator-vnc: FD_GEOM=1024x768 (instead 800x600)
- preinstall.d/00-cp-diskinfo.sh: copy .disk/commit

* Wed Jun 19 2024 Ajrat Makhmutov <rauty@altlinux.org> 1.15.9-alt1
- specify new help for the steps pkg and pkg-install

* Mon Jun 10 2024 Anton Midyukov <antohami@altlinux.org> 1.15.8-alt1
- 50-instkernel.sh: look for dependencies for the swap partition when
  make-initrd (Closes: 44828)

* Mon Jun 10 2024 Anton Midyukov <antohami@altlinux.org> 1.15.7-alt1
- preinstall.d/08-crypttab.sh: use lsblk for get MAJ:MIN of devices
  (Closes: 50589)
- preinstall.d/08-crypttab.sh: add luks feature to initrd, if swap on luks

* Tue May 14 2024 Ajrat Makhmutov <rauty@altlinux.org> 1.15.6-alt1
- add an alternative to the pkg step in the form
  of two new steps: pkg-groups and pkg-install

* Sat Apr 06 2024 Anton Midyukov <antohami@altlinux.org> 1.15.5-alt1
- initinstall: allow run additional scripts from install-scripts.tar
  (Closes: 49907)

* Mon Mar 18 2024 Anton Midyukov <antohami@altlinux.org> 1.15.4-alt1
- install2: set HOSTNAME=localhost.localdomain if HOSTNAME=(none)

* Mon Feb 19 2024 Anton Midyukov <antohami@altlinux.org> 1.15.3-alt1
- install2: fix debug_shell when boot with make-initrd-bootchain
- install2: enable unicode for virtual tty's

* Wed Feb 14 2024 Anton Midyukov <antohami@altlinux.org> 1.15.2-alt1
- postinstall.d: add 86-all-groups from mkimage-profiles
- replace 65-setup-control.sh from postinstall to preinstall

* Thu Feb 08 2024 Anton Midyukov <antohami@altlinux.org> 1.15.1-alt1
- Revert "initinstall.d/10-disk.sh: do not slow down mdraid resync"
- postinstall.d: add 10-increase-raid-limit.sh

* Thu Dec 14 2023 Anton Midyukov <antohami@altlinux.org> 1.15.0-alt1
- Do'nt add remount destination step
- initinstall.d/10-disk.sh: do not slow down mdraid resync

* Thu Nov 30 2023 Michael Shigorin <mike@altlinux.org> 1.14.7-alt1
- initinstall.d/10-network.sh:
  + avoid 'myhostname' to fix hostname suggestions (ALT#48641)
  + minor code cleanup

* Fri Nov 10 2023 Anton Midyukov <antohami@altlinux.org> 1.14.6-alt1
- install2: stop splash before run alterator-vnc

* Mon Oct 09 2023 Dmitry Terekhin <jqt4@altlinux.org> 1.14.5-alt1
- postinstall.d/65-setup-services.sh: add (un)mask units

* Thu Sep 28 2023 Anton Midyukov <antohami@altlinux.org> 1.14.4-alt2
- steps/notes-license.desktop: update 'Name[ru]'

* Wed Sep 20 2023 Anton Midyukov <antohami@altlinux.org> 1.14.4-alt1
- 00-remove-installer-pkgs.sh:
  + remove alterator-luks if not detected luks partitions
  + remove alterator-wizardface if installed alterator-setup or its forks
  + remove volumes-profile-*
- replace /var/run -> /run; Requires: alterator >= 5.4.3

* Mon Aug 28 2023 Anton Midyukov <antohami@altlinux.org> 1.14.3-alt1
- install2: move 64-md-raid-assembly.rules from udev/rules.d to /tmp

* Mon Aug 21 2023 Anton Midyukov <antohami@altlinux.org> 1.14.2-alt2
- do not depend udev-rule-generator

* Sat Jul 01 2023 Anton Midyukov <antohami@altlinux.org> 1.14.2-alt1
- install2: mount /run if not mounted

* Fri May 26 2023 Anton Midyukov <antohami@altlinux.org> 1.14.1-alt1
- 71-copy-cmdline-parameters.sh: copy nomodeset *.modesetting
  module_blacklist=*
- 71-copy-cmdline-parameters.sh: do'nt copy cma=*
- 71-copy-cmdline-parameters.sh: fix adding parameters with ','

* Mon Apr 03 2023 Anton Midyukov <antohami@altlinux.org> 1.14.0-alt1
- Add steps/remount.desktop
- Add preinstall.d/05-copy-fstab
- Add initinstall.d/95-add-remout-step.sh
- Requires: alterator-preinstall >= 0.9-alt1
- Requires: installer-alterator-remount-destination

* Fri Mar 24 2023 Oleg Solovyov <mcpain@altlinux.org> 1.13.7-alt1
- install2: setup mdmon after install

* Fri Mar 24 2023 Oleg Solovyov <mcpain@altlinux.org> 1.13.6-alt1
- install2-init: do dot kill mdmon among other processes

* Tue Mar 21 2023 Sergey V Turchin <zerg@altlinux.org> 1.13.5-alt1
- alterator-vnc: using xvt instead of xterm

* Thu Nov 17 2022 Anton Midyukov <antohami@altlinux.org> 1.13.4-alt1
- 00-remove-installer-pkgs.sh: remove alterator-vm, libevms

* Mon Oct 24 2022 Sergey V Turchin <zerg@altlinux.org> 1.13.3-alt1
- merge p10 changes

* Mon Oct 24 2022 Sergey V Turchin <zerg@altlinux.org> 1.12.4-alt2
- allow to force XOrg 96 DPI by cmdline option xorg96dpi

* Wed Oct 19 2022 Anton Midyukov <antohami@altlinux.org> 1.13.2-alt1
- install2: redirect systemd-tmpfiles and udevd output to logs

* Mon Oct 17 2022 Anton Midyukov <antohami@altlinux.org> 1.13.1-alt1
- remove x11vnc, if the package was not installed by the installer

* Fri Oct 14 2022 Anton Midyukov <antohami@altlinux.org> 1.13.0-alt1
- postinstall: fix typo in comment
- postinstall: copy postinstall scripts from $destdir
- postinstall: do not touch /etc/mtab
- installer.spec: remove conflict between installer-common-stage{2,3}
- postinstall.d: fix remove installer pkgs, if alterator-postinstall not installed
- create apt-cache limit config in initinstall script
- postinstall.d: remove livecd* packages also

* Fri Sep 30 2022 Anton Midyukov <antohami@altlinux.org> 1.12.6-alt1
- postinstall.d/65-setup-services.sh: add systemd-logind support

* Tue Sep 20 2022 Alexey Sheplyakov <asheplyakov@altlinux.org> 1.12.5-alt1
- Support installation from ISO via HTTP/FTP (closes: #43832)

* Thu Sep 15 2022 Anton Midyukov <antohami@altlinux.org> 1.12.4-alt1
- install2: add set_device for define $DEVICE variable (Closes: 43793)
- install2: assign $CDROMDEV variable for /dev/cdrom*|/dev/dvd* also

* Tue Aug 30 2022 Anton Midyukov <antohami@altlinux.org> 1.12.3-alt1
- install2-sh-functions: add new function cmdline_get_arg
- install2-sh-functions: define stagename from /proc/cmdline
  (fix eject cdrom when bootloading with propagator)

* Fri Aug 26 2022 Anton Midyukov <antohami@altlinux.org> 1.12.2-alt1
- install2: do'nt use find (segfault in automated tests)

* Mon Aug 22 2022 Anton Midyukov <antohami@altlinux.org> 1.12.1-alt1
- 10-disk.sh: add to filter partition from which iso was mounted with
  propagator
- install2-sh-functions: fix $image_url for booting from iso files

* Fri Aug 19 2022 Anton Midyukov <antohami@altlinux.org> 1.12.0-alt1
- 99-cdrom.sh: do nothing if /dev/loop0 is not linked with
  $image_dir/$stagename
- install2-init.c: missing of /altinst is not error
- install2: logging of initinstall and preinstall, error output only
  to log
- install2-action-functions: redirect stdout to stderr when run script
- install2: save logs and screenshots at the end of installation
- 27-metadata-install-scripts.sh: remove output redirection to
  install2.log
- 00-remove-installer-pkgs.sh: enable verbose for rpmi

* Thu Aug 18 2022 Anton Midyukov <antohami@altlinux.org> 1.11.5-alt1
- 99-cdrom.sh: fixate name altinst for zero image /mnt/altinst

* Wed Aug 17 2022 Anton Midyukov <antohami@altlinux.org> 1.11.4-alt1
- doc/common.html: fix typo

* Tue Aug 16 2022 Anton Midyukov <antohami@altlinux.org> 1.11.3-alt1
- 99-cdrom.sh: use variable "$stagename" instead of fixed name "altinst"
- install2, 99-cdrom.sh: determine cdrom on the actual type of image
- Add initinstall.d/27-metadata-install-scripts.sh for copy external scripts

* Thu Jun 30 2022 Anton Midyukov <antohami@altlinux.org> 1.11.2-alt2
- NMU: replace egrep with grep -E, fgrep with grep -F

* Fri Jun 10 2022 Anton Midyukov <antohami@altlinux.org> 1.11.2-alt1
- 10-disk.sh: ignore mtdblock* devices

* Wed Jun 08 2022 Anton Midyukov <antohami@altlinux.org> 1.11.1-alt1
- exclude devices on which device mounted in /image depends
  (Closes: 42887)

* Thu May 19 2022 Mikhail Efremov <sem@altlinux.org> 1.11.0-alt1
- preinstall.d: Rename 50-initrd.sh -> 50-instkernel.sh.
- 50-initrd.sh: Set kernel from installer as default kernel.
- postinstall.d: Drop 98-remove-drm.sh.

* Wed Nov 24 2021 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.15-alt2
- 30-setup-network.sh: handle 'localhost' from hostinfo fixed

* Mon Nov 22 2021 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.15-alt1
- host-N auto hostnames resurrected

* Thu Oct 28 2021 Anton Midyukov <antohami@altlinux.org> 1.10.14-alt1
- 30-setup-network.sh, 40-autohostname.sh: configure /etc/hostname
- 30-setup-network.sh: exclude HOSTNAME=(none)

* Fri Oct 22 2021 Anton Midyukov <antohami@altlinux.org> 1.10.13-alt1
- initinstall.d: Create /dev/{core,fd,stdin,stdout,stderr} symlinks if needed
- cp-installer-screenshots.sh: adapt for alterator-browser-qt5 >= 3.2.10-alt1

* Thu Sep 30 2021 Anton Midyukov <antohami@altlinux.org> 1.10.12-alt1
- 71-copy-cmdline-parameters.sh: copy usbcore.autosuspend=-1

* Tue Sep 14 2021 Anton Midyukov <antohami@altlinux.org> 1.10.11-alt1
- Add copying screenshots taken by alterator-browser-qt to the installed system

* Fri Apr 09 2021 Oleg Solovyov <mcpain@altlinux.org> 1.10.10-alt1
- generate hostname via pwqgen, if it's longer than 13 chars (Closes: 39761)

* Tue Mar 30 2021 Evgeny Sinelnikov <sin@altlinux.org> 1.10.9-alt1
- Update image_url with PREFIX for automatic methods (cdrom, disk, nfs and cifs)
  with mounted image directory using in cp-metadata script (closes: 39788)

* Fri Mar 12 2021 Anton Midyukov <antohami@altlinux.org> 1.10.8-alt3
- Add mount EFI variable filesystem

* Thu Mar 11 2021 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.8-alt2
- and try to load efivarfs

* Thu Mar 11 2021 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.8-alt1
- try to load efivars on any arch

* Thu Jan 28 2021 Oleg Solovyov <mcpain@altlinux.org> 1.10.7-alt1
- fix crypttab generation (Closes: #39581)

* Mon Dec 14 2020 Anton Midyukov <antohami@altlinux.org> 1.10.6-alt2
- Set locale to last $LANG (needed for rEFInd)

* Fri Nov 06 2020 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.6-alt1
- don't remove drm modules when virtio presents

* Thu Oct 22 2020 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.5-alt1
- fixed .disk/info copying during network install

* Thu Sep 17 2020 Michael Shigorin <mike@altlinux.org> 1.10.4-alt2
- installer-common-stage2: explicit R: glibc-locales (opens: #38955)

* Mon Aug 24 2020 Anton Midyukov <antohami@altlinux.org> 1.10.4-alt1
- preinstall: Added parameter for parsing in cmdline: cma=*

* Sat Aug 22 2020 Michael Shigorin <mike@altlinux.org> 1.10.3-alt1
- preinstall: skip when there is no grub

* Thu Mar 05 2020 Michael Shigorin <mike@altlinux.org> 1.10.2-alt1
- initinstall: Seek calmer, poor ol' optical drive.

* Mon Sep 16 2019 Mikhail Efremov <sem@altlinux.org> 1.10.1-alt1
- postinstall: Remove branding-*-slideshow.

* Fri Sep 06 2019 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.10.0-alt1
- remove alterator-postinstall if not used
- run apt-get autoremove after removing installer

* Thu May 16 2019 Mikhail Efremov <sem@altlinux.org> 1.9.0-alt1
- preinstall: Drop options for mkinitrd.
- postinstall: Generate host key files.
- install2: Mount runfs to /run.
- initinstall: Start NTP client if present.
- install2: Use systemd-tmpfiles to create tmp files.

* Tue Apr  9 2019 Leonid Krivoshein <klark@altlinux.org> 1.8.48-alt1
- postinstall: fix for configurations without mdraid.

* Sat Apr  6 2019 Leonid Krivoshein <klark@altlinux.org> 1.8.47-alt1
- postinstall: wait MD-resync, mdsync_nowait turn OFF this feature.
- install2-init.c: execute swapoff and post-umount hook added.
- install2-post-umount: new script (installer hook) added.
- install2-action-functions: return codes fixup.

* Mon Feb 25 2019 Leonid Krivoshein <klark@altlinux.org> 1.8.46-alt1
- Xorg configuration fallback mechanism repaired and improved.

* Thu Dec 06 2018 Anton Farygin <rider@altlinux.ru> 1.8.45-alt1
- btrfs utils cleanup moved from installer to mkimage profile

* Mon Oct 15 2018 Leonid Krivoshein <klark@altlinux.org> 1.8.44-alt1
- Fix poweroff functionality (closes #35479)

* Fri Oct 05 2018 Michael Shigorin <mike@altlinux.org> 1.8.43-alt1
- Try harder to sync/umount rootfs before rebooting
- Ensure /proc is mounted before checking for "poweroff" keyword
- Avoid curl spam

* Fri Aug 17 2018 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.8.42-alt1
- Copying .disk/info into destination added

* Sat Jun 09 2018 Sergey Bubnov <omg@altlinux.org> 1.8.41-alt2
- Fix for DHCP waiting loop

* Fri Jun 08 2018 Sergey Bubnov <omg@altlinux.org> 1.8.41-alt1
- Wait for DHCP responce when `curl=` is in kernel parameters
  (closes: #26813)

* Fri Dec 08 2017 Mikhail Efremov <sem@altlinux.org> 1.8.40-alt1
- Remove DRM modules if Xorg server is not present.
- Drop autofs4 from initrd.
- Drop systemd feature in the initrd.mk.

* Thu Nov 09 2017 Mikhail Efremov <sem@altlinux.org> 1.8.39-alt1
- 10-xorg.sh: Set correct default.targer.
- 10-xorg.sh: Add more DMs for check.

* Mon Jul 31 2017 Michael Shigorin <mike@altlinux.org> 1.8.38-alt1
- 90-date.sh: force distro birth date if system one reads "before"
  (closes: #33705)

* Tue Jun 27 2017 Michael Shigorin <mike@altlinux.org> 1.8.37-alt1
- 10-disk.sh: ignore sed exit code (see also #30239).

* Wed Mar 29 2017 Michael Shigorin <mike@altlinux.org> 1.8.36-alt1
- 40-autohostname.sh: Don't setup /etc/HOSTNAME.

* Mon Mar 20 2017 Michael Shigorin <mike@altlinux.org> 1.8.35-alt1
- vnc related improvements

* Tue Jan 31 2017 Michael Shigorin <mike@altlinux.org> 1.8.34-alt1
- *fixed* "headful" mode of installation over vnc

* Tue Jan 31 2017 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.8.33-alt1
- headfull mode in vnc installation fixed

* Tue Jun 07 2016 Anton V. Boyarshinov <boyarsh@altlinux.org> 1.8.32-alt1
- don't require alterator-wizardface in stage3. There is no need
  for it, but it requires qt4

* Wed Feb 10 2016 Michael Shigorin <mike@altlinux.org> 1.8.31-alt1
- added 65-setup-control.sh (for m-p at least)

* Thu Nov 12 2015 Anton Farygin <rider@altlinux.ru> 1.8.30-alt1
- add mmbclk*boot* to evms exclude list

* Mon May 11 2015 Andrey Cherepanov <cas@altlinux.org> 1.8.29-alt1
- If there is 'poweroff' option in kernel command line then power off
  instead of reboot (useful for autoinstall)

* Tue Mar 31 2015 Gleb F-Malinovskiy <glebfm@altlinux.org> 1.8.28-alt1
- Added default APT::Cache-Limit=32M for installer.

* Thu Feb 26 2015 Michael Shigorin <mike@altlinux.org> 1.8.27-alt1
- ignore MMC RPMB
- silence efivars
- 45-setup-dhcp.sh: check whether ifacedir is there

* Thu Sep 11 2014 Michael Shigorin <mike@altlinux.org> 1.8.26-alt1
- 20-systemd.sh: update systemd check
  a la sd_booted from service-0.5.26-alt1

* Fri Jun 20 2014 Mikhail Efremov <sem@altlinux.org> 1.8.25-alt1
- 20-systemd.sh: Check for systemd-sysvinit installed.

* Sat Mar 22 2014 Michael Shigorin <mike@altlinux.org> 1.8.24-alt1
- survive missing locale(1)

* Sun Feb 09 2014 Michael Shigorin <mike@altlinux.org> 1.8.23-alt1
- fixed 65-setup-services.sh

* Sun Jan 12 2014 Evgeny Sinelnikov <sin@altlinux.ru> 1.8.22-alt1
- add support cifs install method

* Mon Dec 02 2013 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.8.21-alt1
- set fallback lang to en_US from POSIX

* Fri Nov 29 2013 Mikhail Efremov <sem@altlinux.org> 1.8.20-alt1
- Fix 10-xorg.sh preinstall script.

* Wed Sep 25 2013 Michael Shigorin <mike@altlinux.org> 1.8.19-alt1
- Fix initinstall scripts (the noise was annoying enough already).

* Thu Mar 28 2013 Mikhail Efremov <sem@altlinux.org> 1.8.18-alt1
- Fix firsttime flag-file path.
- Use xorg-drv-video virtual package again.

* Mon Mar 11 2013 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.8.17-alt1
- dependences on xorg video drivers added

* Thu Mar 07 2013 Michael Shigorin <mike@altlinux.org> 1.8.16-alt1
- fixed xorg dependencies (thx shrek@)

* Tue Feb 12 2013 Mikhail Efremov <sem@altlinux.org> 1.8.15-alt1
- cp-installer-logs: Don't copy wizard.log.
- cp-installer-logs: Fix removal passwords from install logs.

* Wed Jan 30 2013 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.8.14-alt2
- 08-crypttab fixed

* Wed Jan 23 2013 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.8.14-alt1
- add luks to initrd only if / on luks, otherwise create crypttab

* Sat Dec 29 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.8.13-alt1
- add luks to initrd only if threre are luks partitions

* Thu Dec 27 2012 Andrey Cherepanov <cas@altlinux.org> 1.8.12-alt2
- Fix retrieve alteratord.log
- Add wizard.log and remount.log (this fixes password cleanup)

* Thu Dec 27 2012 Timur Aitov <timonbl4@altlinux.org> 1.8.12-alt1
- 50-initrd.sh: always add luks in initrd

* Fri Dec 21 2012 Michael Shigorin <mike@altlinux.org> 1.8.11-alt1
- remount: split off as install2-remount-functions-stage2 package

* Thu Dec 20 2012 Michael Shigorin <mike@altlinux.org> 1.8.10-alt1
- steps: added luks.desktop

* Mon Dec 17 2012 Michael Shigorin <mike@altlinux.org> 1.8.9-alt1
- remount: luksOpen part (timonbl4@) (closes: #28200)

* Thu Dec 13 2012 Michael Shigorin <mike@altlinux.org> 1.8.8-alt1
- remount: "duplicate" turn_evms_off call

* Thu Dec 13 2012 Michael Shigorin <mike@altlinux.org> 1.8.7-alt1
- remount: initial LUKS support (deactivation part)
- remount: ignore swapon errors

* Thu Dec 13 2012 Michael Shigorin <mike@altlinux.org> 1.8.6-alt1
- remount: fixed variable scope thinko

* Tue Dec 11 2012 Michael Shigorin <mike@altlinux.org> 1.8.5-alt1
- 10-fstab script merged into install2-remount-functions either
- added an Url:

* Tue Dec 11 2012 Michael Shigorin <mike@altlinux.org> 1.8.4-alt1
- 11-remount script moved to become install2-remount-functions
  (to be included in alterator-preinstall and used just in time)

* Mon Dec 10 2012 Michael Shigorin <mike@altlinux.org> 1.8.3-alt1
- 11-remount script moved back to stage2 (no use of prepkg.d too)

* Mon Dec 10 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.8.2-alt1
- 11-remount script moved to stage3

* Fri Dec 07 2012 Michael Shigorin <mike@altlinux.org> 1.8.1-alt1
- 11-remount fixes (see #28181)

* Tue Dec 04 2012 Michael Shigorin <mike@altlinux.org> 1.8.0-alt1
- introduced volume remounting (closes: #28181)

* Fri Nov 30 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.11-alt1
- copy-udev-rules moved to preinstall

* Wed Nov 28 2012 Timur Aitov <timonbl4@altlinux.org> 1.7.10-alt1
- removed preinstall.d/08-crypttab.sh

* Thu Nov 15 2012 Michael Shigorin <mike@altlinux.org> 1.7.9-alt1
- fixed 08-crypttab.sh

* Wed Nov 14 2012 Michael Shigorin <mike@altlinux.org> 1.7.8-alt1
- added EFI support script

* Tue Nov 13 2012 Timur Aitov <timonbl4@altlinux.org> 1.7.7-alt3
- fixed search raid/lvm devices in preinstall.d/08-crypttab.sh

* Tue Nov 13 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.7-alt2
- mdm added to dms list

* Mon Oct 29 2012 Timur Aitov <timonbl4@altlinux.org> 1.7.7-alt1
- added preinstall.d/08-crypttab.sh

* Sat Oct 27 2012 Michael Shigorin <mike@altlinux.org> 1.7.6-alt1
- fixed wrong presumption in 10-xorg.sh (failed with current udev)

* Thu Oct 11 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.5-alt1
- 20-systemd and 65-setup services fixed

* Thu Oct 11 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.4-alt1
- added "40-autohostname.sh: re{li,ad}ability fixes" (mike@)

* Wed Sep 26 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.3-alt1
- set systemd default target if any dm present

* Fri Sep 14 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.2-alt1
- ability to work on writable aufs /

* Tue Sep 11 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.1-alt1
- copy xorg.conf to destdir if Driver set

* Fri Sep 07 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.7.0-alt1
- don't force 800x600 and use native resolution

* Fri Aug 17 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.6.2-alt1
- included installer features: cmdline-parameters, setup-bootloader,
  setup-network

* Thu Aug 16 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.6.1-alt1
- included installer feature: systemd
- additional provides/obsoletes added for features from prev release

* Tue Aug 07 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.6-alt1
- included installer features: services, copy-udev-rules, autohostname,

* Fri Mar 16 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.5.1-alt1
- dont't copy xorg.conf to destdir

* Sun Mar 11 2012 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.5.0-alt1
- don't set DPI to 80 if 800x600 failed

* Wed Sep 14 2011 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.14-alt2
- btrfs added to expert-only FS

* Thu Sep 01 2011 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.14-alt1
- 15-expert.sh fixed

* Tue Aug 16 2011 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.13-alt1
- new cp-mwtadata from stanv@

* Mon Aug 15 2011 Andrey Cherepanov <cas@altlinux.org> 1.4.12-alt4
- Unset no globbing parameter -f to copy my mask

* Fri Aug 12 2011 Andrey Cherepanov <cas@altlinux.org> 1.4.12-alt3
- Fix path to alteratord.log

* Thu Aug 11 2011 Andrey Cherepanov <cas@altlinux.org> 1.4.12-alt2
- Set exception on copy of non existed log file

* Thu Aug 11 2011 Andrey Cherepanov <cas@altlinux.org> 1.4.12-alt1
- Copy pkg-install.log and alteratord.log to installed system

* Tue Jul 12 2011 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.11-alt1
- added nodesign command line option for automatic testing

* Tue May 31 2011 Michael Shigorin <mike@altlinux.org> 1.4.10-alt1
- terminate countdown at a key press (closes: #17338)

* Fri May 20 2011 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.9-alt1
- ignore return code of get_local_metadata when nfs

* Wed Feb 23 2011 Anton Farygin <rider@altlinux.ru> 1.4.8-alt1
- add workaround for aufs /etc/hosts bug
- Go away from HAL (Andrey Stepanov)

* Fri Dec 10 2010 Anton Farygin <rider@altlinux.ru> 1.4.7-alt1
- remove plymouth requires

* Tue Dec 07 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.6-alt5
- fixes from stanv@

* Fri Dec 03 2010 Anton Farygin <rider@altlinux.ru> 1.4.6-alt4
- ignore plymouth errors (fixed work without plymouth theme)

* Fri Dec 03 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.6-alt3
- stop plymouth before start X

* Thu Dec 02 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.6-alt2
- nfs installation fixed

* Thu Dec 02 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.6-alt1
- plymouth support

* Tue Nov 30 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.5-alt1
- fix for cp-metadata from stanv@

* Fri Oct 29 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.4-alt3
- direct vnc installation fixed

* Mon Oct 18 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.4-alt2
- step file for vm-ortodox added

* Thu Sep 23 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.4-alt1
- mounting /dev/pts added for -el kernel

* Tue Sep 21 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.3-alt1
- LVM / installation fixed by aspsk@

* Tue Jun 29 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.2-alt1
- next curl call improvements from stanv@

* Thu Jun 10 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4.1-alt1
- curl call improvements from stanv@

* Wed Apr 07 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4-alt2
- wait for network in VNC install

* Mon Mar 22 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.4-alt1
- installation via VNC support (boot parameters are similar with fedora)

* Wed Mar 17 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.3.4-alt1
- step file for alterator-grub added

* Mon Mar 15 2010 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.3.3-alt1
- fix nfs installation

* Sun Dec 27 2009 Anton Farygin <rider@altlinux.ru> 1.3.2-alt1
- add --omit-ide-modules to installkernel hook

* Mon Dec 07 2009 Stanislav Ievlev <inger@altlinux.org> 1.3.1-alt1
- add support for noeject parameter (don't eject media)
- add cmdline_has_arg() function (check for existance of some parameter in kernel args)
- sbolshakov@:
    ensure that etc X11 exists;
    introduce new cmdline parameter for remote metadata.

* Tue Nov 10 2009 Stanislav Ievlev <inger@altlinux.org> 1.3-alt1
- expand data paths to avoid chroot operation

* Thu Nov 05 2009 Stanislav Ievlev <inger@altlinux.org> 1.2.14-alt2
- explicitly require alterator-wizardface at stage2 and stage3

* Wed Oct 21 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.2.14-alt1
- removed -e from /usr/sbin/alterator-install2, wrong killall or 
  'service stop' exit status should not break installation

* Thu Oct 15 2009 Stanislav Ievlev <inger@altlinux.org> 1.2.13-alt2
- fix false alarms

* Wed Sep 16 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.2.13-alt1
- check for already run scripts added to postinstall

* Wed Sep 09 2009 Anton Farygin <rider@altlinux.ru> 1.2.12-alt1
- remove hal and dbus from stage3 requires
- run haldaemon and message bus if theirs was installed to stage3

* Thu Aug 27 2009 Stanislav Ievlev <inger@altlinux.org> 1.2.11-alt1
- run postinstall.d hooks only if system was marked as a new

* Thu Aug 20 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.2.10-alt1
- added handling 'expertmode' in command line

* Fri Apr 10 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.9-alt2
- Cleaned up manual dependencies.
- install2-action-functions: Append timestamp if not in color mode.

* Fri Apr 10 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.9-alt1
- scripts/alterator-install2: Updated from image-scripts.d/01xorg.
- scripts/install2: Parametrized xserver args, added -nolisten tcp by default.

* Mon Mar 30 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.8-alt2
- Added conflicts for mutually exclusive subpackages.

* Thu Mar 26 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.8-alt1
- Updated steps.

* Thu Mar 19 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.2.7-alt1
- 50-removable reverted

* Thu Mar 19 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.2.6-alt1
- fixed initrd generation in installer/preinstall.d/50-initrd.sh

* Tue Mar 17 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.5-alt1
- Removed obsolete hooks:
  initinstall.d/50-removable
  preinstall.d/60-nfs.sh
  preinstall.d/99-ldconfig.sh

* Tue Mar 17 2009 Stanislav Ievlev <inger@altlinux.org> 1.2.4-alt1
- Moved preinstall stage into separate package alterator-preinstall.
- Moved firsttime script from preinstall into postinstall.

* Mon Mar 16 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.2.3-alt1
- Fix from ldv@ for 99-cdrom.sh

* Fri Mar 13 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.2-alt1
- install2-init-functions (exec_chroot): Forward DURING_INSTALL variable.
- install2-init-functions: Deprecated run_chroot(), made it an alias to exec_chroot().
- preinstall.d/*: Replaced run_chroot() with exec_chroot().

* Fri Mar 13 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2.1-alt1
- Removed obsolete backend2/deadline (Stanislav Ievlev).
- Updated BuildRequires.
- Added "common-" prefix to subpackages.
- Cleaned up makefiles and scripts/*.
- install2-init: Changed to list filesystems which remains mounted only once.

* Wed Mar 11 2009 Dmitry V. Levin <ldv@altlinux.org> 1.2-alt1
- install2-init: Fixed loop_change_fd (Michail Yakushin).

* Fri Feb 06 2009 Anton V. Boyarshinov <boyarsh@altlinux.ru> 1.1-alt2
- switch to aufs usage. You should resurrect fs/exportfs.ko in your
  profiles/install2/image-scripts.d/999system

* Mon Feb 02 2009 Stanislav Ievlev <inger@altlinux.org> 1.1-alt1
- join datetime and tzone steps

* Mon Jan 26 2009 Vladislav Zavjalov <slazav@altlinux.org> 1.0-alt2
- run postinstall scripts from $destdir/$postinstall_dir and $postinstall_dir

* Wed Jan 21 2009 Stanislav Ievlev <inger@altlinux.org> 1.0-alt1
- move basesystem installation to alterator-pkg package

* Thu Jan 15 2009 Stanislav Ievlev <inger@altlinux.org> 0.9-alt2
- add step for sysconfig-base

* Thu Nov 06 2008 Stanislav Ievlev <inger@altlinux.org> 0.9-alt1
- fix build with gcc-4.3
- add new native backend

* Thu Oct 16 2008 Stanislav Ievlev <inger@altlinux.org> 0.8-alt1
- use alterator-sh-functions instead of backend3.sh

* Thu Oct 09 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt30
- add XORG_CONF definition to install2

* Thu Oct 09 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt29
- fix Requires: alterator-backend-x11

* Thu Oct 09 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt28
- add fallback to all drivers returned by vcscan

* Wed Sep 24 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt27
- preinstall.d/10-xorg.sh: fix breackage of InputDevice section

* Fri Sep 19 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt26
- fixed creating xorg.conf for nvidia

* Fri Sep 19 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt25
- change fbdev and vesa fallbacks in install2

* Thu Sep 18 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt24
- fixed remove-if-removable scripts with mike@

* Thu Sep 18 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt23
- add steps/sysconfig.desktop

* Thu Sep 18 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt22
- fixed error from grep when CDROM installation

* Fri Sep 12 2008 Stanislav Ievlev <inger@altlinux.org> 0.7-alt21
- update step files translations

* Thu Sep 11 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt20
- starting HAL after basesystem installation

* Wed Sep 10 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt19
- starting hal before x11_autosetup

* Wed Sep 10 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt18
- use new x11_autosetup options for setting xdriver and xres

* Wed Sep 03 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt17
- added sources.installer list when installing from removable devices

* Tue Sep 02 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt16
- really skip devices ;)

* Fri Aug 29 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt15
- fix bug in previous feature

* Thu Aug 28 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt14
- skip removable devices  from destination fstab

* Wed Aug 20 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt13
- fixed excluding usb media

* Fri Aug 15 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.7-alt12
- changeble fonts in stage2

* Thu Aug 14 2008 Stanislav Ievlev <inger@altlinux.org> 0.7-alt11
- move icons to steps subdir

* Tue Jul 29 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt10
- move creation of xorg.conf from install2 to initinstall.d/30-xorg.sh
- fix problem with xdriver=auto

* Tue Jul 29 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt9
- add sleep 1 at the end of alterator-install2 (see #16450)

* Fri Jul 25 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt8
- add Requires: hal dbus to stage2

* Tue Jul 08 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt7
- modify preinstall.d/10-xorg.sh: create new xorg.conf for system,
  do not copy installer's xorg.conf

* Tue Jul 08 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt6
- kill console-kit-daemon too (by rider)

* Tue Jul 01 2008 Anton Farygin <rider@altlinux.ru> 0.7-alt5
- stop hal and dbus before alterator-wizard

* Mon Jun 30 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt4
- set 800x600 resolution for X

* Mon Jun 30 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt3
- fix scripts/install2, modify Requires

* Mon Jun 30 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt2
- fix scripts/install2

* Fri Jun 27 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.7-alt1
- remove initinstall.d/30-xorg.sh (configuration of xorg.conf)
- configure xorg.conf in scripts/install2 using x11_autosetup from new alterator-x11
- add preinstall.d/10-xorg.sh for copying xorg.conf to destination system

* Thu Jun 19 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.6-alt5
- modify for new alterator-x11 (require hal, dbus)

* Tue Jun 17 2008 Stanislav Ievlev <inger@altlinux.org> 0.6-alt4
- update documentation

* Sat Jun 07 2008 Vladislav Zavjalov <slazav@altlinux.org> 0.6-alt3
- document:replace -> frame:replace

* Wed May 28 2008 Stanislav Ievlev <inger@altlinux.org> 0.6-alt2
- first run preinstall scripts from installed system

* Wed May 28 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.6-alt1
- drop unionfs usage by sbolshakov@

* Mon May 26 2008 Stanislav Ievlev <inger@altlinux.org> 0.5-alt3
- remove rest of dependencies on alterator-autoinstall package

* Fri May 23 2008 Stanislav Ievlev <inger@altlinux.org> 0.5-alt2
- move logfile copying to postinstall scripts
- improve splash support

* Thu May 22 2008 Stanislav Ievlev <inger@altlinux.org> 0.5-alt1
- step files: use help files from modules
- remove autoinstall backend usage
- basesystem,preinstall: use colspan, remove inmplicit text attributes for labels, add help
- remove unused .scm files

* Wed May 14 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4-alt17
- splash support
- exclude SCSI cdrom devices

* Wed Apr 30 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt16
- move preinstall.d to new alterator-net-eth
- update url of the installer-network step

* Thu Apr 24 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt15
- updated for new alterator-net-eth

* Wed Apr 16 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt14
- yet another merge (ldv@, sin@)
- fix reexec

* Mon Apr 14 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt13
- merge code improvements from @ldv and @sin
- move preinstall.d/pkg-groups to alterator-pkg

* Wed Apr 09 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt12
- add support for nonanonymous ftp servers (#14697)
- fix work with empty DNS_SERVER (#14966)

* Tue Apr 08 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt11
- @ldv: install2-init.c (killall): Do some sleep after sending SIGKILL

* Mon Apr 07 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt10
- fix install2-init abnormal exit (by ldv@, sin@)
- use control to switch portmap status

* Thu Mar 13 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt9
- use ALTERATOR_DATADIR

* Thu Mar 06 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4-alt8
- added kernels sorting
- run installkernel in normal mode (without DURING_INSTALL)

* Mon Mar 03 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt7
- replace installer-finish with release-notes

* Fri Feb 29 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt6
- build to Sisyphus

* Thu Feb 28 2008 Anton V. Boyarshinov <boyarsh@altlinux.ru> 0.4-alt5.1
- exclude a whole boot device

* Wed Feb 27 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt5
- fix typo

* Fri Feb 22 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt4
- kill before loop_change_fd

* Thu Feb 21 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt3
- move last loop_change_fd into init

* Tue Feb 19 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt2
- ignore eject failure
- improve sources layout
- improve install2-init:
  sleep between sigterm and sigkill
  more messages during kill process
  fix typo in messages

* Tue Feb 12 2008 Stanislav Ievlev <inger@altlinux.org> 0.4-alt1
- fix /mnt/destination umount in multidisk installation

* Wed Jan 23 2008 Stanislav Ievlev <inger@altlinux.org> 0.3-alt9
- fix help refs in users-root and users-add steps

* Tue Jan 22 2008 Stanislav Ievlev <inger@altlinux.org> 0.3-alt8
- global DURING_INSTALL export

* Thu Jan 10 2008 Stanislav Ievlev <inger@altlinux.org> 0.3-alt7
- update docs
- patch from boyarsh: added -f option to openvt to avoid 'vt is already in use' bug

* Fri Dec 07 2007 Stanislav Ievlev <inger@altlinux.org> 0.3-alt6
- xorg tuning: add mouse_autosetup call (need to use serial mices)

* Mon Nov 12 2007 Stanislav Ievlev <inger@altlinux.org> 0.3-alt5
- common find-free-partition utility
- common CDROMDEV variable
- new preinstall script: try to free cdrom device

* Mon Nov 12 2007 Stanislav Ievlev <inger@altlinux.org> 0.3-alt4
- build system improvements (split C-sources and shell scripts)
- move main global variables to install2-sh-functions
- move unionfs code to common place
- add losetup-mv utility

* Tue Nov 06 2007 Stanislav Ievlev <inger@altlinux.org> 0.3-alt3
- add missing requires to stage3
- add support for multiple xdriver= (to allow xdriver defaults tuning)

* Tue Oct 30 2007 Stanislav Ievlev <inger@altlinux.org> 0.3-alt2
- fix firsttime script
- move openvt start to initinstall.d script

* Fri Oct 26 2007 Stanislav Ievlev <inger@altlinux.org> 0.3-alt1
- update documentation

* Wed Oct 24 2007 Stanislav Ievlev <inger@altlinux.org> 0.2-alt5
- replace get-manifest with common cp-metadata utility
- add support for pkg-groups profile
- move old apt-profile.scm copying into preinstall script
- add initinstall.d feature (tuning before installator start)

* Thu Oct 18 2007 Stanislav Ievlev <inger@altlinux.org> 0.2-alt4
- fix icon names

* Mon Oct 15 2007 Stanislav Ievlev <inger@altlinux.org> 0.2-alt3
- backports from desktop branch
- turn off splash at the end of install

* Fri Oct 12 2007 Stanislav Ievlev <inger@altlinux.org> 0.2-alt2
- add default finish step (installer-finish)

* Fri Oct 05 2007 Stanislav Ievlev <inger@altlinux.org> 0.2-alt1
- new profile system

* Mon Sep 24 2007 Stanislav Ievlev <inger@altlinux.org> 0.1-alt5
- improve nfs support
- move finish step to distribution specific package

* Thu Sep 20 2007 Stanislav Ievlev <inger@altlinux.org> 0.1-alt4
- move language step and i18n preinstall hack into common sysconfig package

* Wed Sep 19 2007 Stanislav Ievlev <inger@altlinux.org> 0.1-alt3
- move license step into separate package

* Fri Sep 14 2007 Stanislav Ievlev <inger@altlinux.org> 0.1-alt2
- remove conflict between stages

* Tue Aug 28 2007 Stanislav Ievlev <inger@altlinux.org> 0.1-alt1
- rename to installer

* Thu Mar 08 2007 Alexey Gladkov <legion@altlinux.ru> 0.2-alt7
- Rewrite Date/Time step.

* Wed Feb 21 2007 Alexey Gladkov <legion@altlinux.ru> 0.2-alt6
- Fix network settings.

* Mon Feb 12 2007 Alexey Gladkov <legion@altlinux.ru> 0.2-alt5
- UI optimazations.
- Change bootloader stage.
- Broke autoinstall.
- Remove net-tcp stage.

* Thu Feb 08 2007 Alexey Gladkov <legion@altlinux.ru> 0.2-alt4
- Add 'ai' parameter.
- Fix package for new udev-105.
- Fix autoinstall.
- Fix cdrom method.

* Fri Jan 12 2007 Alexey Gladkov <legion@altlinux.ru> 0.2-alt3
- Add autoinstall.
- Add ftp/http install methods.
- Avoid using libhw-tools.
- Use swap.
- UI optimizations.

* Wed Jan 10 2007 Alexey Gladkov <legion@altlinux.ru> 0.2-alt2
- Marge install2 and install3 stages.
- Remove useless UI step.
- UI optimizations.

* Fri Nov 17 2006 Alexey Gladkov <legion@altlinux.ru> 0.0.1-alt4
- Initial revision.
