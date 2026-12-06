Name: make-initrd
Version: 2.62.0
Release: alt3

Summary: Creates an initramfs image
License: GPL-3.0
Group: System/Base
URL: https://github.com/osboot/make-initrd
VCS: https://github.com/osboot/make-initrd.git

Packager: Alexey Gladkov <legion@altlinux.ru>

%define _unpackaged_files_terminate_build 1
%add_verify_elf_skiplist %_libdir/initrd/*
%add_verify_elf_skiplist %_prefix/libexec/make-initrd/features/network/lib/uevent/sources/ueventd-net
%add_findreq_skiplist %_libdir/initrd/*
%add_findreq_skiplist %_prefix/libexec/make-initrd/features/network/lib/uevent/sources/ueventd-net
%add_debuginfo_skiplist %_libdir/initrd/*
%add_debuginfo_skiplist %_prefix/libexec/make-initrd/features/network/lib/uevent/sources/ueventd-net

%def_with clevis
%def_with iscsi
%def_with zfs

BuildRequires: autoconf
BuildRequires: udev
BuildRequires: flex
BuildRequires: bison
BuildRequires: scdoc
BuildRequires: pkgconfig(libkmod)
BuildRequires: pkgconfig(zlib)
BuildRequires: pkgconfig(bzip2)
BuildRequires: pkgconfig(liblzma)
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(libelf)
BuildRequires: pkgconfig(json-c)
BuildRequires: pkgconfig(libtirpc)

Provides: make-initrd(crc32c) = 1

Provides: mkinitrd = 2:%version-%release

Provides: make-initrd2 = %version-%release
Obsoletes: make-initrd2

Provides: kinit-utils = %version-%release
Obsoletes: kinit-utils

Provides: make-initrd-busybox = %version-%release
Obsoletes: make-initrd-busybox

Provides: %name-kernel-install = %version-%release
Obsoletes: %name-kernel-install < %version-%release

Requires: bash libshell make sed module-init-tools coreutils findutils grep glibc-utils
Requires: chrooted-resolv service util-linux

# Feature qemu
Requires: pciutils

# depinfo
Requires: libkmod >= 8-alt1

# make bug-report
Requires: tar

# Move /dev from initrd to the real system.
# 167: udevadm info --run
Requires: udev >= 167-alt1

# blkid
Requires: util-linux >= 2.17.2-alt1

# tools/pack-image
Requires: cpio

# This avoids getting a dependency on sh from "#!/bin/sh".
#AutoReq: yes, nopam, noperl, nopython, noshell, notcl
AutoReq: noshell, noshebang

Source0: %name-%version.tar
Patch0: 0001-busybox-Enable-yes-utility.patch
Patch1: 0002-feature-kickstart-resize.f2fs-skip-a-blocking-cautio.patch
Patch2: 0001-runtime-Add-INITRD_MOUNTS-config.patch
Patch3: 0002-runtime-Add-mount-sh-functions.patch
Patch4: 0003-runtime_Separate_etc_initrd.patch
Patch5: 0004-feature_plymouth_Declare_dev_pts.patch
Patch6: 0005-feature_dropbear_Declare_dev_pts.patch
Patch7: 0006-feature_telnetd_Declare_dev_pts.patch
Patch8: 0007-docs_Document-initramfs-mounts.patch
Patch9: 0001-feature-plymouth-pass-attach-to-session-to-plymouthd.patch

%description
make-initrd is a new, uevent-driven initramfs infrastructure based around udev.

%package clevis
Summary: TPM-2.0 support in LUKS module via clevis for %name
Group: System/Base
BuildArch: noarch
Requires: %name-luks = %EVR
Requires: clevis-luks
Requires: clevis-pin-tpm2
AutoReq: noshell, noshebang

%description clevis
TPM-2.0 support in LUKS module via clevis for %name.

%package devmapper
Summary: device-mapper module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: dmsetup >= 1.02.44-alt3
AutoReq: noshell, noshebang

%description devmapper
device-mapper module for %name


%package lvm
Summary: LVM module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: %name-devmapper = %version-%release
Requires: lvm2
AutoReq: noshell, noshebang

%description lvm
LVM module for %name


%package luks
Summary: LUKS module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: %name-devmapper = %version-%release
Requires: cryptsetup
AutoReq: noshell, noshebang

%description luks
LUKS module for %name

%package nfs
Summary: NFS module for %name
Group: System/Base
BuildArch: noarch
AutoReq: noshell, noshebang

%description nfs
NFS module for %name


%package multipath
Summary: multipath module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: %name-devmapper = %version-%release
Requires: multipath-tools
AutoReq: noshell, noshebang

%description multipath
Multipath module for %name


%package plymouth
Summary: plymouth module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: plymouth
Requires: plymouth-plugin-label
Requires: fonts-ttf-dejavu
Requires: fontconfig
AutoReq: noshell, noshebang

%description plymouth
plymouth module for %name


%package mdadm
Summary: mdadm module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: mdadm
AutoReq: noshell, noshebang

%description mdadm
Mdadm module for %name


%package ucode
Summary: CPU microcode module for %name
Group: System/Base
Requires: %name = %version-%release
Requires: iucode_tool, firmware-intel-ucode, linux-firmware
Requires: cpio
AutoReq: noshell, noshebang

%description ucode
CPU microcode autoloading module for %name


%if_with iscsi
%package iscsi
Summary: iSCSI module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: open-iscsi
AutoReq: noshell, noshebang

%description iscsi
iSCSI module for %name
%endif


%package kickstart
Summary: kickstart module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: btrfs-progs coreutils e2fsprogs eject mount rsync sfdisk tar unzip util-linux wget
AutoReq: noshell, noshebang

%description kickstart
Kickstart module for %name


%package sshfs
Summary: sshfs module for %name
Group: System/Base
Requires: %name = %version-%release
Requires: fuse-sshfs
AutoReq: noshell, noshebang

%description sshfs
Feature adds the ability to mount the root using SSH (more precisely, the SFTP
subsystem). Most SSH servers support and enable this SFTP access by default, so
SSHFS is very simple to use.


%package smartcard
Summary: smart-card module for %name
Group: System/Base
BuildArch: noarch
Requires: %name = %version-%release
Requires: opensc
Requires: pcsc-lite
Requires: pcsc-tools
AutoReq: noshell, noshebang

%description smartcard
Feature adds smart card daemon and smart card utilities.


%package bootconfig
Summary: Extra Boot Config (XBC) support for %name
Group: System/Base
Requires: %name = %version-%release
Requires: linux-tools >= 5.14-alt2
AutoReq: noshell, noshebang

%description bootconfig
Extra Boot Config (XBC) support for %name.


%package zfs
Summary: Bootloader feature for %name
Group: System/Base
Requires: %name = %version-%release
Requires: zfs-utils
AutoReq: noshell, noshebang

%description zfs
Make-initrd OpenZFS feature.


%package guestfs
Summary: guestfs feature for %name
BuildArch: noarch
Group: System/Base
Requires: %name = %version-%release
Requires: file mount rsync
Requires: fdisk sfdisk gdisk parted zerofree
Requires: binutils gzip-utils nfs-utils mdadm-tool
Requires: e2fsprogs guestfsd xfsprogs
Requires: btrfs-progs dosfstools jfsutils fuse ntfs-3g
AutoReq: noshell, noshebang

%description guestfs
Make-initrd guestfs feature.

%define _libexecdir %_prefix/libexec

%prep
%setup -q
%autopatch -p1

%build
./autogen.sh
%configure \
	--libexecdir=%_libexecdir \
	--with-bootdir=/boot \
	--with-runtimedir=%_libdir/initrd \
	--with-imagename='initrd-$(KERNEL)$(IMAGE_SUFFIX).img' \
	--with-busybox \
	--with-libelf \
	--with-zlib \
	--with-bzip2 \
	--with-lzma \
	--with-zstd \
	#

%ifnarch %{ix86} x86_64
sed -r -i \
	-e 's/^(CONFIG_SHA1_HWACCEL)=y/# \1 is not set/' \
	-e 's/^(CONFIG_SHA256_HWACCEL)=y/# \1 is not set/' \
	external/busybox/config
%endif
%ifarch %e2k
sed -i '/+= hash_sha.*x86-..\.o/d' \
	external/busybox/upstream/libbb/Kbuild.src
sed -i '/#define __nonnull/c #define __nonnull(...)' include/compiler.h
%endif

make

%install
%make_install DESTDIR=%buildroot install

# integration shutdown feature with systemd
install -pDm 0644 features/shutdown/system/make-initrd-shutdown.service \
	%buildroot%_unitdir/make-initrd-shutdown.service

%triggerin -- %name < 0.8.1-alt1
c="%_sysconfdir/initrd.mk"
if [ -s "$c" ] && ! grep -qs '^AUTODETECT[[:space:]]*=[[:space:]]*all[[:space:]]*' "$c"; then
	printf -- 'make-initrd: Migrating to new autodetect scheme ...\n' >&2
	sed -i -e 's/^\(AUTODETECT[[:space:]]*=.*\)$/# \1\nAUTODETECT = all/' "$c"
fi

%post
if [ -d "%_localstatedir/initrd" ]; then
		rm -rf -- %_localstatedir/initrd
fi

%files
%dir %_sysconfdir/initrd.mk.d
%config(noreplace) %_sysconfdir/initrd.mk.d/*.mk.example
%exclude %_sysconfdir/initrd.mk.d/guestfs.mk.example
%config(noreplace) %_sysconfdir/initrd.mk
%_bindir/*
%_sbindir/*
%_datadir/%name
%_man1dir/*
%_libdir/initrd
%_prefix/libexec/%name
%_unitdir/make-initrd-shutdown.service
%prefix/lib/kernel/install.d/50-make-initrd.install
%exclude %_datadir/%name/features/clevis
%exclude %_datadir/%name/features/devmapper
%exclude %_datadir/%name/features/lvm
%exclude %_datadir/%name/features/luks
%exclude %_datadir/%name/features/luks-unl0kr
%exclude %_datadir/%name/features/nfsroot
%exclude %_datadir/%name/features/multipath
%exclude %_datadir/%name/features/plymouth
%exclude %_datadir/%name/features/mdadm
%exclude %_datadir/%name/features/ucode
%exclude %_datadir/%name/features/kickstart
%exclude %_datadir/%name/features/sshfsroot
%exclude %_libexecdir/%name/features/sshfsroot
%exclude %_datadir/%name/features/smart-card
%exclude %_datadir/%name/features/bootconfig
%exclude %_datadir/%name/features/zfs
%exclude %_datadir/%name/features/guestfs
%{?_with_iscsi:%exclude %_datadir/%name/features/iscsi}
%doc Documentation/*.md

%if_with clevis
%files clevis
%_datadir/%name/features/clevis
%endif

%files devmapper
%_datadir/%name/features/devmapper

%files lvm
%_datadir/%name/features/lvm

%files luks
%_datadir/%name/features/luks
%_datadir/%name/features/luks-unl0kr

%files nfs
%_datadir/%name/features/nfsroot

%files multipath
%_datadir/%name/features/multipath

%files plymouth
%_datadir/%name/features/plymouth

%files mdadm
%_datadir/%name/features/mdadm

%ifarch %ix86 x86_64
%files ucode
%_datadir/%name/features/ucode
%endif

%if_with iscsi
%files iscsi
%_datadir/%name/features/iscsi
%endif

%files kickstart
%_datadir/%name/features/kickstart

%files sshfs
%_libexecdir/%name/features/sshfsroot
%_datadir/%name/features/sshfsroot

%files smartcard
%_datadir/%name/features/smart-card

%ifnarch %e2k
%files bootconfig
%_datadir/%name/features/bootconfig
%endif

%if_with zfs
%files zfs
%_datadir/%name/features/zfs
%endif

%ifnarch %e2k
%files guestfs
%_datadir/%name/features/guestfs
%config(noreplace) %_sysconfdir/initrd.mk.d/guestfs.mk.example
%endif

%changelog
* Sun Dec 06 2026 Anton Midyukov <antohami@altlinux.org> 2.62.0-alt3
- Add make-initrd-shutdown.service.
- Exclude sshfsroot file from make-initrd package.

* Fri Dec 04 2026 Anton Midyukov <antohami@altlinux.org> 2.62.0-alt2
- Add upstream commits:
  + feature/kickstart: resize.f2fs: skip a blocking caution dialogue.
  + feature/plymouth: mount /dev/pts.
- feature/plymouth: pass --attach-to-session to plymouthd (Closes: 60204).

* Sat Nov 28 2026 Anton Midyukov <antohami@altlinux.org> 2.62.0-alt1
- Add feature shutdown.
- Add feature crash.
- Feature network:
  + Add ueventd-net NETLINK_ROUTE observer daemon and switch 400-network
    to track kernel-observed carrier, address, and route state.
  + Trigger DHCP (udhcpc/udhcpc6) asynchronously on carrier.up instead
    of blocking the network event queue.
  + Improve network-up wait logic to support $device-daemon (udev and
    mdev), avoid hanging on unplugged secondary NICs under default DHCP
    configuration, and enforce NETWORK_UP_TIMEOUT.
- Feature runtime:
  + Extract udevd into standalone device-daemon-udev feature and
    introduce USE_DEVICE_DAEMON (defaulting to udev).
  + Supervise /lib/uevent/sources/ueventd-* event source daemons
    (ueventd-mounts, ueventd-net, ueventd-zfs) directly in ueventd with
    automatic restart backoff and graceful shutdown.
  + Suppress spurious udevadm varlink connection error messages during
    quiet boot with udev 262+.
  + Enable gzip, bzip2, lzop, and sync applets in BusyBox.
- Feature modules-virtio:
  + Include VirtIO bus transport drivers (virtio_pci, virtio_mmio) by
    matching register_virtio_device.
- Autodetection:
  + Replace recursive Make guess loop with Bash guess-runner,
    structured guess.tsv logging, and declarative guess-requires
    feature dependencies.
  + Convert built-in guess modules into feature guess/ actions
    (promoting modules-keyboard, modules-touchscreen,
    modules-device-tree, and resume to features) while preserving
    legacy AUTODETECT and DISABLE_GUESS aliases.
  + Speed up storage autodetection by caching visited sysfs device
    nodes and adding device.filter hook support.
- Add e2k build fix (thanks to Ilya Kurdyukov).

* Wed Nov 25 2026 Egor Ignatov <egori@altlinux.org> 2.61.0-alt2
- Kernel-install integration:
  + Drop the initrd generator override.
  + Move the plugin into the main package and obsolete the old subpackage.

* Tue Nov 10 2026 Anton Midyukov <antohami@altlinux.org> 2.61.0-alt1
- Feature plymouth:
  + Include XKB and Compose data in initramfs for localized password input.
- Feature luks:
  + Prevent duplicate entries when updating /etc/luks.keys.
- Feature network:
  + Prevent race conditions between IPv4 and IPv6 DHCP configuration on
    the same interface.
- Feature runtime:
  + Parse RDLOG and STOP boot parameters early so logging and break points
    take effect before services start.
  + Freeze rootdelay countdown while paused to prevent timeout expiration
    during interactive prompts.
  + Monitor mount events via fanotify to avoid holding an open descriptor
    on /proc during root switch.
  + Replace runlevel directory symlinks with declarative /etc/rc.d/rc.order.
  + Suppress messages from udevadm.

* Sat Oct 31 2026 Anton Midyukov <antohami@altlinux.org> 2.60.0-alt2
- luks: Fix regression parsing /etc/luks.keys with empty key-device
  (Closes: 61272).

* Mon Oct 12 2026 Anton Midyukov <antohami@altlinux.org> 2.60.0-alt1
- Kernel-install integration:
  + Add a plugin for building initramfs and UKI images.
  + Build UKI images even when an existing initrd is passed.
- Feature luks:
  + Add automatic root unlocking with LUKS2 tokens.
  + Fix key lookup for device identifiers such as UUID=.
- Feature kickstart:
  + Make optional RAID modules non-mandatory.
- Feature uki:
  + Fix kernel image lookup.
- Build:
  + Add an option to enable LTO.
- Misc:
  + Update libshell to v0.6.0.

* Wed Sep 16 2026 Michael Shigorin <mike@altlinux.org> 2.59.0-alt2
- Introduce clevis, zfs knobs (on by default).

* Mon Jul 20 2026 Anton Midyukov <antohami@altlinux.org> 2.59.0-alt1
- Feature usb-storage:
  + Detect UAS backed devices.
- Feature uki:
  + Add device-tree autoselection support.
- Feature iscsi:
  + Replace ISCSI_TARGET_LUN with ISCSI_TARGET_GROUP variable.

* Sat Jun 13 2026 Anton Midyukov <antohami@altlinux.org> 2.58.0-alt2
- guestfs: remove dependencies on reiserfsprogs.

* Mon Apr 27 2026 Anton Midyukov <antohami@altlinux.org> 2.58.0-alt1
- Feature nvmf:
  + Added initial NVMe over Fabrics root support.
  + Added support for NVMe/TCP discovery and connection from the kernel
    command line.
  + Added support for NBFT, static nvme-cli configuration, Fibre Channel
    autodiscovery, RDMA, FC, and VLAN-related boot setups.
  + Moved NVMe fabrics guessing into the NVMf feature so fabrics roots
    enable the runtime feature automatically.
  + Added common NVMe/FC HBA drivers and event handling for FC discovery.
- Feature runtime:
  + Added delayed uevent queue events.
  + Added queue timer helper APIs for retry and timeout handling.
  + Switched Btrfs and mdraid member discovery delays to the common queue
    timeout API.
  + Added ueventctl for inspecting and controlling uevent queue state.
- Documentation:
  + Added missing feature documentation.
  + Added uevent queue design rules.
- Tools:
  + Unified fake command overrides for guess scripts and replay fixtures.

* Thu Apr 09 2026 Anton Midyukov <antohami@altlinux.org> 2.57.0-alt3
- Add upstream commits:
  + clevis: add feature for TPM2-based LUKS unlock.
  + luks: try clevis unlock before prompting for passphrase.
  + luks: try clevis unlock before prompting for passphrase.
  + clevis: auto-enable feature for bound LUKS devices.
  + testing: add clevis guess.
- New subpackage make-initrd-clevis.

* Thu Mar 19 2026 Anton Midyukov <antohami@altlinux.org> 2.57.0-alt2
- Add upstream commit:
  + Add multi-device (RAID) boot support.

* Thu Feb 12 2026 Anton Midyukov <antohami@altlinux.org> 2.57.0-alt1
- Feature acpica:
  + Added a new feature for ACPI table upgrade.
  + Added auto-detection (guess/acpica) to include ACPI update data when
  needed.
- Feature luks-nuker:
  + Added a new feature for secure wiping of encrypted partitions.
  + Integrated with dialog helpers for interactive scenarios.
- Feature nfsroot:
  + Fixed nfsroot=auto handling (typo bugfix), restoring expected auto mode
  behavior.
- Feature sshfsroot:
  + Fixed sshfsroot=auto handling (typo bugfix), restoring expected auto
  mode behavior.
- Feature runtime (root=SOURCE):
  + Fixed root=SOURCE=* processing bug caused by typo.
  + Improved reliability of boot source mounting for affected setups.

* Mon Jan 19 2026 Ilya Kurdyukov <ilyakurdyukov@altlinux.org> 2.56.0-alt2
- e2k build fix

* Thu Nov 13 2025 Anton Midyukov <antohami@altlinux.org> 2.56.0-alt1
- - Feature mdadm:
  + Workaround for the error in determining the RAID device in use.
  + Added another mechanism for determining dependencies in raid devices.
- Feature guess-nvme:
  + The feature adds the ability to search and add nvme devices.
- Feature fsck:
  + Add fsck arguments support.

* Sun Nov 09 2025 Anton Midyukov <antohami@altlinux.org> 2.55.2-alt2
- add upstream fixes:
  + feature/mdadm: Guess modules for raid components
  + feature/guess-nvme: New feature to add nvme modules

* Thu Oct 16 2025 Anton Midyukov <antohami@altlinux.org> 2.55.2-alt1
- Feature add-modules:
  + Make crc32-generic optional.
  + Implicit dependencies should not be mandatory.
- Feature pipeline: Allow to mount latest version of image.

* Fri Sep 26 2025 Anton Midyukov <antohami@altlinux.org> 2.55.1-alt5
- add upstream patch:
  + feature/modules-virtio: Fix symbol filter (Closes: 56149)

* Thu Sep 25 2025 Anton Midyukov <antohami@altlinux.org> 2.55.1-alt4
- add runtime dependency on cpio (Closes: 56148)

* Mon Sep 22 2025 Anton Midyukov <antohami@altlinux.org> 2.55.1-alt3
- guess/device-tree: fix typo in the variable name "modalias" (Closes: 56085)

* Mon Sep 15 2025 Anton Midyukov <antohami@altlinux.org> 2.55.1-alt2
- add upstream patch:
  + feature/runtime: Check and create the necessary device files (Closes: 55834)

* Sun Aug 10 2025 Anton Midyukov <antohami@altlinux.org> 2.55.1-alt1
- Feature fsck:
  + Split fsck arguments. fsck.f2fs enters an infinite loop with the
    combination of arguments -py, but if separated into -p and -y, it
    works normally.
- Feature plymouth:
  + Fix syntax error in rules.mk.
- Misc:
  + Improved performance of string quoting for splitting it into
    separate arguments without executing any possible shell code in it.

* Sat Aug 09 2025 Anton Midyukov <antohami@altlinux.org> 2.55.0-alt4
- add upstream patch:
  + Improve quoting performance

* Fri Aug 08 2025 Anton Midyukov <antohami@altlinux.org> 2.55.0-alt3
- add upstream patch:
  + feature/plymouth: Fix syntax error

* Thu Aug 07 2025 Anton Midyukov <antohami@altlinux.org> 2.55.0-alt2
- add upstream patch:
  + feature/fsck: Split fsck arguments

* Thu Jul 24 2025 Anton Midyukov <antohami@altlinux.org> 2.55.0-alt1
- new version (2.55.0) with rpmgs script

* Wed Jun 25 2025 Anton Midyukov <antohami@altlinux.org> 2.54.0-alt1.1
- Allow to use losetup not from busybox

* Wed Jun 25 2025 Anton Midyukov <antohami@altlinux.org> 2.54.0-alt1
- Feature runtime:
  + Add boot option to preload kernel modules.
  + Add boot option to blacklist some kernel modules.
  + Use own utility to switch root.
- Feature runtime-compressed-fs:
  + This feature introduces support for building a compressed initramfs
    to significantly reduce memory usage during system boot.
- Guess device-tree:
  + This feature scans the device tree [1] for compatible nodes and
    determines which kernel modules are required for the current
    hardware.
- Guess loaded-modules:
  + Drop this guess feature. This feature was needed as a workaround to
    the problem of not being able to parse Device Tree (DT).

* Mon Apr 28 2025 Anton Midyukov <antohami@altlinux.org> 2.53.0-alt1
- Build System:
  + Add the ability to compile and work with musl system library.
  + Add gentoo to the list of supported distributions.
  + Enable Large-file support (LFS).
  + Disable some busybox features when compiling with musl.
  + Move runtime to features. From a packaging standpoint, the initrd
    core files are no different from the data in the features.
- Guess:
  + Add the ability to add optional modules.
- Guess loaded-modules:
  + Add more directories with kernel modules.
  + Consider modules as optional. Modules that feature adds may not be
    present in the new kernel.
- Feature modules-sbc:
  + Add clk, power/supply directories. Some single-board PCs use modules
    from these directories.

* Fri Apr 18 2025 Anton Midyukov <antohami@altlinux.org> 2.52.0-alt2
- add upstream patches:
  + modules-sbc: add clk, power/supply directories
  + guess/loaded-modules: add more directories with kernel modules
  + modules-sbc: Specify more precisely the location
  + guess/loaded-modules: Consider modules as optional
  + guess: Add the ability to add optional modules

* Tue Apr 15 2025 Anton Midyukov <antohami@altlinux.org> 2.52.0-alt1
- Feature add-udev-rules:
  + Handle special case of module loading from udev rules.
  + Handle the situation of calling insmod from the rules.
- Guess touchscreen:
  + Fix the interpretation of the value in properties.
- Guess loaded-modules:
  + This feature tries to take into account loaded modules for some
    architectures (arm*, riscv*, aarch64).
- Misc:
  + Generate ld.so.conf config for initrd.
  + Changes related to preparation for porting to musl.
  + Workaround for findmnt from util-linux 2.41.

* Sun Feb 23 2025 Anton Midyukov <antohami@altlinux.org> 2.51.0-alt1.1
- add upstream patch:
  "guess/touchscreen: Fix the interpretation of the value in properties"
  (Closes: 53181)

* Tue Jan 21 2025 Alexey Gladkov <legion@altlinux.ru> 2.51.0-alt1
- Feature kickstart:
  + Allow to disable kickstart from cmdline.
  + Fix specifying label for f2fs.
  + Add mkfs for f2fs filesystem if needed.
  + Add crc32-generic for f2fs.
  + Add more nls modules for vfat kernel module.
- Feature pipeline:
  + Add ability to check gpg signatures for mounted files in pipeline.
- Feature ucode:
  + Fix the dependency on compress.
- Feature compress:
  + Attempt to detect and use the number of physical CPU cores.
- Misc:
  + Update libshell to v0.4.13 .
  + Update busybox to 1.37.0 .

* Mon Dec 23 2024 Alexey Gladkov <legion@altlinux.ru> 2.50.0-alt1
- New features:
  + New feature to add block device modules.
  + New feature to add MD modules.
  + New UKI feature to create a Unified Kernel Image which can be booted
    directly from UEFI firmware.
- Feature kickstart:
  + Add alias /dev/root. This will allow to create images with a file system
    with an arbitrary uuid without running make-initrd.
  + Add increasing filesystems (ext4, xfs, f2fs) along with the partition change.
  + Rewrite block devices detection.
  + Fix work with busybox (use wrapper readlink-e).
- Feature add-modules:
  + Add workaround to add crc32 for f2fs.
- Feature fsck:
  + Add workaround for altlinux where fsck has non upstream compatible options.
- Misc:
  + make-initrd: Reorder arguments and make variables in the command line.
  + initrd-put: Extend the mechanism for ignoring elf_dlopen dependencies.
  + initrd-put: Ignore "archive" feature in libsystemd-shared.so by default.
  + Search kernel System.map in the /lib/modules/<kver>.
  + Search kernel config in the /lib/modules/<kver>.

* Wed Aug 14 2024 Alexey Gladkov <legion@altlinux.ru> 2.49.0-alt1
- Feature luks-unl0kr:
  + Feature adds the ability to use unl0kr. unl0kr is framebuffer-based
    disk unlocker for the initramfs based on LVGL.
- Feature luks:
  + Move the password request functionality to a separate feature
    (dialog). This allows to hide implementation details and simplify
    the code.
- Feature network:
  + Add support of infiniband network mac addresses.
  + Add tests for cmdline parser.
- Guess subsystem:
  + Add guessing touchscreen modules.
  + Fix a false positive guess in the luks, lvm, multipath features (ALT#51073).
- Utilities:
  + depinfo: Add support of weak dependencies. A new dependency type has
    been added since kernel v6.11-rc3.
- Misc:
  + bug-report: Choose better compression method.

* Sun Jul 21 2024 Alexey Gladkov <legion@altlinux.ru> 2.48.1-alt1
- Utilities:
  + initrd-put: Fix hang if soname is not found.

* Sat Jul 13 2024 Alexey Gladkov <legion@altlinux.ru> 2.48.0-alt1
- Utilities:
  + initrd-put: Add support of elf dlopen metadata. The systemd-256 has
    switched to dynamic use of dependencies.

* Sat Jun 22 2024 Alexey Gladkov <legion@altlinux.ru> 2.47.0-alt1
- Do not ignore an errors when copying files to initramfs (ALT#50483).

* Thu May 23 2024 Alexey Gladkov <legion@altlinux.ru> 2.46.0-alt1
- Runtime:
  + Fix output in quiet=1 mode.
  + Fix output in rdlog=console mode.
  + Do not show the error that it is impossible to set the log level.
  + Allow setting specific array elements in cmdline if the option
    assumes an array.
- Feature plymouth:
  + Fix plymouth showing when drm is not ready yet.
- Feature pipeline:
  + mountfs: Add an optional parameter mountfs-opts= to specify mount
    options.

* Mon Apr 22 2024 Anton Midyukov <antohami@altlinux.org> 2.45.0-alt2.1
- fix plymouth showing, when drm is not ready (ALT#50076)
- udev: do not show the error that it is impossible to set the log level.

* Wed Apr 17 2024 Alexey Gladkov <legion@altlinux.ru> 2.45.0-alt2
- Fix quiet mode (ALT#50053).

* Tue Apr 16 2024 Alexey Gladkov <legion@altlinux.ru> 2.45.0-alt1
- New version (2.45.0).
- Runtime:
  + Rewrite ueventd-mounts.
  + Remove initlog utility.
- Feature bcache:
  + New feature allows boot from bcache block device.
- Feature network:
  + Read also siaddr and wins DHCP-options.

* Thu Mar 07 2024 Alexey Gladkov <legion@altlinux.ru> 2.44.0-alt2
- Avoid unmets on e2k.

* Mon Feb 26 2024 Alexey Gladkov <legion@altlinux.ru> 2.44.0-alt1
- New version (2.44.0).
- Feature plymouth:
  + Stop plymouth before running rdshell (ALT#49492).
  + Do not start plymouth if using rdshell.
- Runtime:
  + Try to load efivarfs before mount (ALT#49491).
- Misc:
  + Improve bug-report generation.
  + Rewrite mi-bug-report.

* Tue Feb 13 2024 Alexey Gladkov <legion@altlinux.ru> 2.43.0-alt2
- Feature plymouth:
  + Fix unbound variable PLYMOUTH_LIBDIR.

* Wed Feb 07 2024 Alexey Gladkov <legion@altlinux.ru> 2.43.0-alt1
- New version (2.43.0).
- Feature overlayfs:
  + New feature to take lowerdirs into account.
- Feature guestfs:
  + Add gost checksum utilities.
- Feature pipeline:
  + Add dependency on additional utilities.
  + Register ping= cmdline parameter.
- Feature lkrg:
  + Fix LSM header for service (ALT#49219).
- Feature multipath:
  + Add plugins directory.
  + Logically separate the multipath and sg3_utils files.
- Feature plymouth:
  + Use the library list to find the plymouth directory.

* Mon Jan 22 2024 Alexey Gladkov <legion@altlinux.ru> 2.42.0-alt1
- New version (2.42.0) (ALT#49122).
- Feature network:
  + Do not add this feature by default (ALT#49123).
- Feature system-glibc:
  + Do not add this feature by default (ALT#49123).
- Feature lkrg:
  + Fix service permissions.
- Remove features:
  + raid, ide-to-scsi, scsi-to-ide, debug-procacct, kbd (ALT#49123).
- Remove spawn-shell.

* Thu Jan 18 2024 Alexey Gladkov <legion@altlinux.ru> 2.41.0-alt1
- New version (2.41.0).
- Feature pipeline:
  + Restrict permissions to directories that can be accessed in the booted
    system. Only root should have access to these directories.
- Feature plymouth:
  + Detect libdir on gentoo.
  + Pack all plymouth modules by default.

* Sat Dec 30 2023 Alexey Gladkov <legion@altlinux.ru> 2.40.0-alt1
- New version (2.40.0).
- Runtime:
  + Do not overwrite logfiles.
  + Add function to pick a console to common library.
- Feature pipeline:
  + getimage: check whether the loop module is loaded before mounting the image.
  + overlayfs: fix delim in overlayfs options.
  + overlayfs: allow to specify mounting parameters.
  + overlayfs: add support the "data-only" lower layers.
  + mountfs: optionally load loop module if needed.
  + ping: Add helper to ping remote host.
  + Add cmdline parameter to limit steps failure.

* Tue Nov 07 2023 Alexey Gladkov <legion@altlinux.ru> 2.39.0-alt1
- New version (2.39.0).
- Feature plymouth:
  + Show splash in synchronous mode to avoid race with plymouth users (ALT#48254).
- Feature fsck:
  + Fix typo in boot variable and fix the FASTBOOT parameter.
- Utilities:
  + initrd-scanmod: Add support for kmod > v30-25-g5c004af.

* Sat Oct 07 2023 Alexey Gladkov <legion@altlinux.ru> 2.38.0-alt3
- Handle changes in kmod >= v31.

* Sat Aug 19 2023 Alexey Gladkov <legion@altlinux.ru> 2.38.0-alt2
- Use really raw output (ALT#47284).

* Thu Aug 17 2023 Alexey Gladkov <legion@altlinux.ru> 2.38.0-alt1
- New version (2.38.0).
- Runtime:
  + Rename monotonic-timestamp -> timestamp.
  + Use boottime instead of monotonic time (ALT#47188).
- Feature dropbear:
  + Mount devpts if not mounted (ALT#47216).
- Guess subsystem:
  + Add device suppliers to initrd (ALT#47045).
- Remove unsupported bootloader feature.

* Mon Jul 24 2023 Alexey Gladkov <legion@altlinux.ru> 2.37.0-alt1
- New version (2.37.0).
- Runtime:
  + Reduce few timeouts.
  + Get rid of localdev polling.
  + Convert rootdelay to service.
  + Drop extender scripts.
  + Drop live-mode.
- Feature zfs:
  + Replace extender script by service.

* Mon Jul 03 2023 Alexey Gladkov <legion@altlinux.ru> 2.36.0-alt1
- New version (2.36.0).
- Disable boot subpackage.
- Move /lib/initrd to %%_libdir/initrd.
- Runtime:
  + Reimplement ueventd, replace polld by uevent queue.
  + Create a shared libinitramfs library with shared code.
  + Use flock-based locking.
  + Rewrite console locking.
  + Add /dev to fstab and mount it as other filesystems.
  + Do not fail if required mountpoint does not exist.
- New feature:
  + Add debug-procacct. The feature is designed to debug the boot process inside
    the initramfs.
- Feature mdadm:
  + Boot from IMSM.
  + Put mdmon if external metadata detected.
- Feature system-glibc:
  + Do not hardcode min_uid/min_gid values.
- Utilities:
  + udev-rules: Add more udev rule checks.

* Thu Mar 02 2023 Alexey Gladkov <legion@altlinux.ru> 2.35.0-alt1
- New version (2.35.0).
- Guess subsystem:
  + Do not fail if device filesystem type is swap.
- Misc:
  + Add udev rules parser. This is a new parser that allows you to search for
    syntactic and logical errors. It also allows you to more accurately
    btain information from the rules.

* Mon Jan 09 2023 Alexey Gladkov <legion@altlinux.ru> 2.34.0-alt2
- guess: Do not fail if device filesystem type is swap (ALT#44828).

* Thu Dec 29 2022 Alexey Gladkov <legion@altlinux.ru> 2.34.0-alt1
- New version (2.34.0).
- Feature guestfs:
  + Add programs used by libguestfs (thx Egor Ignatov).
  + Add raid modules and udev rules (thx Egor Ignatov).
  + Config guestfs.mk.example: remove features already required by guestfs (thx Egor Ignatov).
  + Feature moved into subpackage because it has many external dependencies.
- Feature kickstart:
  + Do not show rsync progress on serial console.
  + Ask mdadm to create device nodes in /dev.
- Misc:
  + Update busybox 1.35.0.

* Mon Dec 05 2022 Alexey Gladkov <legion@altlinux.ru> 2.33.0-alt1
- New version (2.33.0).

* Tue Nov 08 2022 Alexey Gladkov <legion@altlinux.ru> 2.32.1-alt1
- New version (2.32.1).
- mk: do not expand functions out of '$(call ...)' context (ALT#44226).

* Wed Oct 26 2022 Alexey Gladkov <legion@altlinux.ru> 2.32.0-alt1
- New version (2.32.0).
- Runtime:
  + Reduce rootdelay period if all mountpoints are done, but init program is
    missing (ALT#44111).
  + Show proper message if INIT not found.
- Feature luks:
  + Do not overwrite LUKS_CRYPTTAB.

* Thu Oct 20 2022 Alexey Gladkov <legion@altlinux.ru> 2.31.0-alt2
- Feature luks: Do not overwrite LUKS_CRYPTTAB (ALT#44073).

* Thu Oct 06 2022 Alexey Gladkov <legion@altlinux.ru> 2.31.0-alt1
- New version (2.31.0).
- Runtime:
  + Check more carefully for the presence of the INIT= inside new root partition.
- Feature kickstart:
  + Start all luks after partitioning.
  + Add simple reqpart that automatically creates partitions required by your
    hardware platform.
  + Add part --fstype=efi to create EFI partition with custom mountpoint.
  + Add --hibernation option to part/logvol/raid commands.  This option can be
    used to automatically determine the size of the swap partition big enough
    for hibernation.
  + Add support for fat/vfat filesystem.
  + Add support for zstd/lz4-compressed tarballs in liveimg.
- Feature qemu:
  + Try to add e1000e module.
- Feature network:
  + Fix permissions of /etc/resolv.conf (ALT#43929).
- Misc:
  + Relax check of /usr. This will allow to migrate the filesystem to /usr.

* Wed Sep 28 2022 Alexey Gladkov <legion@altlinux.ru> 2.30.0-alt2
- Enable iscsi subpackage.

* Tue Sep 27 2022 Alexey Gladkov <legion@altlinux.ru> 2.30.0-alt1
- New version (2.30.0).
- Feature kickstart:
  + Close luks partition if we need to change partition table.
  + Add information about what command is being executed.
- Feature rootfs:
  + Create fstab more carefully.
- Feature ucode:
  + Change path in the archive.
- Feature multipath:
  + Add more rules and utils for FC multipath.
- Drop buildinfo feature.
- Misc:
  + Detect separate /usr partition (merged-usr).
  + Generate wiki from Documentation.

* Fri Sep 09 2022 Alexey Gladkov <legion@altlinux.ru> 2.29.0-alt1
- New version (2.29.0).
- Runtime:
  +  Remove shell service.
- Feature pipeline:
  + Give resume a chance to run.
  + Add wait-resume step.

* Wed Aug 31 2022 Alexey Gladkov <legion@altlinux.ru> 2.28.0-alt1
- New version (2.28.0).
- Disable iscsi subpackage.
- Feature lkrg:
  + Support for LKRG v0.9.3-43-g49a3117.
- Feature pipeline:
  + Remove standalone daemon.
- Runtime:
  + Make log messages more readable.
  + Wait until the resume is processed.
- Misc:
  + Add more integration tests.

* Mon Jul 11 2022 Alexey Gladkov <legion@altlinux.ru> 2.27.2-alt1
- New version (2.27.2).
- Feature luks:
  + Get rid of LUKS_ALL_CRYPTTAB. The LUKS_ALL_CRYPTTAB variable was needed
    until the autodetect worked (ALT#43188).

* Fri Jul 08 2022 Alexey Gladkov <legion@altlinux.ru> 2.27.1-alt1
- New version (2.27.1).
- Feature luks:
  + Fix typo and use keyfile if exists (ALT#43056).
  + Add more documentation.

* Wed Jul 06 2022 Alexey Gladkov <legion@altlinux.ru> 2.27.0-alt1
- New version (2.27.0).
- Feature luks:
  + Add crypttab support (ALT#43056).
  + Try to remember the uuid of the luks device and automatically add it
    to crypttab.
  + Use luks.keys if the file is already in the initramfs (ALT#42987).
- Feature kickstart:
  + Use /proc/devices to detect sd and virtblk block devices.
- Feature locales:
  + Read system-wide locales.
- Utilities:
  + initrd-ls: Fix infinite loop when unpacking zstd.
  + initrd-put: Add option to exclude files by pattern.
  + initrd-scanmod: module must satisfy all the rules from the ruleset.
  + mkinitrd-make-initrd: Fixed misprint, make-initrd can be found now.
  + make-initrd: Enforce absolute path in TMPDIR (ALT#42322).
- Misc:
  + Check bzip2 library as the last chance for detection if there is no
    bzip2.pc.

* Mon Mar 28 2022 Alexey Gladkov <legion@altlinux.ru> 2.26.0-alt3
- Fix how the initrd-scanmod utility applied filtering rules.

* Wed Mar 16 2022 Alexey Gladkov <legion@altlinux.ru> 2.26.0-alt2
- Feature locales: Read system-wide locales.

* Mon Mar 07 2022 Alexey Gladkov <legion@altlinux.ru> 2.26.0-alt1
- New version (2.26.0).
- Runtime:
  + Show a message if the root is not found for more than 15 seconds (ALT#42016).
- New fearure:
  + Add locales feature. The feature adds locales and translations of utilities.
- Feature ucode:
  + Don't throw an error if no cpu updates are found for intel.
  + Fix firmware definition for amd cpu (ALT#41878).
- Feature raid:
  + Remove feature due to deprecation.
- Feature cleanup:
  + Allow to delete temporary files of features.
- Utilities:
  + initrd-ls, initrd-extract: Fix use-after-free if cpio is empty.
  + replace: Replace utility with bash builtins.
- Misc:
  + By default show only summary about the build of image.
  + Generate content of sysconfig files.
  + Add more unit tests.

* Wed Feb 16 2022 Alexey Gladkov <legion@altlinux.ru> 2.25.0-alt2
- Feature ucode: Don't throw an error if no cpu updates are found
  for intel (ALT#41960).

* Mon Feb 14 2022 Alexey Gladkov <legion@altlinux.ru> 2.25.0-alt1
- New version (2.25.0).

* Tue Sep 28 2021 Alexey Gladkov <legion@altlinux.ru> 2.24.0-alt2
- add-udev-rules: Always add system rules.

* Tue Sep 21 2021 Alexey Gladkov <legion@altlinux.ru> 2.24.0-alt1
- New version (2.24.0).

* Mon Sep 13 2021 Alexey Gladkov <legion@altlinux.ru> 2.23.0-alt2
- Set mtime only for regular files (ALT#40900).

* Sat Sep 11 2021 Alexey Gladkov <legion@altlinux.ru> 2.23.0-alt1
- New version (2.23.0).
- Feature ucode: The absence of the firmware file is not an error (ALT#40790).
- Set mtime of all initramfs files and directories to 01-01-1970 (ALT#40873).

* Mon Aug 16 2021 Alexey Gladkov <legion@altlinux.ru> 2.22.0-alt1
- New version (2.22.0).
- Runtime:
  + ueventd: Process events that were already in the queue before the daemon
    startup. This is a fix initramfs boot if ueventd is started after udevd due
    to dependencies (ALT#40720).
- Feature gpu-drm:
  + Filter enabled and/or connected drm devices (ALT#40708).
- Misc:
  + Fix links in the docs (ALT#40682).

* Sat Aug 14 2021 Alexey Gladkov <legion@altlinux.ru> 2.21.0-alt1
- New version (2.21.0).

* Sun Aug 08 2021 Alexey Gladkov <legion@altlinux.ru> 2.20.1-alt1
- New version (2.20.1).
- Fearure gpu-drm: Drop prefix from output which resulted in an image
  build error (ALT#40667).

* Sat Aug 07 2021 Alexey Gladkov <legion@altlinux.ru> 2.20.0-alt2
- Add missing sshfsroot files.

* Thu Aug 05 2021 Alexey Gladkov <legion@altlinux.ru> 2.20.0-alt1
- New version (2.20.0).
- New subpackage make-initrd-smartcard.

* Tue Jun 29 2021 Alexey Gladkov <legion@altlinux.ru> 2.19.1.4.g9a4a6f814-alt1
- New snapshot (2.19.1-4-g9a4a6f814).

* Mon Jun 21 2021 Alexey Gladkov <legion@altlinux.ru> 2.19.1-alt1
- New version (2.19.1).
- Unblock image generation in the absence of drm modules (ALT#40243).

* Thu Jun 17 2021 Alexey Gladkov <legion@altlinux.ru> 2.19.0-alt1
- New version (2.19.0).
- Add add-udev-rules to the list of dependencies of other features (ALT#40228).
- Check only devices of class PCI_CLASS_DISPLAY_VGA (ALT#40233).

* Tue Jun 08 2021 Alexey Gladkov <legion@altlinux.ru> 2.18.0-alt1
- New version (2.18.0).
- Fix definition of default theme (ALT#40090).

* Tue May 18 2021 Alexey Gladkov <legion@altlinux.ru> 2.17.0-alt1
- Switch from upstream git tree to release tarballs.
- Runtime:
  + Import halt/reboot/poweroff from sysvinit.
  + ueventd: Added the ability to stop processing events in the queue.
  + The stop_daemon should not show stopped pids.
  + Open rdshell by Alt-Uparrow hotkey.
- New feature:
  + kickstart: New feature for automated execution of actions.
- Feature mdadm:
  + Examine only arrays where mountpoints are located (ALT#40005).
- Feature luks:
  + Remove only one new line in plain text key mode.
- Feature lkrg:
  + Add nolkrg and noearlylkrg cmdline options (thx Vladimir D. Seleznev).
- Feature plymouth:
  + Improve portability.
  + Run plymouth helpers only if feature is enabled.
- Utilities:
  + depinfo: Check compression suffixes when looking for firmware (ALT#40006).
  + depinfo: Explore versioned subdirectories in the firmware search.
- Misc:
  + Rewrite tests.

* Mon Apr 12 2021 Alexey Gladkov <legion@altlinux.ru> 2.16.0-alt1
- Runtime:
  + ueventd tries to process events again if it did not work the first time.
  + Move READONLY handle to fstab service.
  + Fix polld service dependency.
- New feature:
  + iscsi: feature adds you to perform a diskless system boot using pxe
  and iSCSI (thx Mikhail Chernonog) (ALT#27354).
- Feature mdadm:
  + md-raid-member handler assume that it has successfully processed all the events.
- Feature pipeline:
  + Use ro,loop options only for a non-device files.

* Tue Apr 06 2021 Alexey Gladkov <legion@altlinux.ru> 2.15.0-alt1
- Runtime:
  + Allow init= to be symlink
  + Fix root=NUMBER
  + Show on console stopped services
  + Make killall messages more informative
- Utilities:
  + initrd-put: Copy absolute symlinks (ALT#39877)
- Misc:
  + Make a compatibility symlink only if the file doesn't exist
  + Create initramfs filesystem structure based on system filesystem
  + Add more documentation

* Tue Mar 30 2021 Alexey Gladkov <legion@altlinux.ru> 2.14.0-alt1
- Feature mdadm:
  + Generate udev rules for guessed raid devices.
- Feature pipeline:
  + Fix possible race in the waitdev.
- Feature network:
  + Always import runtime environment.
- Runtime:
  + Use wrapper around readlink for portability.
  + Use start-stop-daemon from busybox.
  + Udev variables $ID_\* are optional.
  + Add default udev rules.
  + Add support for root=SERIAL=\*.
- Utilities:
  + initrd-put: Handle symlinks in the root directory.
  + initrd-put: Get the canonical path correctly.
  + initrd-put: Set mode and owner after directories creation.
  + depinfo: Do not show an error if softdep is not found.
- Build:
  + Add busybox and libshell as submodules.
- Misc:
  + All make messages should go to stderr.

* Tue Mar 09 2021 Alexey Gladkov <legion@altlinux.ru> 2.13.0-alt1
- Feature guestfs:
  + Add lable utilities (thx Mikhail Gordeev)
- Feature mdadm:
  + Assemble only $MOUNTPOINTS related raids (thx Slava Aseev)
- Runtime:
  + Support root=PARTLABEL= and root=PARTUUID=
- Utilities:
  + depinfo: Show builtin modules hierarchically if --tree specified.
- Misc:
  + Improve man-pages.
  + Add more tests.

* Sat Jan 30 2021 Alexey Gladkov <legion@altlinux.ru> 2.12.0-alt1
- Feature lkrg:
  + Respect kernel version when we check for a kernel module (thx Vladimir D. Seleznev).
- Misc:
  + initrd-put: Properly handle the situation when the copy_file_range is not
    implemented.

* Wed Oct 07 2020 Alexey Gladkov <legion@altlinux.ru> 2.11.0-alt3
- Utilities:
  + initrd-put: Properly handle the situation when the copy_file_range is not implemented

* Tue Oct 06 2020 Alexey Gladkov <legion@altlinux.ru> 2.11.0-alt2
- Feature plymouth:
  + Add missing rpm dependencies
- Utilities:
  + initrd-put: Fix handling of previous directories

* Mon Oct 05 2020 Alexey Gladkov <legion@altlinux.ru> 2.11.0-alt1
- Feature luks:
  + Decrypt using plymouth if present (thx Oleg Solovyov) (ALT#38934, ALT#34634)
  + Run luks handler after mountdev
- Feature multipath:
  + Add service file and multipathd (ALT#38461)
- Feature plymouth:
  + Add missing label plugin (thx Oleg Solovyov)
  + Include fonts (thx Oleg Solovyov)
- Runtime:
  + Add rdlog=console boot parameter to send all log messages to the /dev/console
  + Check bootable conditions after each uevend handler
- Misc:
  + Replace initrd-cp by initrd-put

* Thu Sep 10 2020 Alexey Gladkov <legion@altlinux.ru> 2.10.0-alt1
- New feature:
  + Add lkrg feature to preload lkrg module (thx Vladimir D. Seleznev)
- Feature fsck:
  + Show more friendly message
  + Do not check swap
- Feature network:
  + Fix synchronization service
  + Fix generation network config from cmdline
- Feature pipeline:
  + Show an error if the previous step is used which did not exist
  + Run handlers as separate programs
- Feature guestfs:
  + Add file utility (thx Mikhail Gordeev)

* Mon Jul 27 2020 Alexey Gladkov <legion@altlinux.ru> 2.9.0-alt1
- Feature changes:
  + guestfs: Add mke2fs utility
- Utilites:
  + create-initrd: Use bash array to calculate list of files and directories
- Misc:
  + Use bash for scripting
  + Show only actually included features
  + Refactor feature dependencies

* Sun Jul 19 2020 Alexey Gladkov <legion@altlinux.ru> 2.8.3-alt1
- Misc:
  + Guess root: Show device name only
  + tests: Add test for btrfs with subvol

* Mon Jul 13 2020 Alexey Gladkov <legion@altlinux.ru> 2.8.2-alt1
- Feature changes:
  + add-modules: Put MODULES_PRELOAD into the modules-preudev (thx Gleb F-Malinovskiy)
  + add-modules: Fix kmodule.deps.d execution (ALT#38696)
- Utilities:
  + bug-report: Fix device list
  + depinfo: Do not stop on error (ALT#38698)
  + depinfo: Add option to read names from the file
- Misc:
  + Change the priority of directories when copying to an image

* Tue Jul 07 2020 Alexey Gladkov <legion@altlinux.ru> 2.8.1-alt2
- Moved the guess/ucode directory to the appropriate package (ALT#38684).

* Sun Jul 05 2020 Alexey Gladkov <legion@altlinux.ru> 2.8.1-alt1
- Feature changes:
  + fsck: Always add fsck utilities
- Utilities:
  + make-initrd: Fix --boot=DIR option

* Fri Jul 03 2020 Alexey Gladkov <legion@altlinux.ru> 2.8.0-alt1
- Feature changes:
  + guestfs: Add findfs utility
  + guestfs: Use patterns for utilities
  + guestfs: Add gdisk and sgdisk
  + btrfs: Add all devices in the btrfs
  + network: Add service network-up
- Utilities:
  + Add md_run utility from kinit-utils
  + Add nfsmount utility from kinit-utils
  + Add resume utility from kinit-utils
  + Add runas utility
- Misc:
  + Use autoconf
  + Replace build system
  + Add PUT_FEATURE_PROGS_WILDCARD
  + Refactor features rules
  + Drop bootsplash feature
  + Do not show module dependencies in the guessed config

* Fri May 29 2020 Alexey Gladkov <legion@altlinux.ru> 2.7.0-alt1
- New feature:
  + Add sysfs-dma feature to detect dependence on dma by sysfs
  + Add pipeline as an alternative way to search for root
  + Add fsck feature to check filesystem before mount
- Feature changes:
  + virtio-pci: Feature renamed to sysfs-virtio-pci
  + network: Fix cmdline params hack
  + network: preserve iface macaddress
  + nfsroot: Use network feature
- Runtime changes:
  + Export information about configured devices
  + Allow to put the rootdelay on pause
- Misc:
  + Move docs to Documentation
  + Improve documentation
  + Add utility for inspecting bug reports
  + Guess root device based on bug report

* Sun Apr 05 2020 Alexey Gladkov <legion@altlinux.ru> 2.6.0-alt1
- Utilities:
  + make-initrd: Allow to guess modules for any directory
- Misc:
  + Do not use /boot directly
  + Add timestamps to messages
  + Add modules.builtin.modinfo into the initramfs
  + Simplify MOUNTPOINTS processing
  + Allow to use MOUNTPOINTS not only for mount points

* Fri Mar 06 2020 Alexey Gladkov <legion@altlinux.ru> 2.5.0-alt1
- Feature changes:
  + kbd: Reimplement feature
  + mdadm: Try to make problem array writable
  + mdadm: Run mdadm -IRs only once if needed
  + mdadm: Allow to use custom mdadm.conf
  + mdadm: Wait a certain time after the appearance of the raid
    member before starting the degraded raid
  + luks: Allow to skip keydev in the luks-key= and in the /etc/luks.keys
  + usb: Add more usb modules and make them optional
- Misc:
  + guess: Add guessing drm modules
  + Use MODULES_TRY_ADD for hardcoded module lists

* Wed Jan 22 2020 Alexey Gladkov <legion@altlinux.ru> 2.4.0-alt1
- Feature changes:
  + luks: Add essiv for kernel >= 5.4.0
- Runtime changes:
  + Ignore subdirectories in the handlers directory
  + Remove obsolete debug rules
- Utilities:
  + initrd-cp: Use own helper instead of the file utility
  + depinfo: Add modules.builtin.modinfo support
- Misc:
  + Make kernel version check more human readable
  + Add helpers to compare kernel version
  + Add testsuite
  + add-module-pattern: Create tempdir in proper place

* Fri Nov 08 2019 Alexey Gladkov <legion@altlinux.ru> 2.3.0-alt1
- New feature:
  + network: New feature to configure network interfaces in initrd.
- Feature changes:
  + kbd: Configure console fonts if KMS is enabled
  + kbd: Use udev to setup font and keymap
  + kbd: Add guess-script
- Runtime changes:
  + Allow negative values in cmdline parameters
  + Rewrite network configuration
  + Allow to continue boot process after rdshell
  + Re-implement ueventd in shell
  + Allow more than one pre/post script for service
  + Allow run script before and after each service
- Utilities:
  + depinfo: Ignore files in current directory if the argument does
    not look like module name

* Thu Jul 25 2019 Alexey Gladkov <legion@altlinux.ru> 2.2.12-alt1
- Runtime changes:
  + Add /etc/sysconfig/init
  + Change activation of emergency console
  + rc.sysexec: Fix verbosity
  + simplify killall code
  + Do not print non-error messages if the 'quiet' parameter is
    specified
- Feature changes:
  + plymouth: Handle ImageDir
  + kbd: Rework feature
  + kbd: Add gzip/bzip2/xz if files are compressed

* Fri Jul 19 2019 Gleb F-Malinovskiy <glebfm@altlinux.org> 2.2.11-alt1
- Runtime changes:
  + Fix optional check for preloaded modules (thx Alexey Gladkov)
  + Run depmod if rd.depmod=y specified (thx Alexey Gladkov)
  + To generate fstab also read /etc/fstab.d/*.conf (thx Alexey Gladkov)
  + Fix panic=0 parameter (thx Alexey Gladkov)
  + Convert number parameter to number (thx Alexey Gladkov)
  + Do not stop process cmdline parameters on error (thx Alexey Gladkov)
  + Create /.initrd if necessary (thx Alexey Gladkov)
  + Do not umount /proc (thx Alexey Gladkov)
  + init waits for childs (thx Alexey Gladkov)
  + init do not use grep (thx Alexey Gladkov)
  + boolean variable with no value means it is set (thx Alexey Gladkov)
- Utilities:
  + initrd-cp: Ignore source file if file is already present in
    destination (thx Alexey Gladkov)
  + initrd-cp: parse ldd output more tolerant to the format (thx Alexey Gladkov)
- Feature changes:
  + multipath: Use patterns to add scsi_dh* modules (thx Alexey Gladkov)
  + plymouth: make drivers/char/agp module pattern optional
  + add-module: ignore missing module patterns too when --optional
    is passed
  + qemu: mark all added modules as optional
  + add-modules: add MODULES_TRY_ADD parameter for optional modules

* Sat Feb 16 2019 Alexey Gladkov <legion@altlinux.ru> 2.2.10-alt1
- New:
  + Add wrapper for udevd --version

* Thu Jan 31 2019 Alexey Gladkov <legion@altlinux.ru> 2.2.9-alt1
- Utilities:
  + Replace /sys by SYSFS_PATH
  + Allow to specify the modules or patterns in /lib/modules/KVER
    directory

* Thu Jan 24 2019 Alexey Gladkov <legion@altlinux.ru> 2.2.8-alt1
- Runtime changes:
  + Add service to handle x-mount-source mountpoints
- Utilities:
  + Builtin module may differ by name from the string being
    searched for.

* Tue Jan 22 2019 Alexey Gladkov <legion@altlinux.ru> 2.2.7-alt1
- Runtime changes:
  + Exclude some shell variables from the original environment
  + Allow mount anything as root from cmdline
  + Log network events
- Utilities:
  + depinfo: Add support for kernel builtins

* Fri Dec 21 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.6-alt1
- Feature changes:
  + guestfs: Do not always turn off other features

* Thu Dec 20 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.5-alt1
- Feature changes:
  + mdadm: Make /etc/mdadm.conf optional
  + guestfs: Show commmand before output
- New:
  + add guestfs feature (thx Alexey Shabalin)

* Mon Oct 08 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.4-alt1
- Feature changes:
  + plymouth: Add uaccess and seat rules without logind calls

* Mon Oct 01 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.3-alt1
- Utilities:
  + initrd-cp: Fix definition of filetype and reading the symlink

* Tue Sep 25 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.2-alt1
- Feature changes:
  + plymouth: Plymouth requires udev
  + Revert "plymouth: Do not hardcode tty"

* Mon Sep 24 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.1-alt1
- Add more requires
- Feature changes:
  + kbd: Fix path to consolefonts (ALT#35427)

* Tue Sep 18 2018 Alexey Gladkov <legion@altlinux.ru> 2.2.0-alt1
- Plymouth feature changes:
  + Do not hardcode tty
  + Fix service requires
- QEMU feature changes:
  + Add OF-based guess method (thx Sergey Bolshakov)
- Ucode feature changes:
  + Fix unbound function
- modules-nfs feature changes:
  + Fix pattern set
- Utilities:
  + initrd-cp: Speed up
  + make-initrd: Do not check uid if --no-check specified
  + Do not ignore error if no pattern is found
  + Add KERNEL_MODULES_DIR and remove hardcode value
  + Add /lib/udev/edd_id if exists
  + Do not hardcode LIBNAME, use getconf instead (thx Sergey Bolshakov)

* Fri Jul 27 2018 Aleksei Nikiforov <darktemplar@altlinux.org> 2.1.2-alt1
- Improve compatibility with bash-4.4

* Thu May 17 2018 Alexey Gladkov <legion@altlinux.ru> 2.1.1-alt1
- Runtime changes:
  + Move functions that check real root existance into common place
  + Check and run /sbin/init-bin for backward compatibility
  + Always generate /etc/fstab

* Tue May 15 2018 Alexey Gladkov <legion@altlinux.ru> 2.1.0-alt1
- Runtime changes:
  + Remove sysvinit binary
  + Add service for emergency shell
  + Allow to customize mount options for /sys, /run
- New feature:
  + system-glibc to add additional glibc components
  + Add modules-crypto-user-api feature that contains userspace
    crypto API modules
- LUKS feature changes:
  + Fix luks2 configuration
- Ucode feature changes:
  + Make compress dependency optional
  + Remove debug
- Other fixes:
  + Fix module-* dependencies
- add-deps-ext4: Remove libcrc32c dependency
- Reduce the number of put-file calls

* Wed May 02 2018 Alexey Gladkov <legion@altlinux.ru> 2.0.10-alt2
- Remove build dependence, which was too heavy for not primary platforms.

* Tue May 01 2018 Alexey Gladkov <legion@altlinux.ru> 2.0.10-alt1
- Runtime changes:
  + Fix printf format string
- New feature:
  + Add modules-nfs feature that contains a set of NFS modules
  + Add modules-virtio feature that contains a set of virtio modules
- Ucode feature changes:
  + Fix syntax error
- New:
  + build: Add shell scripts verification using shellcheck
  + build: Move common targets on top level

* Mon Apr 30 2018 Alexey Gladkov <legion@altlinux.ru> 2.0.9-alt1
- Ucode feature changes:
  + Allow specify cpu vendor, cpu family and put all microcode
    into image
- Utilities:
  + depinfo: Fix firmware showing

* Sun Apr 29 2018 Alexey Gladkov <legion@altlinux.ru> 2.0.8-alt1
- Add wrapper to read modalias with and without new line at the end.
- Add new way to add kernel modules into initramfs.
- Add new way how to put programs into initrd.
- Add hidden ext4 dependency (ALT#34865).
- Output information about image size.
- Require kinit-utils >= 1.5.25-alt5 (ALT#34457).
- Runtime changes:
  + Add timeout after all events to avoid race conditions.
  + Allow parameter to have more than one name in /proc/cmdline.
  + Load kernel parameters from all system configuration files.
- LUKS feature changes:
  + Make luks-dev an array.
- Ucode feature changes:
  + Add optional dependency to compress feature.
- Utilities:
  + depinfo: Add softdeps to dependencies.
- Command arguments:
  + make-initrd: Check for unknown features in config.
  + bug-report: Improve bug report creation.
  + bug-report: Add kernel modules dependencies.
- New:
  + Add modules-filesystem feature.
  + Add modules-network feature.
- Old:
  + Remove lxc feature.

* Fri Jan 12 2018 Alexey Gladkov <legion@altlinux.ru> 2.0.7-alt1
- Add initrd-extract to split initramfs.
- Add feature to save information about generated initramfs.
- Feature make-initrd-ucode requires cpio (ALT#34270).
- LUKS feature changes:
  + Add luks-ignore option (thx Vladimir D. Seleznev).
  + Add luks-discard option (thx Vladimir D. Seleznev).
  + Add support for xts blockcipher (thx Vladimir D. Seleznev).
  + Add luks-key-format option.

* Wed Nov 29 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.6-alt1
- Fix rootonly cmdline parameter.
- Fix handling of multiple mountpoints.
- sort-lsb: Add X-Start-Before support.
- luks:
  + Fix the password request (ALT#34257).

* Sat Nov 11 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.5-alt1
- Replace parser of /proc/cmdline parameters (ALT#33712).
- Fix unbound variables cpu_vendor cpu_family (ALT#34117).

* Sat Apr 29 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.4-alt3
- Move halt, replace and showenv from kinit-utils.
- luks:
  + Revert gpg support
  + Fix keyfile support

* Wed Apr 19 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.4-alt2
- Fix permissions for /lib/uevent/filters/debug (ALT#33395)

* Wed Apr 19 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.4-alt1
- initrd-cp:
  + Remove existing destination file before copy
- luks:
  + Add access to console
  + Add gpg encryption for keyfile
- initrd:
  + Do not mount /dev/pts (ALT#32068)

* Tue Mar 28 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.3-alt3
- Change placement of initramfs helpers.

* Sun Mar 26 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.3-alt2
- Rewrite ueventd.

* Tue Mar 21 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.3-alt1
- Backport patches from make-initrd-0.8.14.
- Rename back to original name.

* Sun Mar 12 2017 Alexey Gladkov <legion@altlinux.ru> 2.0.2-alt1
- Add feature to control access to shell inside initrd.
- Replace put-file by standalone utility.
- ueventd process incoming events more quickly.

* Sun Jul 10 2016 Alexey Gladkov <legion@altlinux.ru> 2.0.1-alt2
- Fix install.

* Mon Jun 27 2016 Alexey Gladkov <legion@altlinux.ru> 2.0.1-alt1
- Add initrd-ls.
- Add ucode feature for early loading microcode.
- Add libnss_* only for target arch (closes: #32180).
- Add documentation (closes: #28967).
- Remove obsolete guess-kbd (closes: #29688).
- Fix compress detection for complex images.

* Mon May 02 2016 Alexey Gladkov <legion@altlinux.ru> 2.0.0-alt1
- New major release (2.0.0).
- Use sysv init in the initramfs.
- Use busybox by default.

* Fri Feb 06 2015 Anton Farygin <rider@altlinux.ru> 0.8.8-alt3
- fixed plymouth rules requires (closes: #30704)

* Fri Feb 06 2015 Anton Farygin <rider@altlinux.ru> 0.8.8-alt2
- removed `--quiet' option for `udevadm settle' (closes: #30156)

* Wed Mar 05 2014 Alexey Gladkov <legion@altlinux.ru> 0.8.8-alt1
- initrd: Remove /run size restriction.

* Tue Oct 08 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.7-alt1
- Add support for mdadm >= 3.3.

* Sun Aug 18 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.6-alt1
- initrd:
  + Do not remove udev database.

* Wed May 29 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.5-alt1
- initrd:
  + Fix runtime message.
  + Remove lo interface before real init execution.

* Wed Mar 20 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.4-alt1
- Add simple syntax check for /etc/os-release.
- Add /dev/{stdin,stdout,stderr,core,fd} to initrd.
- Add crc32c module for libcrc32c.
- depinfo: -D option.
- Fix race condition in plymouthd and plymouth show-splash (thx Anton V. Boyarshinov).

* Mon Feb 25 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.3-alt1
- initrd: Add initrd-release/os-release support.
- guess: Ignore errors when resolve modalias.
- guess/keyboard: Remove obsolete code.

* Thu Feb 21 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.2-alt1
- guess/net: Detect only if GUESS_NET_IFACE specified.

* Mon Feb 18 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.1-alt1
- Rewrite guess modules.
- initrd: Export RD_TIMESTAMP.
- initrd: Fix root=HEX in cmdline (thx Sergey Vlasov and Alex Karpov).

* Fri Jan 25 2013 Alexey Gladkov <legion@altlinux.ru> 0.8.0-alt1
- Add possibility of do not set root=, if the booting on the same
  system as creation of initrd.
- Prevent luks activating on disassembled
  RAID components (thx Anton V. Boyarshinov).
- Add multi-mount implementation.
- Add keyboard feature.
- Add no_luks boot parameter.

* Fri Jul 20 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.9-alt1
- Add qemu feature.
- Add support for udev >= 185.
- Create /run/systemd directory.
- README proofreading (thx Michael Shigorin).
- plymouth: Replace /dev/.systemd by /run/systemd.

* Mon May 14 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.8-alt1
- Fix detection of builtin modules (ALT#27321).
- Add guess-modules option.
- Add --no-depmod option.

* Thu May 10 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.7-alt1
- Fix behaviour in hasher environment (thx Michael Shigorin).

* Sun May 06 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.6-alt1
- Rewrite put-file.
- Add support for libkmod >= 8.
- Add autodetection for raid modules (ALT#27248).
- Better handle builtin modules.

* Thu Apr 19 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.5-alt1
- Ignore cachefile when running blkid (ALT#27229).

* Wed Apr 11 2012 Alexey Gladkov <legion@altlinux.org> 0.7.4-alt1
- Replay all events at system (ALT#27063).
- Add system groups/users to the image.
- Remove debug rule.

* Fri Apr 06 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.3-alt1
- lvm: Fix glob in the event handler (ALT#27120) (thx Evgenii Terechkov, GalaxyMaster).
- raid, mdadm: Remove autodetection modules until it's unknown how to do it right.

* Tue Mar 06 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.2-alt1
- Fix a race condition in queue processing.

* Tue Mar 06 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.1-alt1
- Add initrd-diff utility (thx Evgenii Terechkov).
- Fix lvm and raid filters.

* Wed Feb 22 2012 Alexey Gladkov <legion@altlinux.ru> 0.7.0-alt1
- Add syslog feature.
- Add support for udev >= 180.
- Add the ability to handle multiple moountpoints.
- Add support for the key file in the LUKS module.
- Use /proc/mounts if rootfs not found in /etc/fstab.
- Use own utility to resolve modules, dependencies and firmware
  (don't use alt-specific modprobe option).
- Check builtin modules.
- Run depmod only once.
- initrd:
  + Use logger for messages.
  + Add libc Name Service Switch subsystem.
  + Clear and restore environ.
  + Kill all processes before the start of system init.
  + Simplify plymouth startup.
  + Always handle /run and export info real system.

* Wed Oct 26 2011 Alexey Gladkov <legion@altlinux.ru> 0.6.2-alt1
- Add support for udev >= 174.
- Run depmod before guess.
- Fix man page (ALT#25963).

* Wed Sep 14 2011 Michael Shigorin <mike@altlinux.org> 0.6.1-alt1.1
- NMU: add file to Requires: (ALT#26134).

* Sat Jun 25 2011 Alexey Gladkov <legion@altlinux.ru> 0.6.1-alt1
- Revert "Dont use alt-specific modprobe option"

* Fri Jun 24 2011 Alexey Gladkov <legion@altlinux.org> 0.6.0-alt1
- bug-report: Add proper kernel config.
- Dont use alt-specific modprobe option.
- initrd:
  + Remove hardcoded udev path.
- New:
  + Add mdadm feature.
  + Add DISABLE_FEATURES variable.
  + Add support for compressed kernel modules.

* Fri May 27 2011 Alexey Gladkov <legion@altlinux.ru> 0.5.0-alt1
- initrd:
  + Add the ability to export filesystems other than /dev.
  + Change modules order.
- plymouth:
  + Add systemd > v20 support.
- New:
  + Add systemd support.
  + Add btrfs support (ALT#25593).

* Tue Apr 26 2011 Alexey Gladkov <legion@altlinux.ru> 0.4.6-alt1
- scsi-mode: Add new feature (ALT#25388).
- Fix nfsroot boot scheme.

* Wed Mar 16 2011 Alexey Gladkov <legion@altlinux.ru> 0.4.5-alt3
- initrd: Fix events moving from udev_eventdir to handler_eventdir (ALT#25243).

* Wed Mar 16 2011 Alexey Gladkov <legion@altlinux.ru> 0.4.5-alt2
- udev: Create udev-eventdir befor udev start.
- plymouth: Fix plugin detection errors.

* Wed Mar 16 2011 Alexey Gladkov <legion@altlinux.ru> 0.4.5-alt1
- udev: Restart udev queue before running handlers (thx Kirill A. Shutemov).
- netdev: Initialize 'lo' interface only for network boot.
- Create /dev/kmsg.

* Thu Feb 24 2011 Alexey Gladkov <legion@altlinux.ru> 0.4.4-alt3
- plymouth: until plymouth does it itsself, touch /dev/.systemd/plymouth.

* Tue Feb 08 2011 Alexey Gladkov <legion@altlinux.ru> 0.4.4-alt2
- plymouth: Fix plugin detection errors.
- put-tree: Fix PUT_DIRS.

* Mon Dec 27 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.4-alt1
- put-file: Fix recursion.
- make-initrd: Add --config option.
- bug-report: Add blkid output.

* Tue Dec 07 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.3-alt2
- make-initrd: Fix help message.
- Move /etc/sysconfig/installkernel to bootloader-utils.

* Tue Nov 30 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.3-alt1
- Move /dev into real system.
- Plymouth feature changes:
  + Check /dev/fb0 before creation.
  + Add search of the necessary modules.
  + Remove a file which creates unnecessary dependence.

* Sun Nov 14 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.2-alt1
- More plymouth fixes (thx Anton V. Boyarshinov)
- Use /dev/.initramfs/root instad of /dev/root to avoid name
  collisions (ALT#24526) (thx Kirill A. Shutemov).

* Mon Nov 01 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.1-alt1
- Drop devtmpfs support.
- Fix plymouth plugin detection.

* Thu Oct 28 2010 Alexey Gladkov <legion@altlinux.ru> 0.4.0-alt1
- Add devtmpfs support.
- Add plymouth support (thx Alexey Shabalin).
- Add hooks for rescue shell and for all /init stages.
- Allow to add kernel modules by pattern.
- Fix BLACKLIST_MODULES.
- luks: do not try to handle a device twice (thx Kirill A. Shutemov).

* Sun Sep 19 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.9-alt1
- Search for device name in $DEVLINKS variable (ALT#24082)
- Add raid rules for udev >= 151 (ALT#23884)

* Sun Sep 05 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.8-alt1
- Add multipath subpackage (ALT#24009).
- Fix typo in module name (ALT#24008).
- Fix udev rules for builtin kernel modules (ALT#23985).

* Sun Aug 29 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.7-alt1
- Fix requires.
- Other fixes:
  + Fix guess-config (ALT#23956).

* Sat Aug 28 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.6-alt1
- NFS feature changes:
  + preload modules only if feature enabled.
- LVM feature changes:
  + Disable udev synchronisation.
- New:
  + Add support for udev-161.
  + init: Add debug=1 option.
  + Add multipath support (untested).
  + Add possibility to check whether you need to load the kernel module.
  + Stop uevents processing while we handle arrived uevents to
    avoid race with new uevents generated by handlers.

* Tue Jun 29 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.5-alt1
- bug-report: Add kernel config.
- Detect libusual.

* Fri May 28 2010 Alexey Gladkov <legion@altlinux.org> 0.3.4-alt1
- Show kernel modules list befor image creation.
- Add new features: usb, scsi-to-ide, ide-to-scsi.
- make-initrd: Add --no-checks option.
- allow user to add extra PUT_FILES and PUT_DIRS (thx Vitaly Kuznetsov).

* Fri May 07 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.3-alt1
- init: Reset environment.
- Add config examples.

* Sun May 02 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.2-alt1
- guess: add usb-storage and ub detection (ALT#23342).
- Add texinfo documentation.

* Fri Apr 16 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.1-alt1
- Add protection from overlapping names of images (ALT#23334).
- guess: add module virtio_pci if virtio-pci detected.
- bug-report: store blkid output.
- bug-report: store more info from /proc.
- mkinitrd-make-initrd: Fix kernel version (ALT#23226).
- Fix MODULES_LOAD variable.
- Fix adding firmware.

* Wed Mar 31 2010 Alexey Gladkov <legion@altlinux.ru> 0.3.0-alt1
- Rewrite handling of udev events.
- Fix mounting the root before resume (ALT#23183).
- Fix races in the lvm activation (ALT#23077).

* Wed Mar 10 2010 Alexey Gladkov <legion@altlinux.ru> 0.2.3-alt1
- make-initrd:
  + Add INITRD_WORKDIR variable.
  + Check WORKDIR for 'noexec' mount option.
- guess-root: Ignore comments and empty strings in fstab.

* Mon Feb 22 2010 Alexey Gladkov <legion@altlinux.ru> 0.2.2-alt1
- Add wrapper to run the main program.
- Add check for AUTODETECT modules existence.
- Use mktemp for work directory.
- Fix manpage.

* Wed Feb 10 2010 Alexey Gladkov <legion@altlinux.ru> 0.2.1-alt1
- Fix user's parameters translation over environment.
- Increase verbosity.
- make-initrd:
  + Forbidden to call private goals.
  + Add help and version targets.

* Wed Feb 03 2010 Alexey Gladkov <legion@altlinux.ru> 0.2.0-alt1
- make-initrd: Add new arguments:
  + guess-config: guessing configuration;
  + bug-report: helps to generate an error report to developers.
- Introduce new flexible system for guessing configuration.
- Add BLACKLIST_MODULES variable.
- Add installkernel support.
- Fix firmware dirs (thx Valery Inozemtsev).
- Check /lib/udev/vol_id availability.
- Move make-initrd and mkinitrd-make-initrd to sbindir.

* Thu Dec 17 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.7-alt2
- Fix handling of ROOTFLAGS variable.

* Thu Dec 03 2009 Kirill A. Shutemov <kas@altlinux.org> 0.1.7-alt1
- Allow to pack few images by single make-initrd execution.
- Change boottime output and rename modules.
- Add support for /dev/disk/by-{uuid,label}/* devices.
- Fix device-mapper support.
- Rename feature 'device-mapper' to 'devmapper'.

* Mon Nov 16 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.6-alt3
- initrd.mk: Disable IMAGEFILE and use default value.
- autodetect: Fix AUTODETECT variable.
- Rename INITRD -> RUN_INITRD.
- Turn off job control for emergency shell.
- Allow ROOT=/dev/nfs.

* Fri Nov 13 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.6-alt2
- Add nfs subpackage.
- Add INITRD variable to identify initramfs.
- Minor bugfixes.

* Wed Nov 11 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.6-alt1
- Remove klibc support.

* Sun Oct 25 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.5-alt1
- Add simple RAID feature.
- Add simple NFS root support.
- Add simple network configuration.
- Add LUKS implemetation.
- Use udevsh in all udev helpers.
- device-mapper: Load dm_mod before udev.
- add-modules: Add preload-modules and load-modules stage.
- Allow to set more than one parameter with the same name.
- mkinitrd-like make-initrd wrapper (thx Alexey I. Froloff).
- RPM: Do not generate automatic requires from shebang.

* Fri Sep 04 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.4-alt2
- Fix ugly bug in cmdline parser.

* Thu Sep 03 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.4-alt1
- Fix requires;
- Fix deadlock;
- Fix parsing /proc/cmdline.
- Add docs/README.ru.

* Wed Aug 26 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.3-alt1
- Move klibc utilities from /lib/mkinitrd/klibc/bin/
  to /lib/mkinitrd/initramfs/bin/.
- Accept "3" as runlevel in command line (ALT#21103).
- Fix resume from disk (ALT#21102).

* Mon Aug 03 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.2-alt1
- Increase verbosity.
- WORKDIR is kernel-depended now.
- cleanup: Fix dependencies.

* Mon Aug 03 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.1-alt1
- Ignore modules options on copying (ALT #20936).

* Fri May 29 2009 Alexey Gladkov <legion@altlinux.ru> 0.1.0-alt1
- First build.
