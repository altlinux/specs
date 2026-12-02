%def_enable check
%define _unpackaged_files_terminate_build 1
%define _localstatedir %_var

%add_findreq_skiplist %_x11sysconfdir/xinit.d/*
%add_findreq_skiplist %_kernel_installdir/*
%add_findreq_skiplist %_unitdir/quotaon-root.service
%add_findreq_skiplist %_unitdir/quotaon@.service
%add_findreq_skiplist %_unitdir/initrd-switch-root.service
%add_findreq_skiplist %_unitdir/systemd-volatile-root.service
%add_findreq_skiplist %_unitdir/altlinux-libresolv.service
%add_findreq_skiplist %_unitdir/altlinux-openresolv.service
%add_findreq_skiplist %_unitdir/systemd-tpm2-swtpm.service

%def_disable static_libsystemd
%def_disable static_libudev
%def_enable elfutils
%def_enable libcryptsetup
%ifnarch ppc64le loongarch64 riscv64 %mips32
%def_enable tpm2
%else
%def_disable tpm2
%endif
%def_enable logind
%def_enable vconsole
%def_enable vmspawn
%def_enable initrd
%def_enable quotacheck
%def_enable randomseed
%def_enable coredump
%def_enable pstore
%def_enable gcrypt
%def_enable qrencode
%def_enable microhttpd
%def_enable gnutls
%def_enable openssl
%def_enable libcurl
%def_enable libidn2
%def_enable polkit
%def_enable homed
%def_enable passwdqc
%def_enable networkd
%def_enable timesyncd
%def_enable resolve
%ifarch %{ix86} x86_64 aarch64 %arm riscv32 riscv64 loongarch32 loongarch64
%def_enable efi
%def_enable bootloader
%def_enable sysinstall
%else
%def_disable efi
%def_disable bootloader
%def_disable sysinstall
%endif
%def_enable p11kit
%def_enable libfido2
%def_enable utmp
%def_enable xz
%def_enable zlib
%def_enable bzip2
%def_enable lz4
%def_enable zstd
%def_enable tests

%def_enable smack
%def_enable seccomp
%def_enable ima
%def_enable selinux
%def_disable apparmor

%def_enable kill_user_processes

%def_enable sysusers
%def_enable tcb
%def_disable ldconfig
%def_enable firstboot
%def_enable standalone_binaries

%if_enabled sysusers
%def_enable ldconfig
%endif

%ifnarch riscv64
%def_enable kexec
%endif

%ifarch x86_64 aarch64
%def_enable bpf_framework
%else
%def_disable bpf_framework
%endif

%ifarch ia64 %ix86 ppc64le x86_64 aarch64
%define mmap_min_addr 65536
%else
%define mmap_min_addr 32768
%endif

%define ver_major 262

Name: systemd
Epoch: 1
Version: %ver_major.2
Release: alt1
Summary: System and Session Manager
Url: https://systemd.io/
Group: System/Configuration/Boot and Init
License: LGPLv2.1+

Source: %name-%version.tar
Source2: systemd-sysv-install
Source4: altlinux-openresolv.path
Source5: altlinux-openresolv.service
Source6: altlinux-libresolv.path
Source7: altlinux-libresolv.service
Source8: sysctl.conf
Source9: modules.conf
Source10: systemd-udev-trigger-no-reload.conf
Source11: env-path-user.conf
Source12: env-path-system.conf
Source14: systemd-user.pam
Source15: systemd-run0.pam
Source19: udevd.init
Source20: udevd.sysconfig
Source22: scsi_id.config
Source23: var-lock.mount
Source24: var-run.mount
Source25: 98-default-mac-none.link
Source27: altlinux-first_time.service
Source30: 49-coredump-disable.conf
# ALTLinux's default preset policy
Source34: 85-display-manager.preset
Source35: 90-default.preset
Source36: 99-default-disable.preset
Source37: 85-networkd.preset
Source38: 85-timesyncd.preset

Source44: 10-oomd-defaults.conf
Source45: 10-oomd-per-slice-defaults.conf
Source47: 10-map-count.conf

# simpleresolv
Source68: altlinux-simpleresolv.path
Source69: altlinux-simpleresolv.service

# rpm filetriggers
Source71: udev.filetrigger
Source72: udev-hwdb.filetrigger
Source73: systemd.filetrigger
Source74: systemd-tmpfiles.filetrigger
Source75: systemd-sysctl.filetrigger
Source76: systemd-binfmt.filetrigger
Source77: journal-catalog.filetrigger
Source78: systemd-sysusers.filetrigger
Source79: systemd-modules-load.filetrigger
Source80: systemd-user.filetrigger

Source81: systemd-modules-load-shared.alternatives
Source82: systemd-modules-load-standalone.alternatives
Source83: systemd-repart-shared.alternatives
Source84: systemd-repart-standalone.alternatives
Source85: systemd-shutdown-shared.alternatives
Source86: systemd-shutdown-standalone.alternatives
Source87: systemd-sysctl-shared.alternatives
Source88: systemd-sysctl-standalone.alternatives
Source89: systemd-sysusers-shared.alternatives
Source90: systemd-sysusers-standalone.alternatives
Source91: systemd-tmpfiles-shared.alternatives
Source92: systemd-tmpfiles-standalone.alternatives
Source93: systemd-busctl-shared.alternatives
Source94: systemd-busctl-standalone.alternatives
Source95: registry.altlinux.org.oci-registry
Source96: cloud-altlinux.asc

Patch1: %name-%version.patch

%define dbus_ver 1.11.0

BuildRequires(pre): rpm-build-xdg meson >= 0.62.0
BuildRequires(pre): rpm-macros-systemd >= 5
BuildRequires(pre): rpm-macros-pam0
BuildRequires: glibc-kernheaders
BuildRequires: intltool >= 0.40.0
BuildRequires: gperf
BuildRequires: libcap-devel libcap-utils
BuildRequires: libpam-devel
BuildRequires: libacl-devel acl
BuildRequires: gnupg
BuildRequires: xsltproc docbook-style-xsl docbook-dtds python3-module-lxml
BuildRequires: python3(jinja2)
BuildRequires: libdbus-devel >= %dbus_ver
%{?_enable_seccomp:BuildRequires: pkgconfig(libseccomp) >= 2.3.1}
%{?_enable_selinux:BuildRequires: pkgconfig(libselinux) >= 2.1.9}
%{?_enable_apparmor:BuildRequires: pkgconfig(libapparmor)}
%{?_enable_elfutils:BuildRequires: elfutils-devel >= 0.158}
BuildRequires: libaudit-devel
%{?_enable_xz:BuildRequires: pkgconfig(liblzma)}
%{?_enable_zlib:BuildRequires: pkgconfig(zlib)}
%{?_enable_bzip2:BuildRequires: bzlib-devel}
%{?_enable_lz4:BuildRequires: pkgconfig(liblz4) >= 1.3.0}
%{?_enable_zstd:BuildRequires: pkgconfig(libzstd) >= 1.4.0}
BuildRequires: libkmod-devel >= 15 kmod
%{?_enable_kexec:BuildRequires: kexec-tools}
BuildRequires: quota
BuildRequires: pkgconfig(blkid) >= 2.24
# temporarily lower libmount version check
# util-linux 2.27.1's configure.ac still claims to be 2.27.0, which breaks our version check
BuildRequires: libmount-devel >= 2.30
BuildRequires: pkgconfig(mount) >= 2.27
BuildRequires: pkgconfig(libarchive) >= 3.0
BuildRequires: pkgconfig(xkbcommon) >= 0.3.0
BuildRequires: pkgconfig(libpcre2-8)
BuildRequires: libkeyutils-devel
BuildRequires: pkgconfig(fdisk) >= 2.32
BuildRequires: pkgconfig(bash-completion)

%{?_enable_libcryptsetup:BuildRequires: libcryptsetup-devel >= 2.0.1}
%{?_enable_tpm2:BuildRequires: libtpm2-tss-devel libssl-devel >= 1.1.0}
%{?_enable_gcrypt:BuildRequires: libgcrypt-devel >= 1.4.5 libgpg-error-devel >= 1.12}
%{?_enable_openssl:BuildRequires: pkgconfig(openssl) >= 1.1.0}
%{?_enable_p11kit:BuildRequires: pkgconfig(p11-kit-1) >= 0.23.3}
%{?_enable_libfido2:BuildRequires: pkgconfig(libfido2)}
%{?_enable_qrencode:BuildRequires: libqrencode-devel >= 3}
%{?_enable_microhttpd:BuildRequires: pkgconfig(libmicrohttpd) >= 0.9.33}
%{?_enable_gnutls:BuildRequires: pkgconfig(gnutls) >= 3.1.4}
%{?_enable_libcurl:BuildRequires: pkgconfig(libcurl) >= 7.32.0}
%{?_enable_libidn2:BuildRequires: pkgconfig(libidn2) >= 2.0.0}
%{?_enable_polkit:BuildRequires: pkgconfig(polkit-gobject-1)}
%{?_enable_bootloader:BuildRequires: python3-module-elftools}
%{?_enable_pstore:BuildRequires: libacl-devel libdw-devel liblzma-devel liblz4-devel}
%{?_enable_passwdqc:BuildRequires: pkgconfig(passwdqc)}
%{?_enable_bpf_framework:BuildRequires: pkgconfig(libbpf) >= 0.1.0 /usr/bin/clang /usr/bin/llvm-strip bpftool rpm-build-vm}
%{?_enable_tcb:BuildRequires: libtcb-devel}
# for tests
%{?_enable_tests:BuildRequires: rpm-build-python3 diffutils}
# xkeyboard-config for test-localed-util, /dev/pts for test-terminal-util.
%{?_enable_check:BuildRequires: xkeyboard-config /dev/pts}

Requires: dbus >= %dbus_ver
Conflicts: filesystem < 3
Requires: filesystem >= 2.3.10-alt1
Requires: %name-filesystem = %EVR
Requires: agetty
Requires: util-linux >= 2.27.1
%{?_enable_seccomp:Requires: libseccomp >= 2.3.1}
%{?_enable_libidn2:Requires: libidn2 > 2.0.4-alt3}
%{?_enable_libcryptsetup:Requires: libcryptsetup}
%{?_enable_openssl:Requires: libcrypto3}
Requires: libfdisk
%{?_enable_bpf_framework:Requires: libbpf}
%{?_enable_libcurl:Requires: libcurl}

# Requires: selinux-policy >= 3.8.5
Requires: libnss-myhostname = %EVR
Requires: libnss-systemd = %EVR

Provides: %name-utils = %EVR
Obsoletes: %name-utils < %EVR
Provides: %name-services = %EVR
Obsoletes: %name-services < %EVR

#utils
Provides: /sbin/systemctl /bin/systemctl /usr/bin/systemctl /usr/sbin/systemctl
Provides: /bin/journalctl
Provides: /sbin/journalctl
Provides: /sbin/systemd-modules-load /sbin/systemd-shutdown /sbin/systemd-sysctl /sbin/systemd-sysusers
Provides: /sbin/systemd-sysusers /sbin/systemd-tmpfiles
Provides: /lib/systemd/systemd-reply-password /lib/systemd/systemd-logind /lib/systemd/systemd-vconsole-setup
Provides: /lib/systemd/systemd-update-helper
Provides: journalctl = %EVR
Obsoletes: journalctl < %EVR
Obsoletes: libsystemd-shared < %EVR
Obsoletes: bash-completion-%name < %EVR
Obsoletes: bash-completion-journalctl < %EVR
Obsoletes: zsh-completion-%name < %EVR
Obsoletes: zsh-completion-journalctl < %EVR
Requires: %name-utils-filetriggers = %EVR
Requires: %name-tmpfiles-common = %EVR
Requires: %name-sysctl-common = %EVR
Requires: %name-modules-common = %EVR

Obsoletes: systemd-units < 0:43-alt1
Provides: systemd-units = %EVR
Provides: syslogd-daemon

# services
Requires: pam_%name = %EVR
Requires: dbus >= %dbus_ver
Conflicts: service <= 0.5.25-alt1
Conflicts: chkconfig <= 1.3.59-alt3
Conflicts: ConsoleKit2 ConsoleKit2-x11

# Copy from SysVinit
Requires: coreutils
Requires: /sbin/sulogin
Requires: sysvinit-utils

# Obsoletes: SysVinit
Provides: %name-sysvinit = %EVR
Obsoletes: %name-sysvinit < 1:255.7-alt1
#Obsoletes:      upstart
Conflicts: upstart
Conflicts: SysVinit
Provides: /sbin/init /sbin/reboot /sbin/halt /sbin/poweroff /sbin/shutdown

# SBAT generation number for ALT (refer to SBAT.md)
%define sbat_distro altlinux
%define sbat_distro_generation 1
%define sbat_distro_summary "ALT Linux"
%define sbat_distro_pkgname systemd-boot-efi
%define sbat_distro_version %version-%release
%define sbat_distro_url http://git.altlinux.org/gears/s/systemd.git

%description
systemd is a system and session manager for Linux, compatible with
SysV and LSB init scripts. systemd provides aggressive parallelization
capabilities, uses socket and D-Bus activation for starting services,
offers on-demand starting of daemons, keeps track of processes using
Linux cgroups, supports snapshotting and restoring of the system
state, maintains mount and automount points and implements an
elaborate transactional dependency-based service control logic. It can
work as a drop-in replacement for sysvinit.

%package filesystem
Group: System/Base
Summary: The basic directory layout for systemd
BuildArch: noarch
Requires: filesystem

%description filesystem
%summary.

%package -n libsystemd
Group: System/Libraries
Summary: Systemd Library

%description -n libsystemd
The libsystemd library provides a reference implementation of various
APIs for new-style daemons, as implemented by the systemd init system.

%package -n libsystemd-devel
Group: Development/C
Summary: Development headers for systemd Library
License: LGPLv2+ and MIT

Requires: libsystemd = %EVR

Provides: libsystemd-daemon-devel = %EVR
Provides: libsystemd-journal-devel = %EVR
Provides: libsystemd-login-devel = %EVR
Provides: libsystemd-id128-devel = %EVR
Provides: systemd-devel = %EVR

Obsoletes: libsystemd-daemon-devel < %EVR
Obsoletes: libsystemd-journal-devel < %EVR
Obsoletes: libsystemd-login-devel < %EVR
Obsoletes: libsystemd-id128-devel < %EVR
Obsoletes: systemd-devel < %EVR

%description -n libsystemd-devel
The libsystemd library provides a reference implementation of various
APIs for new-style daemons, as implemented by the systemd init system.

%package -n libsystemd-devel-static
Group: Development/C
Summary: Development static libraries for systemd
License: LGPLv2+ and MIT

%description -n libsystemd-devel-static
Static Library files for doing development with the systemd.

%package -n libnss-systemd
Group: System/Libraries
Summary: nss-systemd providing UNIX user and group name resolution for dynamic users and groups
Requires(pre): chrooted >= 0.3.5-alt1 sed
Requires(postun): chrooted >= 0.3.5-alt1 sed
# Requires: systemd

%description -n libnss-systemd
nss-systemd is a plug-in module for the GNU Name Service Switch (NSS) functionality of the
GNU C Library glibc, providing UNIX user and group name resolution for dynamic users and
groups allocated through the DynamicUser= option in systemd unit files.

This module also ensures that the root and nobody users and groups (i.e. the users/groups with the UIDs/GIDs
0 and 65534) remain resolvable at all times, even if they aren't listed in /etc/passwd or
/etc/group, or if these files are missing.

To activate the NSS module, add systemd to the lines starting with
passwd: and group: in /etc/nsswitch.conf.

passwd: files systemd
group: files systemd

%package -n libnss-myhostname
Group: System/Libraries
Summary: nss-myhostname provide hostname resolution for the locally configured system hostname
Requires(pre): chrooted >= 0.3.5-alt1 sed
Requires(postun): chrooted >= 0.3.5-alt1 sed

%description -n libnss-myhostname
nss-myhostname is a plugin for the GNU Name Service Switch (NSS)
functionality of the GNU C Library (glibc) providing host name
resolution for the locally configured system hostname as returned by
gethostname(2). Various software relies on an always resolvable local
host name. When using dynamic hostnames this is usually achieved by
patching /etc/hosts at the same time as changing the host name. This
however is not ideal since it requires a writable /etc file system and
is fragile because the file might be edited by the administrator at
the same time. nss-myhostname simply returns all locally configure
public IP addresses, or -- if none are configured -- the IPv4 address
127.0.0.2 (wich is on the local loopback) and the IPv6 address ::1
(which is the local host) for whatever system hostname is configured
locally. Patching /etc/hosts is thus no longer necessary.

It is necessary to change "hosts" in /etc/nsswitch.conf to
hosts: files myhostname

%package -n libnss-mymachines
Group: System/Libraries
Summary: libnss-mymachines is plugin for local system host name resolution
Requires(pre): chrooted >= 0.3.5-alt1 chrooted-resolv sed
Requires(postun): chrooted >= 0.3.5-alt1 sed
Requires: dbus >= %dbus_ver
Requires: %name-container = %EVR

%description -n libnss-mymachines
nss-mymachines for automatically resolves the names
of all local registered containers to their respective IP addresses.

It is necessary to change "hosts" in /etc/nsswitch.conf to
hosts: files mymachines

%package -n libnss-resolve
Group: System/Libraries
Summary: nss-resolve is plugin for resolve hostnames via systemd-resolved
Requires(pre): chrooted >= 0.3.5-alt1 sed
Requires(postun): chrooted >= 0.3.5-alt1 sed
Requires: dbus >= %dbus_ver
Requires: %name-resolved = %EVR

%description -n libnss-resolve
NSS module "nss-resolve" has been added which can be used
instead of glibc's own "nss-dns" to resolve hostnames via
systemd-resolved. Hostnames, addresses and arbitrary RRs may
be resolved via systemd-resolved D-Bus APIs. In contrast to
the glibc internal resolver systemd-resolved is aware of
multi-homed system, and keeps DNS server and caches separate
and per-interface.

It is necessary to change "hosts" in /etc/nsswitch.conf to
hosts: files resolve

%package -n pam_%name
Group: System/Base
Summary: Register user sessions in the systemd login manager
Requires: dbus >= %dbus_ver
Conflicts: %name < 1:216-alt1

%description -n pam_%name
pam_systemd registers user sessions with the systemd login manager
systemd-logind.service, and hence the systemd control group hierarchy.

%package -n pam_%{name}_home
Group: System/Base
Summary: Automatically mount home directories managed by systemd-homed.service on login
Requires: dbus >= %dbus_ver

%description -n pam_%{name}_home
pam_systemd_home ensures that home directories managed by systemd-homed.service
are automatically activated (mounted) on user login,
and are deactivated (unmounted) when the last session of the user ends.

%package networkd
Group: System/Base
Summary: System daemon that manages network configurations
Conflicts: %name < 1:214-alt13
Requires: %name = %EVR
Requires: iproute2
%if_enabled resolve
Requires: %name-resolved = %EVR
%endif
Provides: network-config-subsystem

%description networkd
systemd-networkd is a system service that manages networks.
It detects and configures network devices as they appear,
as well as creating virtual network devices.

%package resolved
Group: System/Base
Summary: Network Name Resolution manager
Requires: %name = %EVR
Conflicts: %name-networkd < %EVR
%{?_enable_openssl:Requires: libssl3 libcrypto3}

%description resolved
systemd-resolved is a system service that provides network name resolution
to local applications. It implements a caching and validating DNS/DNSSEC
stub resolver, as well as an LLMNR and MulticastDNS resolver and responder.
It may be used together with systemd-networkd, NetworkManager or on its own.

%package oomd-defaults
Group: System/Base
Summary: Configuration files for systemd-oomd
BuildArch: noarch
Requires: %name = %EVR

%description oomd-defaults
A set of drop-in files for systemd units to enable action from systemd-oomd,
a userspace out-of-memory (OOM) killer.

%package timesyncd
Group: System/Configuration/Other
Summary: Network Time Synchronization
Conflicts: %name < 1:214-alt13
Requires: %name = %EVR
Provides: ntp-client
# temporary disabled
# Provides: ntp-server

%description timesyncd
systemd-timesyncd is a system service that may be used
to synchronize the local system clock with a Network Time Protocol Server.

%package container
Summary: Tools for containers and VMs
Group: System/Configuration/Other
Requires: %name = %EVR
#Requires: libnss-mymachines = %%EVR
%{?_enable_bpf_framework:Requires: libbpf}
# importd and machined dlopen() these for image download and unpacking.
%{?_enable_libcurl:Requires: libcurl}
%{?_enable_openssl:Requires: libcrypto3}
%{?_enable_xz:Requires: liblzma}
%{?_enable_zlib:Requires: zlib}
%{?_enable_bzip2:Requires: bzlib}
%{?_enable_zstd:Requires: libzstd}
Requires: libarchive13
Provides: /lib/systemd/systemd-machined

%description container
Systemd tools to spawn and manage containers and virtual machines.

This package contains systemd-nspawn, systemd-vmspawn, machinectl,
systemd-machined, and systemd-importd.

%package portable
Summary: Tools for Portable Services
Group: System/Configuration/Other
Requires: %name = %EVR
%{?_enable_openssl:Requires: libcrypto3}

%description portable
A portable service is ultimately just an OS tree, either inside of a directory
tree, or inside a raw disk image containing a Linux file system.

%package homed
Summary: Home Directory/User Account Manager
Group: System/Configuration/Other
Requires: %name = %EVR
Requires: pam_%{name}_home = %EVR
Requires: libfdisk
%{?_enable_openssl:Requires: libcrypto3}

%description homed
systemd-homed is a system service that may be used
to create, remove, change or inspect home directories.

%package analyze
Group: System/Configuration/Boot and Init
Summary: Analyze tool for systemd.
Requires: %name = %EVR

%description analyze
Analyze tool for systemd.

%package journal-remote
Group: System/Servers
Summary: Journal Gateway Daemon
Requires: %name = %EVR
%{?_enable_microhttpd:Requires: libmicrohttpd}
%{?_enable_gnutls:Requires: libgnutls30}
%{?_enable_libcurl:Requires: libcurl}
Provides: systemd-journal-gateway = %EVR
Obsoletes: systemd-journal-gateway < %EVR

%description journal-remote
This service provides access to the journal via HTTP and JSON.

%package boot-efi
Group: System/Kernel and hardware
Summary: systemd-boot EFI binaries and systemd-stub
# the systemd-stub man pages used to be in systemd
Conflicts: %name < 1:262.1-alt1

%description boot-efi
This package contains the systemd-boot EFI boot manager and the systemd-stub
UKI stubs. Install systemd-boot to use systemd-boot as the boot loader, or
systemd-ukify to build Unified Kernel Images.

%package boot-efi-checkinstall
Group: System/Kernel and hardware
Summary: Verify systemd-boot EFI signature
Requires: %name-boot-efi = %EVR
Requires(post): rpm-pesign-checkinstall

%description boot-efi-checkinstall
This package enables EFI signature verification of systemd-boot EFI binaries.

%package boot-tools
Group: System/Kernel and hardware
Summary: bootctl, the boot loader control tool
Requires: %name = %EVR

%description boot-tools
This package contains bootctl, a tool to inspect and manage the EFI System
Partition, boot loader entries and the systemd-boot boot loader.

%package boot
Group: System/Kernel and hardware
Summary: systemd-boot EFI boot manager integration and services
Requires: %name = %EVR
Requires: %name-boot-tools = %EVR
Requires: bootloader-utils >= 0.6.0-alt1
%{?_enable_bootloader:Requires: %name-boot-efi = %EVR}
# the filetrigger used to be a package of its own
Provides: %name-boot-trigger = 1.2
Obsoletes: %name-boot-trigger < 1.2

%description boot
This package contains services and tools to manage a system booted with
systemd-boot: automatic boot loader update, random seed refresh, boot counting
and boot assessment. The RPM filetrigger provided by bootloader-utils invokes
kernel-install to add and remove kernels. To manage boot loader entries with
systemd-boot, set layout=bls or layout=uki and a suitable initrd_generator in
/etc/kernel/install.conf; the default layout=other preserves the traditional
/boot layout.

Run "bootctl install" to install systemd-boot into the EFI System Partition.

%if_enabled sysinstall
%package sysinstall
Group: System/Configuration/Boot and Init
Summary: Simple image-based OS installer
Requires: %name = %EVR
Requires: %name-boot-tools = %EVR
%{?_enable_bootloader:Requires: %name-boot-efi = %EVR}

%description sysinstall
systemd-sysinstall installs the running OS image onto a target disk: it sets
up the partitions with systemd-repart, links the kernel into the ESP with
bootctl and installs systemd-boot as the boot loader.
%endif

%package ukify
Group: System/Kernel and hardware
Summary: Tool to build Unified Kernel Images
Requires: %name = %EVR
# ukify uses the EFI stubs from /usr/lib/systemd/boot/efi by default
%{?_enable_bootloader:Requires: %name-boot-efi = %EVR}
#BuildArch: noarch
BuildRequires: python3(pefile) python3(PIL)
%py3_requires pefile PIL

%description ukify
This package provides ukify, a script that combines a kernel image, an initrd,
with a command line, and possibly PCR measurements and other metadata, into a
Unified Kernel Image (UKI).

%package coredump
Group: System/Servers
Summary: systemd-coredump and coredumpctl utils
Requires: %name = %EVR

%description coredump
systemd-coredump and coredumpctl utils.

%package stateless
Group: System/Servers
Summary: systems that boot up with an empty /etc directory
BuildArch: noarch
Requires: %name = %EVR

%description stateless
This package contains:
 - ldconfig unit

%package -n udev
Group: System/Configuration/Hardware
Summary: udev - an userspace implementation of devfs
License: GPLv2+
Conflicts: filesystem < 3
Requires: shadow-utils dmsetup kmod >= 15 util-linux >= 2.27.1 losetup >= 2.19.1
Provides: hotplug = 2004_09_23-alt18
Obsoletes: hotplug < 2004_09_23-alt18
Provides: udev-extras = %EVR
Obsoletes: udev-extras < %EVR
Provides: udev-rules = %EVR
Obsoletes: udev-rules < %EVR
Provides: /etc/udev/rules.d /lib/udev/rules.d %_prefix/lib/udev/rules.d
Provides: udev-hwdb = %EVR
Obsoletes: udev-hwdb < %EVR
Provides: /etc/udev/hwdb.d /lib/udev/hwdb.d %_prefix/lib/udev/hwdb.d /sbin/udevadm
Conflicts: util-linux <= 2.22-alt2
Conflicts: DeviceKit
Conflicts: make-initrd < 2.2.10
Obsoletes: bash-completion-udev < %EVR
Obsoletes: zsh-completion-udev < %EVR

# Newer versions of those are required to support X11 keycode remapping
Conflicts: xorg-drv-evdev < 2.11.0
Conflicts: xorg-drv-libinput < 1.5.0

%description -n udev
Starting with the 2.5 kernel, all physical and virtual devices in a
system are visible to userspace in a hierarchal fashion through
sysfs. /sbin/hotplug provides a notification to userspace when any
device is added or removed from the system. Using these two features,
a userspace implementation of a dynamic /dev is now possible that can
provide a very flexible device naming policy

%package -n libudev1
Summary: Shared library to access udev device information
Group: System/Libraries
License: LGPLv2.1+
Conflicts: libudev < 0:181-alt5

%description -n libudev1
This package provides shared library to access udev device information

%package -n libudev-devel
Summary: Libraries and headers for libudev
Group: Development/C
License: LGPLv2.1+
Requires: libudev1 = %EVR

%description -n libudev-devel
Shared library and headers for libudev

%package -n libudev-devel-static
Summary: Static Library for libudev
Group: Development/C
License: LGPLv2.1+

%description -n libudev-devel-static
Static library for libudev.

%package tests
Summary: Internal unit tests for systemd
Group: Development/Other
License: LGPLv2+
Requires: %name = %EVR
Requires: %name-utils = %EVR
Requires: libnss-mymachines = %EVR
Requires: libnss-resolve = %EVR
Requires: libfido2_1 libqrencode4 libarchive
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-50-DISSECT.dissect.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-81-GENERATORS.fstab-generator.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-86-MULTI-PROFILE-UKI.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-07-PID1.private-bpf.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-90-RESTRICT-FSACCESS.enforce.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-35-LOGIN.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/units/TEST-88-UPGRADE.sh
%add_findreq_skiplist /usr/lib/systemd/tests/testdata/integration-test-setup.sh
%filter_from_requires /^.usr.lib.os-release/d

%description tests
"Installed tests" that are usually run as part of the build system.
They can be useful to test systemd internals.

%package utils-standalone
Group: System/Configuration/Boot and Init
Summary: Standalone systemd utils
Requires: libfdisk
Requires: libkmod libmount
%{?_enable_openssl:Requires: libcrypto3}
Provides: %name-modules-load-standalone = %EVR
Provides: %name-repart-standalone = %EVR
Provides: %name-shutdown-standalone = %EVR
Provides: %name-sysctl-standalone = %EVR
Provides: %name-sysusers-standalone = %EVR
Provides: %name-tmpfiles-standalone = %EVR
Provides: %name-busctl-standalone = %EVR
Obsoletes: %name-modules-load-standalone < %EVR
Obsoletes: %name-sysctl-standalone < %EVR
Obsoletes: %name-sysusers-standalone < %EVR
Obsoletes: %name-tmpfiles-standalone < %EVR
Requires: %name-utils-filetriggers = %EVR
Requires: %name-tmpfiles-common = %EVR
Requires: %name-sysctl-common = %EVR
Requires: %name-modules-common = %EVR
Provides: %name-utils = %EVR
Obsoletes: %name-utils < %EVR
Conflicts: systemd
Conflicts: filesystem < 3
Provides: /sbin/systemd-modules-load /sbin/systemd-shutdown /sbin/systemd-sysctl /sbin/systemd-sysusers /sbin/systemd-sysusers /sbin/systemd-tmpfiles

%description utils-standalone
This package contains standalone utils from systemd:
 - systemd-modules-load.standalone
 - systemd-repart.standalone
 - systemd-shutdown.standalone
 - systemd-sysctl.standalone
 - systemd-sysusers.standalone
 - systemd-tmpfiles.standalone
 - busctl.standalone

%package utils-filetriggers
Group: System/Configuration/Boot and Init
Summary: RPM filetriggers for systemd utils
BuildArch: noarch
%add_findreq_skiplist %_rpmlibdir/systemd-tmpfiles.filetrigger
%add_findreq_skiplist %_rpmlibdir/systemd-sysusers.filetrigger
%add_findreq_skiplist %_rpmlibdir/systemd-modules-load.filetrigger
%add_findreq_skiplist %_rpmlibdir/systemd-sysctl.filetrigger

%description utils-filetriggers
%summary

%package tmpfiles-common
Group: System/Configuration/Boot and Init
Summary: Common tmpfiles configs
BuildArch: noarch

%description tmpfiles-common
%summary

%package sysctl-common
Group: System/Configuration/Boot and Init
Summary: Common sysctl configs
Conflicts: startup < 0.9.9.14

%description sysctl-common
%summary

%package modules-common
Group: System/Configuration/Boot and Init
Summary: Common modules configs
BuildArch: noarch
Conflicts: startup < 0.9.9.14

%description modules-common
%summary

%prep
%setup -q
%patch1 -p1
sed -i "s|/usr/bin/bash|/bin/bash|g" test/units/*.sh

%build
%if_enabled bpf_framework
# vmlinux.h for the BPF programs, dumped from the kernel BTF in a VM.
vm-run --sbin --heredoc <<'EOF'
bpftool btf dump file /sys/kernel/btf/vmlinux format c > vmlinux.h
EOF
grep -qs '^struct task_struct {' vmlinux.h
%endif
%meson \
        -Dmode=release \
        -Dlink-udev-shared=false \
        -Dlink-systemctl-shared=false \
        -Dlink-networkd-shared=false \
        -Dlink-timesyncd-shared=false \
        -Dlink-journalctl-shared=false \
        -Dlink-boot-shared=false \
        -Dlink-portabled-shared=false \
        -Dlink-executor-shared=false \
        %{?_enable_static_libsystemd:-Dstatic-libsystemd=pic} \
        %{?_enable_static_libudev:-Dstatic-libudev=pic} \
        %{?_enable_standalone_binaries:-Dstandalone-binaries=busctl,modules-load,repart,shutdown,sysctl,sysusers,tmpfiles} \
        -Dxinitrcdir=%_sysconfdir/X11/xinit.d \
        -Dpamlibdir=%_pam_modules_dir \
        -Dsplit-bin=true \
        -Dconfigfiledir=/usr/lib \
        -Dsshdconfdir=%_sysconfdir/openssh/sshd_config.d \
        -Dsshconfdir=%_sysconfdir/openssh/ssh_config.d \
        -Dinstall-sysconfdir=true \
        -Dkernel-install=true \
        -Dpamconfdir=%_sysconfdir/pam.d \
        -Ddebug-shell=/bin/bash \
        -Dquotaon-path=/sbin/quotaon \
        -Dquotacheck-path=/sbin/quotacheck \
        -Dkmod-path=/bin/kmod \
        %{?_enable_kexec:-Dkexec-path=/sbin/kexec} \
        -Dsulogin-path=/sbin/sulogin \
        -Dmount-path=/bin/mount \
        -Dumount-path=/bin/umount \
        -Dagetty-path=/sbin/agetty \
        -Dswapon-path=/sbin/swapon \
        -Dswapoff-path=/sbin/swapoff \
        -Dloadkeys-path=/bin/loadkeys \
        -Dsetfont-path=/bin/setfont \
        -Dnologin-path=/sbin/nologin \
        -Dcompat-mutable-uid-boundaries=true \
        -Dadm-gid=4 \
        -Daudio-gid=81 \
        -Dcdrom-gid=22 \
        -Dclock-gid=56 \
        -Ddisk-gid=6 \
        -Dempower-gid=62 \
        -Dinput-gid=57 \
        -Dkmem-gid=9 \
        -Dlp-gid=7 \
        -Drender-gid=58 \
        -Dsgx-gid=59 \
        -Dtape-gid=60 \
        -Dtty-gid=5 \
        -Dusers-gid=100 \
        -Dutmp-gid=72 \
        -Dvideo-gid=61 \
        -Dwheel-gid=10 \
        -Dsystemd-journal-gid=84 \
        -Dsystemd-network-uid=85 \
        -Dsystemd-resolve-uid=86 \
        -Dsystemd-timesync-uid=87 \
        -Dnobody-user=nobody \
        -Dnobody-group=nobody \
        -Dbump-proc-sys-fs-file-max=false \
        -Dbump-proc-sys-fs-nr-open=false \
        %{?_enable_elfutils:-Delfutils=enabled} \
        %{?_enable_passwdqc:-Dpasswdqc=enabled} \
        %{?_enable_xz:-Dxz=enabled} \
        %{?_enable_zlib:-Dzlib=enabled} \
        %{?_enable_bzip2:-Dbzip2=enabled} \
        %{?_enable_lz4:-Dlz4=enabled} \
        %{?_enable_zstd:-Dzstd=enabled} \
        %{?_enable_libcryptsetup:-Dlibcryptsetup=enabled} \
        %{?_enable_tpm2:-Dtpm2=enabled} \
        %{?_enable_logind:-Dlogind=true} \
        %{?_enable_vconsole:-Dvconsole=true} \
        %{?_enable_initrd:-Dinitrd=true} \
        %{?_enable_quotacheck:-Dquotacheck=true} \
        %{?_enable_randomseed:-Drandomseed=true} \
        %{?_enable_bpf_framework:-Dbpf-framework=enabled -Dvmlinux-h=provided -Dvmlinux-h-path=$PWD/vmlinux.h} \
        %{?_disable_bpf_framework:-Dbpf-framework=disabled -Dvmlinux-h=disabled} \
        %{?_enable_coredump:-Dcoredump=true} \
        %{?_enable_pstore:-Dpstore=true} \
        -Dsmack=%{?_enable_smack:true}%{!?_enable_smack:false} \
        %{?_enable_gcrypt:-Dgcrypt=enabled} \
        %{?_enable_qrencode:-Dqrencode=enabled} \
        %{?_enable_microhttpd:-Dmicrohttpd=enabled} \
        %{?_enable_gnutls:-Dgnutls=enabled} \
        %{?_enable_openssl:-Dopenssl=enabled} \
        %{?_enable_p11kit:-Dp11kit=enabled} \
        %{?_enable_libfido2:-Dlibfido2=enabled} \
        %{?_enable_libcurl:-Dlibcurl=enabled} \
        %{?_enable_libidn2:-Dlibidn2=enabled} \
        %{?_enable_polkit:-Dpolkit=enabled} \
        %{?_enable_efi:-Defi=true} \
        %{?_enable_vmspawn:-Dvmspawn=enabled} \
        -Dsbat-distro=%sbat_distro \
        -Dsbat-distro-generation=%sbat_distro_generation \
        -Dsbat-distro-summary=%sbat_distro_summary \
        -Dsbat-distro-pkgname=%sbat_distro_pkgname \
        -Dsbat-distro-version=%sbat_distro_version \
        -Dsbat-distro-url=%sbat_distro_url \
        %{?_enable_homed:-Dhomed=enabled} \
        %{?_enable_networkd:-Dnetworkd=true} \
        %{?_enable_resolve:-Dresolve=true} \
        -Ddns-servers="" \
        %{?_enable_timesyncd:-Dtimesyncd=true} \
        -Dntp-servers="" \
        %{?_enable_sysusers:-Dsysusers=true} \
        %{?_enable_tcb:-Dtcb=true} \
        %{?_enable_ldconfig:-Dldconfig=true} \
        -Dbootloader=%{?_enable_bootloader:enabled}%{!?_enable_bootloader:disabled} \
        -Dukify=%{?_enable_bootloader:enabled}%{!?_enable_bootloader:disabled} \
        -Dsysinstall=%{?_enable_sysinstall:true}%{!?_enable_sysinstall:false} \
        -Dfirstboot=%{?_enable_firstboot:true}%{!?_enable_firstboot:false} \
        %{?_enable_seccomp:-Dseccomp=enabled} \
        %{?_enable_ima:-Dima=true} \
        %{?_enable_selinux:-Dselinux=enabled} \
        %{?_enable_apparmor:-Dapparmor=true} \
        %{?_enable_utmp:-Dutmp=true} \
        %{?_disable_kill_user_processes:-Ddefault-kill-user-processes=false} \
        -Dfirst-boot-full-preset=true \
        -Ddefault-timeout-sec=45 \
        -Ddefault-user-timeout-sec=45 \
        -Doomd=true \
        -Dsysupdate=enabled \
        -Dsysupdated=enabled \
        -Dstatus-unit-format-default=combined \
        -Dfallback-hostname=localhost \
        -Ddefault-dnssec=no \
        -Ddefault-mdns=no \
        -Ddefault-llmnr=yes \
%ifnarch mipsel
        -Db_lto=true \
%else
        -Db_lto=false \
%endif
        -Db_pie=true \
        -Db_ndebug=false \
        -Dman=enabled \
        -Dcreate-log-dirs=false \
        -Durlify=false \
        -Dtests=unsafe \
        -Dinstall-tests=true \
        -Dversion-tag=%version-%release \
        -Dvcs-tag=false \
        -Dcertificate-root=/etc/pki/tls \
        -Ddocdir=%_defaultdocdir/%name-%version

%meson_build

%install
%meson_install

# Config files that were moved under /usr.
# We need to %%ghost them so that they are not removed on upgrades.
touch %buildroot%_sysconfdir/systemd/coredump.conf \
      %buildroot%_sysconfdir/systemd/homed.conf \
      %buildroot%_sysconfdir/systemd/journald.conf \
      %buildroot%_sysconfdir/systemd/journal-remote.conf \
      %buildroot%_sysconfdir/systemd/journal-upload.conf \
      %buildroot%_sysconfdir/systemd/logind.conf \
      %buildroot%_sysconfdir/systemd/networkd.conf \
      %buildroot%_sysconfdir/systemd/oomd.conf \
      %buildroot%_sysconfdir/systemd/pstore.conf \
      %buildroot%_sysconfdir/systemd/resolved.conf \
      %buildroot%_sysconfdir/systemd/sleep.conf \
      %buildroot%_sysconfdir/systemd/system.conf \
      %buildroot%_sysconfdir/systemd/timesyncd.conf \
      %buildroot%_sysconfdir/systemd/user.conf \
      %buildroot%_sysconfdir/udev/udev.conf \
      %buildroot%_sysconfdir/udev/iocost.conf

# remove .so file for the shared library, it's not supposed to be used
rm -f %buildroot%_systemd_dir/libsystemd-shared.so
# remove systemd rpm macros
rm -f %buildroot/usr/lib/rpm/macros.d/macros.systemd
# remove linuxia32.elf.stub
# debugedit: Failed to update file: invalid section entry size
%ifarch %ix86
rm -f %buildroot%_systemd_dir/boot/efi/linuxia32.elf.stub
%endif

%if_disabled bpf_framework
rm -f %buildroot%_systemd_dir/tests/unit-tests/manual/test-bpf-token
%endif

# Drop mkosi CI fixtures: their unit files trip sisyphus_check.
rm -rf %buildroot%_systemd_dir/tests/mkosi

%if_disabled tpm2
# for some weird reason, systemd still installs these man pages
# even though the corresponding binaries are not built
rm -vf %buildroot%_man1dir/systemd-measure*
rm -vf %buildroot%_man8dir/systemd-pcrfs*
rm -vf %buildroot%_man8dir/systemd-pcrphase*
rm -vf %buildroot%_man8dir/systemd-pcrmachine*
rm -vf %buildroot%_man8dir/systemd-pcrextend*
rm -vf %buildroot%_man8dir/systemd-pcrlock*
rm -vf %buildroot%_man8dir/systemd-tpm2*
%endif

%find_lang %name

# Make sure these directories are properly owned
mkdir -p %buildroot%_unitdir/{basic,dbus,default,graphical,poweroff,rescue,reboot,sysinit}.target.wants
%{?_enable_coredump:mkdir -p %buildroot%_unitdir/systemd-coredump@.service.wants}

install -m755 %SOURCE2 %buildroot%_systemd_dir/systemd-sysv-install

install -m644 %SOURCE4 %buildroot%_unitdir/altlinux-openresolv.path
install -m644 %SOURCE5 %buildroot%_unitdir/altlinux-openresolv.service
install -m644 %SOURCE68 %buildroot%_unitdir/altlinux-simpleresolv.path
install -m644 %SOURCE69 %buildroot%_unitdir/altlinux-simpleresolv.service
ln -r -s %buildroot%_unitdir/altlinux-openresolv.path %buildroot%_unitdir/multi-user.target.wants/altlinux-openresolv.path
ln -r -s %buildroot%_unitdir/altlinux-simpleresolv.path %buildroot%_unitdir/multi-user.target.wants/altlinux-simpleresolv.path
install -m644 %SOURCE6 %buildroot%_unitdir/altlinux-libresolv.path
install -m644 %SOURCE7 %buildroot%_unitdir/altlinux-libresolv.service
ln -r -s %buildroot%_unitdir/altlinux-libresolv.path %buildroot%_unitdir/multi-user.target.wants/altlinux-libresolv.path
install -m644 %SOURCE27 %buildroot%_unitdir/altlinux-first_time.service
ln -r -s %buildroot%_unitdir/altlinux-first_time.service %buildroot%_unitdir/basic.target.wants/altlinux-first_time.service

# ALT OCI registry mapping for `importctl pull-oci`, plus a short "alt" image alias
install -m644 %SOURCE95 %buildroot%_systemd_dir/oci-registry/registry.altlinux.org.oci-registry
ln -s registry.altlinux.org.oci-registry %buildroot%_systemd_dir/oci-registry/image.alt.oci-registry
# Restore the ALT Cloud image-signing key (cloud@altlinux.org) into the vendor import
# keyring used by importctl to verify pulled OCI images.
GNUPGHOME="$(mktemp -d)"; export GNUPGHOME
gpg --batch --no-tty --no-default-keyring \
    --keyring %buildroot%_systemd_dir/import-pubring.pgp \
    --import %SOURCE96
rm -f %buildroot%_systemd_dir/import-pubring.pgp~
rm -rf "$GNUPGHOME"
ln -s systemd-random-seed.service %buildroot%_unitdir/random.service
ln -s systemd-reboot.service %buildroot%_unitdir/reboot.service
ln -s systemd-halt.service %buildroot%_unitdir/halt.service
ln -s systemd-tmpfiles-setup.service %buildroot%_unitdir/tmpfiles.service

# Make sure the NTP units dir exists
mkdir -p %buildroot%_systemd_dir/ntp-units.d
mkdir -p %buildroot%_sysconfdir/systemd/ntp-units.d

# restore bind-mounts /var/run -> run and /var/lock -> /run/lock
# we don't have those directories symlinked
install -m644 %SOURCE23 %buildroot%_unitdir/var-lock.mount
install -m644 %SOURCE24 %buildroot%_unitdir/var-run.mount
ln -r -s %buildroot%_unitdir/var-lock.mount %buildroot%_unitdir/local-fs.target.wants
ln -r -s %buildroot%_unitdir/var-run.mount %buildroot%_unitdir/local-fs.target.wants

# turn off tmp.mount by default (ALT#29066)
rm -f %buildroot%_unitdir/tmp.mount
rm -f %buildroot%_unitdir/local-fs.target.wants/tmp.mount

find %buildroot \( -name '*.la' \) -exec rm {} \;
mkdir -p %buildroot/{sbin,bin}
ln -r -s %buildroot%_systemd_dir/systemd %buildroot/%_sbindir/systemd

# for compatibility with older systemd pkgs which expected it at /sbin/:
ln -r -s %buildroot%_bindir/systemctl %buildroot/%_sbindir/
ln -r -s %buildroot%_bindir/udevadm %buildroot/%_sbindir/

# add defaults services
ln -r -s %buildroot%_unitdir/remote-fs.target %buildroot%_unitdir/multi-user.target.wants
ln -r -s %buildroot%_unitdir/machines.target %buildroot%_unitdir/multi-user.target.wants
%if_enabled pstore
ln -r -s %buildroot%_unitdir/systemd-pstore.service %buildroot%_unitdir/sysinit.target.wants
%endif

%if_enabled timesyncd
# Upstream installs the dbus-org.freedesktop.* aliases as static symlinks for all
# the other services, but for timesyncd it only ships [Install]Alias=, so the alias
# is missing until the unit is enabled -- and dbus activation of
# org.freedesktop.timesync1 needs it (ALT#53694).
ln -s systemd-timesyncd.service %buildroot%_unitdir/dbus-org.freedesktop.timesync1.service
%endif

# create drop-in to prevent tty1 to be cleared
mkdir -p %buildroot%_unitdir/getty@tty1.service.d
cat > %buildroot%_unitdir/getty@tty1.service.d/noclear.conf << EOF
[Service]
# ensure tty1 isn't cleared
TTYVTDisallocate=no
EOF

# don't enable wall ask password service, it spams every console
rm -f %buildroot%_unitdir/multi-user.target.wants/systemd-ask-password-wall.path

%if_enabled firstboot
# don't run interactive systemd-firstboot on boot with empty machine-id
rm -f %buildroot%_unitdir/sysinit.target.wants/systemd-firstboot.service
%endif

# disable legacy services
ln -s /dev/null %buildroot%_unitdir/fbsetfont.service
ln -s /dev/null %buildroot%_unitdir/keytable.service
ln -s /dev/null %buildroot%_unitdir/killall.service
ln -s /dev/null %buildroot%_unitdir/single.service
ln -s /dev/null %buildroot%_unitdir/netfs.service

mkdir -p %buildroot%_modules_loaddir
# add example file for module load
install -Dm0644 %SOURCE9 %buildroot%_sysconfdir/modules-load.d/modules.conf
# create /etc/modules as a symlink to /etc/modules-load.d/modules.conf
ln -r -s %buildroot%_sysconfdir/modules-load.d/modules.conf %buildroot%_sysconfdir/modules

# create /etc/sysctl.conf as a symlink to /etc/sysctl.d/99-sysctl.conf
install -Dm0644 %SOURCE8 %buildroot%_sysconfdir/sysctl.d/99-sysctl.conf
ln -r -s %buildroot%_sysconfdir/sysctl.d/99-sysctl.conf %buildroot%_sysconfdir/sysctl.conf

# Make sure directories in /var exist
mkdir -p %buildroot%_sharedstatedir/%name/coredump
mkdir -p %buildroot%_sharedstatedir/%name/catalog
mkdir -p %buildroot%_sharedstatedir/%name/backlight
mkdir -p %buildroot%_sharedstatedir/%name/rfkill
mkdir -p %buildroot%_sharedstatedir/%name/linger
mkdir -p %buildroot%_sharedstatedir/%name/journal-upload
mkdir -p %buildroot%_sharedstatedir/private/systemd/journal-upload
mkdir -p %buildroot%_cachedir/private
mkdir -p %buildroot%_sharedstatedir/%name/timesync
touch %buildroot%_sharedstatedir/%name/catalog/database
touch %buildroot%_sysconfdir/udev/hwdb.bin
touch %buildroot%_sharedstatedir/%name/random-seed
touch %buildroot%_sharedstatedir/%name/timesync/clock
mkdir -p %buildroot%_logdir/journal
mkdir -p %buildroot%_logdir/private
%if_enabled microhttpd
mkdir -p %buildroot%_logdir/journal/remote
%endif
install -Dm0644 docs/var-log/README.logs %buildroot%_logdir/

# Create new-style configuration files so that we can ghost-own them
touch %buildroot%_sysconfdir/hostname
touch %buildroot%_sysconfdir/vconsole.conf
touch %buildroot%_sysconfdir/locale.conf
touch %buildroot%_sysconfdir/machine-info

# Make sure the system.conf drop-in dirs exist
mkdir -p %buildroot{%_systemd_dir,%_sysconfdir/systemd}/system.conf.d
mkdir -p %buildroot{%_systemd_dir,%_sysconfdir/systemd}/user.conf.d

install -d -m 0700 %buildroot%_sysconfdir/userdb

# Make sure the shutdown/sleep drop-in dirs exist
mkdir -p %buildroot%_systemd_dir/system-shutdown
mkdir -p %buildroot%_systemd_dir/system-sleep

# Make sure the *-environment-generators dirs exist
mkdir -p %buildroot%_user_env_gen_dir
mkdir -p %buildroot%_env_gen_dir
mkdir -p %buildroot%_sysconfdir/systemd/{system,user}-generators

# fix pam.d/systemd-user and pam.d/systemd-run0 for ALTLinux
install -m644 %SOURCE14 %buildroot%_sysconfdir/pam.d/systemd-user
install -m644 %SOURCE15 %buildroot%_sysconfdir/pam.d/systemd-run0

# Install ALTLinux default preset policy
mkdir -p %buildroot%_presetdir
mkdir -p %buildroot%_sysconfdir/systemd/{system,user}-preset
mkdir -p %buildroot%_systemd_dir/user-preset
mkdir -p %buildroot%_sysconfdir/systemd/user-preset
mkdir -p %buildroot%_user_presetdir
install -m 0644 %SOURCE34 %buildroot%_presetdir/
install -m 0644 %SOURCE35 %buildroot%_presetdir/
install -m 0644 %SOURCE36 %buildroot%_presetdir/
install -m 0644 %SOURCE36 %buildroot%_user_presetdir/
install -m 0644 %SOURCE37 %buildroot%_presetdir/
install -m 0644 %SOURCE38 %buildroot%_presetdir/

mkdir -p %buildroot%_systemd_dir/logind.conf.d

# systemd-oomd default configuration
install -D -m 0644 -t %buildroot%_systemd_dir/oomd.conf.d/ %SOURCE44
install -D -m 0644 -t %buildroot%_unitdir/system.slice.d/ %SOURCE45
install -D -m 0644 -t %buildroot%_unitdir/user.slice.d/ %SOURCE45
install -D -m 0644 -t %buildroot%_user_unitdir/slice.d/ %SOURCE45

# increase vm.max_map_count
install -D -m 0644 -t %buildroot%_sysctldir/ %SOURCE47

install -D -m 0664 -t %buildroot%_systemd_dir/network/ %SOURCE25

mkdir -p %buildroot%_sysconfdir/systemd/network
mkdir -p %buildroot%_sysconfdir/systemd/nspawn

# The following services are currently installed by initscripts
#pushd %%buildroot%%_unitdir/graphical.target.wants && {
#        rm -f display-manager.service
#        rm -f dm.service
#popd
#}

# Set up the pager to make it generally more useful
mkdir -p %buildroot%_sysconfdir/profile.d
cat > %buildroot%_sysconfdir/profile.d/systemd.sh << EOF
export SYSTEMD_PAGER="/usr/bin/less -FR"
EOF
chmod 755 %buildroot%_sysconfdir/profile.d/systemd.sh

install -m644 %SOURCE30 %buildroot%_sysctldir/49-coredump-disable.conf
# rpm posttrans filetriggers
install -pD -m755 %SOURCE71 %buildroot%_rpmlibdir/udev.filetrigger
install -pD -m755 %SOURCE72 %buildroot%_rpmlibdir/udev-hwdb.filetrigger
install -pD -m755 %SOURCE73 %buildroot%_rpmlibdir/systemd.filetrigger
install -pD -m755 %SOURCE74 %buildroot%_rpmlibdir/systemd-tmpfiles.filetrigger
install -pD -m755 %SOURCE75 %buildroot%_rpmlibdir/systemd-sysctl.filetrigger
install -pD -m755 %SOURCE76 %buildroot%_rpmlibdir/systemd-binfmt.filetrigger
install -pD -m755 %SOURCE77 %buildroot%_rpmlibdir/journal-catalog.filetrigger
install -pD -m755 %SOURCE78 %buildroot%_rpmlibdir/systemd-sysusers.filetrigger
install -pD -m755 %SOURCE79 %buildroot%_rpmlibdir/systemd-modules-load.filetrigger
install -pD -m755 %SOURCE80 %buildroot%_rpmlibdir/systemd-user.filetrigger

# alternatives
for f in busctl systemd-repart systemd-sysusers systemd-tmpfiles; do
        mv %buildroot%_bindir/$f %buildroot%_bindir/$f.shared
done
install -pD -m644 %SOURCE81 %buildroot/%_altdir/systemd-modules-load-shared
install -pD -m644 %SOURCE82 %buildroot/%_altdir/systemd-modules-load-standalone
install -pD -m644 %SOURCE83 %buildroot/%_altdir/systemd-repart-shared
install -pD -m644 %SOURCE84 %buildroot/%_altdir/systemd-repart-standalone
install -pD -m644 %SOURCE85 %buildroot/%_altdir/systemd-shutdown-shared
install -pD -m644 %SOURCE86 %buildroot/%_altdir/systemd-shutdown-standalone
install -pD -m644 %SOURCE87 %buildroot/%_altdir/systemd-sysctl-shared
install -pD -m644 %SOURCE88 %buildroot/%_altdir/systemd-sysctl-standalone
install -pD -m644 %SOURCE89 %buildroot/%_altdir/systemd-sysusers-shared
install -pD -m644 %SOURCE90 %buildroot/%_altdir/systemd-sysusers-standalone
install -pD -m644 %SOURCE91 %buildroot/%_altdir/systemd-tmpfiles-shared
install -pD -m644 %SOURCE92 %buildroot/%_altdir/systemd-tmpfiles-standalone
install -pD -m644 %SOURCE93 %buildroot/%_altdir/systemd-busctl-shared
install -pD -m644 %SOURCE94 %buildroot/%_altdir/systemd-busctl-standalone

cat >>%buildroot%_sysctldir/50-mmap-min-addr.conf <<EOF
# Indicates the amount of address space which a user process will be
# restricted from mmaping.  Since kernel null dereference bugs could
# accidentally operate based on the information in the first couple of
# pages of memory userspace processes should not be allowed to write to
# them.  By default, this value in kernel is set to 0 and no protections
# will be enforced by the security module.  Setting this value to
# something >= 32k will allow the vast majority of applications to work
# correctly and provide defense in depth against future potential kernel
# bugs.  This value is somewhat architecture-dependent, though.
# Recommended default for x86_64 is 65536.
vm.mmap_min_addr = %mmap_min_addr
EOF

# define default PATH for system and user
mkdir -p %buildroot%_systemd_dir/user.conf.d
install -m 0644 %SOURCE11 %buildroot%_systemd_dir/user.conf.d/env-path.conf
#mkdir -p %%buildroot%%_prefix/systemd/system.conf.d
#install -m 0644 %%SOURCE12 %%buildroot%%_prefix/systemd/system.conf.d/env-path.conf

#######
# UDEV
#######
mkdir -p %buildroot{%_initdir,%_sysconfdir/sysconfig}
install -p -m755 %SOURCE19 %buildroot%_initdir/udevd
install -p -m644 %SOURCE20 %buildroot%_sysconfdir/sysconfig/udevd

ln -s systemd-udevd.service %buildroot%_unitdir/udevd.service

# compatibility symlinks to udevd binary
ln -r -s %buildroot%_systemd_dir/systemd-udevd %buildroot%_prefix/lib/udev/udevd
ln -r -s %buildroot%_systemd_dir/systemd-udevd %buildroot%_sbindir/udevd

install -p -m644 %SOURCE22 %buildroot%_sysconfdir/scsi_id.config

# Install symlinks for rules which are needed in initramfs
mkdir -p %buildroot%_prefix/lib/udev/initramfs-rules.d
for f in \
    50-udev-default.rules \
    60-persistent-storage.rules \
    80-drivers.rules
do
    ln -s ../rules.d/"$f" \
        %buildroot%_prefix/lib/udev/initramfs-rules.d/
done
# Create ghost files
touch %buildroot%_sysconfdir/udev/hwdb.bin


echo ".so man8/systemd-udevd.8" > %buildroot%_man8dir/udevd.8

# https://bugzilla.redhat.com/show_bug.cgi?id=1378974
install -D -m644 -t %buildroot%_unitdir/systemd-udev-trigger.service.d/ %SOURCE10

%check
export LD_LIBRARY_PATH=$(pwd)/%{__builddir}/src/shared:$(pwd)/%{__builddir}
# Excluded: hasher mounts /proc with hidepid and /etc/login.defs is 0640;
# test-rpm-macros checks the upstream macros.systemd that ALT does not ship.
%__meson test --print-errorlogs -C %__builddir \
	--exclude test-sd-login \
	--exclude test-fileio \
	--exclude test-mountpoint-util \
	--exclude test-process-util \
	--exclude test-stat-util \
	--exclude test-uid-classification \
	--exclude test-rpm-macros

%pre
groupadd -r -f -g 84 systemd-journal >/dev/null 2>&1 ||:
groupadd -r -f -g 89 systemd-oom >/dev/null 2>&1 ||:
groupadd -r -f -g 62 empower >/dev/null 2>&1 ||:
useradd -g systemd-oom -c 'systemd Userspace OOM Killer' \
    -d /var/empty -s /dev/null -r -l -M -u 89 systemd-oom >/dev/null 2>&1 ||:

%post
systemd-machine-id-setup >/dev/null 2>&1 || :

systemctl daemon-reexec &>/dev/null || {
  # systemd v239 had bug #9553 in D-Bus authentication of the private socket,
  # which was later fixed in v240 by #9625.
  #
  # The end result is that a `systemctl daemon-reexec` call as root will fail
  # when upgrading from systemd v239, which means the system will not start
  # running the new version of systemd after this post install script runs.
  #
  # To work around this issue, let's fall back to using a `kill -TERM 1` to
  # re-execute the daemon when the `systemctl daemon-reexec` call fails.
  #
  # In order to prevent issues when the reason why the daemon-reexec failed is
  # not the aforementioned bug, let's only use this fallback when:
  #   - we're upgrading this RPM package; and
  #   - we confirm that systemd is running as PID1 on this system.
  if [ $1 -gt 1 ] && [ -d /run/systemd/system ] ; then
    kill -TERM 1 &>/dev/null || :
  fi
}

# Move old stuff around in /var/lib
[ -d %_sharedstatedir/%name/random-seed ] && rm -rf %_sharedstatedir/%name/random-seed >/dev/null 2>&1 || :
[ -e %_sharedstatedir/random-seed ] && mv %_sharedstatedir/random-seed %_sharedstatedir/%name/random-seed >/dev/null 2>&1 || :
[ -e %_sharedstatedir/backlight ] && mv %_sharedstatedir/backlight %_sharedstatedir/%name/backlight >/dev/null 2>&1 || :

%_systemd_dir/systemd-random-seed save >/dev/null 2>&1 || :

# rm symlinks for network.service
[ -L %_sysconfdir/systemd/system/network.target.wants/network.service ] && rm -f %_sysconfdir/systemd/system/network.target.wants/network.service  >/dev/null 2>&1 || :
[ -L %_sysconfdir/systemd/system/multi-user.target.wants/network.service ] && rm -f %_sysconfdir/systemd/system/multi-user.target.wants/network.service  >/dev/null 2>&1 || :

# rm symlinks for prefdm.service
[ -L %_sysconfdir/systemd/system/graphical.target.wants/prefdm.service ] && rm -f %_sysconfdir/systemd/system/graphical.target.wants/prefdm.service  >/dev/null 2>&1 || :

if [ $1 -eq 1 ] ; then
     # create /var/log/journal only on initial installation
     mkdir -p %_logdir/journal
fi

# Make sure new journal files will be owned by the "systemd-journal" group
chgrp systemd-journal /run/log/journal/ /run/log/journal/`cat /etc/machine-id 2> /dev/null` %_logdir/journal/ %_logdir/journal/`cat /etc/machine-id 2> /dev/null` >/dev/null 2>&1 || :
chmod g+s  /run/log/journal/ /run/log/journal/`cat /etc/machine-id 2> /dev/null` %_logdir/journal/ %_logdir/journal/`cat /etc/machine-id 2> /dev/null` >/dev/null 2>&1 || :

# Apply ACL to the journal directory
setfacl -Rnm g:wheel:rx,d:g:wheel:rx,g:adm:rx,d:g:adm:rx %_logdir/journal/ >/dev/null 2>&1 || :

# remove obsolete systemd-readahead file and services symlink
rm -f /.readahead > /dev/null 2>&1 || :
[ -L %_sysconfdir/systemd/system/default.target.wants/systemd-readahead-collect.service ] && rm -f %_sysconfdir/systemd/system/default.target.wants/systemd-readahead-collect.service
[ -L %_sysconfdir/systemd/system/default.target.wants/systemd-readahead-replay.service ] && rm -f %_sysconfdir/systemd/system/default.target.wants/systemd-readahead-replay.service
[ -L %_sysconfdir/systemd/system/system-update.target.wants/systemd-readahead-drop.service ] && rm -f %_sysconfdir/systemd/system/system-update.target.wants/systemd-readahead-drop.service


if [ $1 -eq 1 ] ; then
        # Enable the services we install by default
        systemctl preset-all >/dev/null 2>&1 || :
        systemctl --global preset-all >/dev/null 2>&1 || :
fi


# Migrate /etc/sysconfig/clock
SYSCONFIG_CLOCK=/etc/sysconfig/clock
if [ ! -L /etc/localtime -a -e "$SYSCONFIG_CLOCK" ] ; then
       . "$SYSCONFIG_CLOCK" >/dev/null 2>&1 || :
       if [ -n "$ZONE" -a -e "/usr/share/zoneinfo/$ZONE" ] ; then
              ln -sf "../usr/share/zoneinfo/$ZONE" /etc/localtime >/dev/null 2>&1 || :
       fi
fi
#rm -f "$SYSCONFIG_CLOCK" >/dev/null 2>&1 || :

# Migrate /etc/sysconfig/i18n
SYSCONFIG_I18N=/etc/sysconfig/i18n
if [ -e "$SYSCONFIG_I18N" -a ! -e /etc/locale.conf ]; then
        unset LANG
        unset LC_CTYPE
        unset LC_NUMERIC
        unset LC_TIME
        unset LC_COLLATE
        unset LC_MONETARY
        unset LC_MESSAGES
        unset LC_PAPER
        unset LC_NAME
        unset LC_ADDRESS
        unset LC_TELEPHONE
        unset LC_MEASUREMENT
        unset LC_IDENTIFICATION
        . "$SYSCONFIG_I18N" >/dev/null 2>&1 || :
        [ -n "$LANG" ] && echo LANG=$LANG > /etc/locale.conf 2>&1 || :
        [ -n "$LC_CTYPE" ] && echo LC_CTYPE=$LC_CTYPE >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_NUMERIC" ] && echo LC_NUMERIC=$LC_NUMERIC >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_TIME" ] && echo LC_TIME=$LC_TIME >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_COLLATE" ] && echo LC_COLLATE=$LC_COLLATE >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_MONETARY" ] && echo LC_MONETARY=$LC_MONETARY >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_MESSAGES" ] && echo LC_MESSAGES=$LC_MESSAGES >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_PAPER" ] && echo LC_PAPER=$LC_PAPER >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_NAME" ] && echo LC_NAME=$LC_NAME >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_ADDRESS" ] && echo LC_ADDRESS=$LC_ADDRESS >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_TELEPHONE" ] && echo LC_TELEPHONE=$LC_TELEPHONE >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_MEASUREMENT" ] && echo LC_MEASUREMENT=$LC_MEASUREMENT >> /etc/locale.conf 2>&1 || :
        [ -n "$LC_IDENTIFICATION" ] && echo LC_IDENTIFICATION=$LC_IDENTIFICATION >> /etc/locale.conf 2>&1 || :
fi
#rm -f "$SYSCONFIG_I18N" >/dev/null 2>&1 || :

# Migrate /etc/sysconfig/keyboard and /etc/sysconfig/consolefont
SYSCONFIG_KEYBOARD=/etc/sysconfig/keyboard
SYSCONFIG_CONSOLEFONT=/etc/sysconfig/consolefont
if [ -e "$SYSCONFIG_KEYBOARD" -a -e "$SYSCONFIG_CONSOLEFONT" -a ! -e /etc/vconsole.conf ]; then
        unset SYSFONT
        unset SYSFONTACM
        unset UNIMAP
        unset KEYTABLE
        [ -e "$SYSCONFIG_KEYBOARD" ] && . "$SYSCONFIG_KEYBOARD" >/dev/null 2>&1 || :
        [ -e "$SYSCONFIG_CONSOLEFONT" ] && . "$SYSCONFIG_CONSOLEFONT" >/dev/null 2>&1 || :
        [ -n "$SYSFONT" ] && echo FONT=$SYSFONT > /etc/vconsole.conf 2>&1 || :
        [ -n "$SYSFONTACM" ] && echo FONT_MAP=$SYSFONTACM >> /etc/vconsole.conf 2>&1 || :
        [ -n "$UNIMAP" ] && echo FONT_UNIMAP=$UNIMAP >> /etc/vconsole.conf 2>&1 || :
        [ -n "$KEYTABLE" ] && echo KEYMAP=$KEYTABLE >> /etc/vconsole.conf 2>&1 || :
fi
#rm -f "$SYSCONFIG_KEYBOARD" >/dev/null 2>&1 || :
#rm -f "$SYSCONFIG_CONSOLEFONT" >/dev/null 2>&1 || :

# Migrate HOSTNAME= from /etc/sysconfig/network
SYSCONFIG_NETWORK=/etc/sysconfig/network
if [ -e "$SYSCONFIG_NETWORK" -a ! -e /etc/hostname ]; then
        unset HOSTNAME
        . "$SYSCONFIG_NETWORK" >/dev/null 2>&1 || :
        [ -n "$HOSTNAME" ] && echo $HOSTNAME > /etc/hostname 2>&1 || :
fi
#sed -i '/^HOSTNAME=/d' "$SYSCONFIG_NETWORK" >/dev/null 2>&1 || :


%post_systemd_postponed systemd-timedated.service systemd-hostnamed.service systemd-journald.service systemd-localed.service systemd-userdbd.service systemd-oomd.service

# v260 dropped the static autovt@.service alias, logind needs it to start a getty
# on every VT.  Enable getty@.service once on upgrade, unless the alias is already
# there -- it may point to kmsconvt@.service (ALT#60052).
%triggerpostun -- systemd < 1:260.4-alt2
if [ ! -e %_unitdir/autovt@.service ] && \
   [ ! -e %_sysconfdir/systemd/system/autovt@.service ]; then
        systemctl --no-reload enable getty@.service >/dev/null 2>&1 ||:
fi


%if_enabled networkd
%pre networkd
groupadd -r -f -g 85 systemd-network >/dev/null 2>&1 ||:
useradd -g systemd-network -c 'systemd Network Management' \
    -d /var/empty -s /dev/null -r -l -M -u 85 systemd-network >/dev/null 2>&1 ||:

%post networkd
%post_systemd_postponed systemd-networkd.service systemd-networkd.socket systemd-networkd-varlink.socket systemd-networkd-varlink-metrics.socket systemd-networkd-resolve-hook.socket systemd-networkd-wait-online.service systemd-network-generator.service systemd-networkd-persistent-storage.service
# resolved is installed before 85-networkd.preset (Requires), so preset it here.
# Initial install only: upgrades from the old networkd keep resolved state.
if [ $1 -eq 1 ] && sd_booted; then
        systemctl --no-reload preset systemd-resolved.service || :
fi

%preun networkd
%systemd_preun systemd-networkd.service systemd-networkd.socket systemd-networkd-varlink.socket systemd-networkd-varlink-metrics.socket systemd-networkd-resolve-hook.socket systemd-networkd-wait-online.service systemd-network-generator.service systemd-networkd-persistent-storage.service
%endif

%if_enabled resolve
%pre resolved
groupadd -r -f -g 86 systemd-resolve >/dev/null 2>&1 ||:
useradd -g systemd-resolve -c 'systemd Resolver' \
    -d /var/empty -s /dev/null -r -l -M -u 86 systemd-resolve >/dev/null 2>&1 ||:

%post resolved
# No preset: upgrading from the old networkd installs resolved anew ($1 = 1),
# preset would reset its state.  It is preset by networkd instead.
if sd_booted; then
        systemctl daemon-reload
        /lib/systemd/systemd-update-helper mark-restart-system-units systemd-resolved.service || :
fi

%preun resolved
%systemd_preun systemd-resolved.service
%endif

%if_enabled coredump
%pre coredump
groupadd -r -f -g 88 systemd-coredump >/dev/null 2>&1 ||:
useradd -g systemd-coredump -c 'systemd Core Dumper' \
    -d /var/empty -s /dev/null -r -l -M -u 88 systemd-coredump >/dev/null 2>&1 ||:

%post coredump
# The static socket is not started until reboot, and the kernel helper drops core dumps meanwhile.
if sd_booted; then
        systemctl daemon-reload
        systemctl --no-block start systemd-coredump.socket || :
fi

%preun coredump
%systemd_preun systemd-coredump.socket
%endif

%if_enabled timesyncd
%pre timesyncd
groupadd -r -f -g 87 systemd-timesync >/dev/null 2>&1 ||:
useradd -g systemd-timesync -c 'systemd Time Synchronization' \
    -d /var/empty -s /dev/null -r -l -M -u 87 systemd-timesync >/dev/null 2>&1 ||:


%post timesyncd
if [ -L %_sharedstatedir/%name/timesync ]; then
    rm %_sharedstatedir/%name/timesync
    mv %_sharedstatedir/private/systemd/timesync %_sharedstatedir/%name/timesync
fi
if [ -f %_sharedstatedir/%name/clock ] ; then
    mkdir -p %_sharedstatedir/%name/timesync
    mv %_sharedstatedir/%name/clock %_sharedstatedir/%name/timesync/
fi

%post_systemd_postponed systemd-timesyncd.service

%preun timesyncd
%systemd_preun systemd-timesyncd.service

%endif

%post homed
%post_systemd_postponed systemd-homed.service

%preun homed
%systemd_preun systemd-homed.service

%post container
%post_systemd_postponed systemd-mountfsd.socket systemd-nsresourced.socket machines.target

%preun container
%systemd_preun systemd-mountfsd.socket systemd-nsresourced.socket machines.target

%if_enabled bootloader
%post boot-tools
%post_systemd_postponed systemd-sysupdate-notify-bootctl.socket

%preun boot-tools
%systemd_preun systemd-bootctl.socket systemd-sysupdate-notify-bootctl.socket
%endif

%post boot
%post_systemd_postponed systemd-boot-update.service systemd-boot-clear-sysfail.service
if bootctl --quiet is-installed >/dev/null 2>&1 ; then
        bootctl --no-variables --graceful update || echo "** WARNING: systemd-boot update failed"
fi

%preun boot
%systemd_preun systemd-boot-update.service systemd-boot-clear-sysfail.service

%if_enabled sysinstall
%preun sysinstall
%systemd_preun systemd-sysinstall.socket
%endif

%post -n libnss-systemd
if [ -f /etc/nsswitch.conf ] ; then
            grep -E -q '^(passwd|shadow|group|gshadow):.* systemd' /etc/nsswitch.conf ||
            sed -i.rpmorig -r -e '
                s/^(passwd|shadow|gshadow):.*/& systemd/
                s/^(group:.*)(\s+role)?\s*$/\1 [SUCCESS=merge] systemd\2/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
    # Fix: add systemd to shadow and gshadow
            grep -E -q '^(shadow|gshadow):.* systemd' /etc/nsswitch.conf ||
            sed -i.rpmorig -r -e '
                s/^(shadow|gshadow):.*/& systemd/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
    # Fix: add [SUCCESS=merge] before systemd to group
            grep -E -q '^group:.*\[SUCCESS=merge\] systemd' /etc/nsswitch.conf ||
            sed -i.rpmorig -r -e '
                s/^(group:.*)(systemd)/\1[SUCCESS=merge] \2/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
    # Fix: delete duplicates [SUCCESS=merge]
            # grep -E -q '^group:.*( \[SUCCESS=merge\]){2,}' /etc/nsswitch.conf &&
            sed -i.rpmorig -r -e '
                 s/( \[SUCCESS=merge\])+/ \[SUCCESS=merge\]/
                 ' /etc/nsswitch.conf >/dev/null 2>&1 || :
fi
update_chrooted all

%postun -n libnss-systemd
if [ "$1" = "0" ]; then
        if [ -f /etc/nsswitch.conf ] ; then
                sed -i.rpmorig -r -e '
                        /^(passwd|group):/ !b
                        s/[[:blank:]]+systemd\>//
                        ' /etc/nsswitch.conf >/dev/null 2>&1 || :
        fi
fi
update_chrooted all

%post -n libnss-resolve
if [ -f /etc/nsswitch.conf ] ; then
        grep -E -q '^hosts:.* resolve' /etc/nsswitch.conf ||
        sed -i.rpmorig -r -e '
                s/^(hosts:.*)(files)/\1resolve [!UNAVAIL=return] \2/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
fi
update_chrooted all

%postun -n libnss-resolve
if [ "$1" = "0" ]; then
        if [ -f /etc/nsswitch.conf ] ; then
                sed -i.rpmorig -e '
                        /^hosts:/ !b
                        s/[[:blank:]]\+resolve\+[[:blank:]]*\[[^]]*\]*/      /
                        ' /etc/nsswitch.conf >/dev/null 2>&1 || :
        fi
fi
update_chrooted all

%post -n libnss-myhostname
if [ -f /etc/nsswitch.conf ] ; then
        grep -E -q '^hosts:.* myhostname' /etc/nsswitch.conf ||
        sed -i.rpmorig -r -e '
                s/^(hosts:.*)(dns)/\1myhostname \2/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
    # Fix: move myhostname before dns
    if grep -E -q '^hosts:.* dns myhostname' /etc/nsswitch.conf ; then
        sed -i.rpmorig -r -e '
                s/^(hosts.*)(dns) (myhostname)/\1\3 \2/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
    fi
    # Fix: move myhostname after files
    if grep -E -q '^hosts:.* myhostname.*files' /etc/nsswitch.conf ; then
        sed -i.rpmorig -r -e '
		s/^(hosts):(.*) myhostname(.*) files(.*)/\1:\2 files myhostname\3\4/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
    fi
fi
update_chrooted all

%postun -n libnss-myhostname
if [ "$1" = "0" ]; then
        if [ -f /etc/nsswitch.conf ] ; then
                sed -i.rpmorig -e '
                        /^hosts:/ !b
                        s/[[:blank:]]\+myhostname\>//
                        ' /etc/nsswitch.conf >/dev/null 2>&1 || :
        fi
fi
update_chrooted all

%post -n libnss-mymachines
if [ -f /etc/nsswitch.conf ] ; then
        grep -E -q '^hosts:.* mymachines' /etc/nsswitch.conf ||
        sed -i.rpmorig -r -e '
                s/^(hosts):([ \t]*)(\s+)/\1:\2 mymachines\3/
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :

# Cleanup. sinse v246 nss-mymachines: drop support for UID/GID resolving
        grep -v -E -q '^(passwd|group):.* mymachines' /etc/nsswitch.conf ||
        sed -i.rpmorig -r -e '
                /^(passwd|group):/ !b
                s/[[:blank:]]+mymachines\>//
                ' /etc/nsswitch.conf >/dev/null 2>&1 || :
fi
update_chrooted all

%postun -n libnss-mymachines
if [ "$1" = "0" ]; then
        if [ -f /etc/nsswitch.conf ] ; then
                sed -i.rpmorig -e '
                        /^hosts:/ !b
                        s/[[:blank:]]\+mymachines\>//
                        ' /etc/nsswitch.conf >/dev/null 2>&1 || :

        fi
fi

update_chrooted all

%if_enabled microhttpd
%pre journal-remote
groupadd -r -f -g 90 systemd-journal-remote ||:
useradd -g systemd-journal-remote -c 'Journal Remote' \
    -d %_logdir/journal/remote -s /dev/null -r -l -u 90 systemd-journal-remote >/dev/null 2>&1 ||:

%post journal-remote
%post_systemd_postponed systemd-journal-gatewayd.service systemd-journal-remote.service
%if_enabled libcurl
%post_systemd_postponed systemd-journal-upload.service
%endif

%preun journal-remote
%systemd_preun systemd-journal-gatewayd.service systemd-journal-remote.service systemd-journal-gatewayd.socket systemd-journal-remote.socket
%if_enabled libcurl
%systemd_preun systemd-journal-upload.service
%endif

if [ $1 -eq 1 ] ; then
    if [ -f %_sharedstatedir/%name/journal-upload/state -a ! -L %_sharedstatedir/%name/journal-upload ] ; then
        mkdir -p %_sharedstatedir/private/systemd/journal-upload
        mv %_sharedstatedir/%name/journal-upload/state %_sharedstatedir/private/systemd/journal-upload/
        rmdir %_sharedstatedir/%name/journal-upload || :
     fi
fi
%endif

%pre -n udev
groupadd -r -f -g 22 cdrom >/dev/null 2>&1 ||:
groupadd -r -f -g 60 tape >/dev/null 2>&1 ||:
groupadd -r -f dialout >/dev/null 2>&1 ||:
groupadd -r -f -g 57 input >/dev/null 2>&1 ||:
groupadd -r -f -g 61 video >/dev/null 2>&1 ||:
groupadd -r -f -g 58 render >/dev/null 2>&1 ||:
groupadd -r -f -g 59 sgx >/dev/null 2>&1 ||:
groupadd -r -f -g 36 vmusers >/dev/null 2>&1 ||:
groupadd -r -f -g 56 clock >/dev/null 2>&1 ||:

%post -n udev
systemd-hwdb update &>/dev/null
%post_service udevd

%preun -n udev
%preun_service udevd

%triggerpostun -n udev -- udev < 1:257.5-alt1
src=/etc/udev/udev.conf
dst=/etc/sysconfig/udevd
if [ -f $src ]; then
        if grep -q udev_tmpfs $src; then
                mv -fv $src $dst
        fi
fi

%pre sysctl-common
src=/etc/sysctl.conf
dst=/etc/sysctl.d/99-sysctl.conf.rpmmove
rm -f $dst
if [ -s $src -a ! -L $src ]; then
        cp -a $src $dst
fi

%post sysctl-common
src=/etc/sysctl.conf.rpmsave
dst=/etc/sysctl.d/99-sysctl.conf
tmp=$dst.rpmmove
new=$dst.rpmnew
if [ -s $tmp ]; then
        if cmp -s $src $tmp; then
            mv -v -f $dst $new
            mv -v $src $dst
        fi
        rm -f $tmp
fi


%pre modules-common
src=/etc/modules
dst=/etc/modules-load.d/modules.conf.rpmmove
rm -f $dst
if [ -s $src -a ! -L $src ]; then
        cp -a $src $dst
fi

%post modules-common
src=/etc/modules.rpmsave
dst=/etc/modules-load.d/modules.conf
tmp=$dst.rpmmove
new=$dst.rpmnew
if [ -s $tmp ]; then
        if cmp -s $src $tmp; then
            mv -v -f $dst $new
            mv -v $src $dst
        fi
        rm -f $tmp
fi

%files filesystem
%dir %_sysconfdir/systemd
%dir %_sysconfdir/systemd/system
%dir %_sysconfdir/systemd/system.conf.d
%dir %_sysconfdir/systemd/user
%dir %_sysconfdir/systemd/user.conf.d
%dir %_sysconfdir/systemd/ntp-units.d
%dir %_sysconfdir/systemd/system-generators
%dir %_sysconfdir/systemd/user-generators
%dir %_sysconfdir/systemd/system-preset
%dir %_sysconfdir/systemd/user-preset
%dir %_sysconfdir/user-tmpfiles.d
%dir %_systemd_dir
%dir %_systemd_dir/profile.d
%dir %_systemd_dir/system.conf.d
%dir %_systemd_dir/user.conf.d
%dir %_systemd_dir/logind.conf.d
%dir %_systemd_dir/oomd.conf.d
%dir %_systemd_dir/ntp-units.d
%dir %_systemd_dir/system-shutdown
%dir %_systemd_dir/system-sleep
%dir %_systemd_dir/catalog
%dir %_systemd_dir/varlink-bridges
%dir %_env_dir
%dir %_unitdir
%dir %_user_unitdir
%dir %_user_presetdir
%dir %_user_gen_dir
%dir %_user_env_gen_dir
%dir %_gen_dir
%dir %_env_gen_dir
%dir %_presetdir
%dir %_datadir/systemd
%dir %_datadir/user-tmpfiles.d
%dir %_sharedstatedir/%name
%dir %_sharedstatedir/%name/catalog
%dir %_sysconfdir/kernel
%dir %_sysconfdir/kernel/install.d
%dir %_prefix/lib/kernel
%dir %_kernel_installdir
%dir %_systemd_dir/initrd-preset

%files -f %name.lang
%_sbindir/init
%_sbindir/reboot
%_sbindir/halt
%_sbindir/poweroff
%_sbindir/shutdown
%_man1dir/init*
%_man8dir/halt*
%_man8dir/reboot*
%_man8dir/shutdown*
%_man8dir/poweroff*

%_systemd_dir/user.conf.d/env-path.conf

%config %_sysconfdir/profile.d/systemd.sh
%_sysconfdir/profile.d/70-systemd-shell-extra.sh
%_sysconfdir/profile.d/80-systemd-osc-context.sh
%_systemd_dir/profile.d/*

%_tmpfilesdir/systemd-nologin.conf
%_tmpfilesdir/systemd.conf
%_tmpfilesdir/journal-nocow.conf
%_tmpfilesdir/provision.conf
%_tmpfilesdir/credstore.conf
%_tmpfilesdir/20-systemd-osc-context.conf
%_tmpfilesdir/20-systemd-shell-extra.conf
%_tmpfilesdir/20-systemd-ssh-generator.conf
%_tmpfilesdir/20-systemd-stub.conf
%_tmpfilesdir/20-systemd-userdb.conf

%_xdgconfigdir/%name
%_x11sysconfdir/xinit.d/50-systemd-user.sh

%ghost %config(noreplace) %_sysconfdir/systemd/journald.conf
%ghost %config(noreplace) %_sysconfdir/systemd/sleep.conf
%ghost %config(noreplace) %_sysconfdir/systemd/system.conf
%ghost %config(noreplace) %_sysconfdir/systemd/user.conf
%_systemd_dir/journald.conf
%_systemd_dir/sleep.conf
%_systemd_dir/system.conf
%_systemd_dir/user.conf

%_systemd_dir/ssh_config.d
%_systemd_dir/sshd_config.d
%_sysconfdir/openssh/ssh_config.d/20-systemd-ssh-proxy.conf
%_sysconfdir/openssh/sshd_config.d/20-systemd-userdb.conf
%config %_sysconfdir/pam.d/systemd-run0

%_rpmlibdir/systemd.filetrigger
%_rpmlibdir/systemd-user.filetrigger

%if "%_libdir" == "/usr/lib64"
%dir %_libdir/%name
%endif
%_libdir/%name/libsystemd-core-%ver_major.so
%_libdir/%name/libsystemd-shared-%ver_major.so

%_modprobedir/README
%_sysctldir/README
%_sysusersdir/README
%_tmpfilesdir/README

%_sbindir/systemctl
%_bindir/systemctl
%_man1dir/systemctl.*

%_bindir/journalctl
%_man1dir/journalctl.*
%if_enabled sysusers
%_sysusersdir/systemd-journal.conf
%endif

%_bindir/systemd-escape
%_mandir/*/*escape*

%_bindir/systemd-creds
%_man1dir/systemd-creds*

%_bindir/systemd-tmpfiles.shared
%_altdir/systemd-tmpfiles-shared
%_mandir/*/*tmpfiles*
%_tmpfilesdir/systemd-tmp.conf
%_systemd_dir/systemd-binfmt
%_rpmlibdir/systemd-binfmt.filetrigger
%_mandir/*/*binfmt*

%_bindir/systemd-sysusers.shared
%_altdir/systemd-sysusers-shared
%_man8dir/*sysusers*
%exclude %_man8dir/systemd-sysusers.service.*

%_systemd_dir/systemd-modules-load
%_altdir/systemd-modules-load-shared
%_mandir/*/*modules-load*

%_bindir/systemd-repart.shared
%_altdir/systemd-repart-shared
%_mandir/*/*repart*
%_systemd_dir/repart

%_systemd_dir/systemd-shutdown
%_altdir/systemd-shutdown-shared
%_man8dir/systemd-shutdown*

%_systemd_dir/systemd-sysctl
%_altdir/systemd-sysctl-shared
%_mandir/*/*sysctl*

%_systemd_dir/systemd-backlight
%_mandir/*/*backlight*
%ghost %dir %_sharedstatedir/%name/backlight

%_systemd_dir/systemd-battery-check
%_mandir/*/*battery-check*

%_bindir/systemd-machine-id-setup
%_man1dir/systemd-machine-id-setup.*
%_man5dir/machine-id.*
%_man5dir/machine-info.*
%_man8dir/systemd-machine-id-*
%_man8dir/systemd-machine-tag@*

%_bindir/systemd-confext
%_man8dir/systemd-confext.*

%_bindir/systemd-sysext
%_man8dir/systemd-sysext.*

%_bindir/systemd-cryptenroll
%_man1dir/systemd-cryptenroll.*
%_man5dir/veritytab.*

%_bindir/varlinkctl
%_man1dir/varlinkctl.*

%_systemd_dir/systemd-executor
%_systemd_dir/systemd-storagetm
%_man8dir/systemd-storagetm.*

%_bindir/systemd-pty-forward
%_man1dir/systemd-pty-forward.*

%if_enabled firstboot
%_bindir/systemd-firstboot
%_man1dir/systemd-firstboot.*
%endif

%if_enabled qrencode
%_systemd_dir/systemd-bsod
%_man8dir/systemd-bsod.*
%endif

%ghost %config(noreplace) %_sysconfdir/machine-info
%ghost %config(noreplace) %_sysconfdir/hostname
%ghost %config(noreplace) %_sysconfdir/vconsole.conf
%ghost %config(noreplace) %_sysconfdir/locale.conf

%_sbindir/systemd
%_bindir/systemd-ask-password
%_bindir/systemd-inhibit

%_bindir/systemd-notify
%_bindir/systemd-tty-ask-password-agent

%if_enabled pstore
%ghost %config(noreplace) %_sysconfdir/systemd/pstore.conf
%_systemd_dir/pstore.conf
%_systemd_dir/systemd-pstore
%_man5dir/pstore.*
%_man8dir/systemd-pstore.*
%_tmpfilesdir/systemd-pstore.conf
%endif

%_bindir/busctl.shared
%_altdir/systemd-busctl-shared

%_bindir/systemd-socket-activate
%_bindir/systemd-cat
%_bindir/systemd-cgls
%_bindir/systemd-cgtop
%_bindir/systemd-delta
%_bindir/systemd-detect-virt
%_bindir/systemd-dissect
%_sbindir/mount.ddi
%_bindir/systemd-id128
%_bindir/systemd-mount
%_bindir/systemd-umount
%_bindir/systemd-path
%_bindir/systemd-run
%_bindir/systemd-vpick
%_bindir/run0
%_bindir/loginctl
%_systemd_dir/systemd-logind
%_bindir/userdbctl
%_systemd_dir/systemd-userdbd
%_systemd_dir/systemd-userwork
%_bindir/hostnamectl
%_systemd_dir/systemd-hostnamed
%_bindir/localectl
%_systemd_dir/systemd-localed
%_bindir/timedatectl
%_systemd_dir/systemd-timedated
%_bindir/oomctl
%_systemd_dir/systemd-oomd
%ghost %config(noreplace) %_sysconfdir/systemd/oomd.conf
%_systemd_dir/oomd.conf
%if_enabled sysusers
%_sysusersdir/systemd-oom.conf
%endif
%_bindir/systemd-stdio-bridge
%_man1dir/systemd-stdio-bridge*
%_systemd_dir/systemd
%_bindir/systemd-ac-power
%if_enabled libcryptsetup
%_bindir/systemd-cryptsetup
%_systemd_dir/systemd-cryptsetup
%_systemd_dir/systemd-integritysetup
%_systemd_dir/systemd-veritysetup
%_man5dir/crypttab*
%_man5dir/integritytab*
%_mandir/*/*cryptsetup*
%_man8dir/systemd-integritysetup*
%_man8dir/systemd-veritysetup*
%if_enabled tpm2
%_libdir/cryptsetup/libcryptsetup-token-systemd-tpm2.so
%endif
%if_enabled libfido2
%_libdir/cryptsetup/libcryptsetup-token-systemd-fido2.so
%endif
%if_enabled p11kit
%_libdir/cryptsetup/libcryptsetup-token-systemd-pkcs11.so
%endif
%endif
%_systemd_dir/systemd-boot-check-no-failures
%_systemd_dir/systemd-factory-reset
%_systemd_dir/systemd-fsck
%_systemd_dir/systemd-growfs
%_systemd_dir/systemd-hibernate-resume
%_systemd_dir/systemd-journald
%_systemd_dir/systemd-makefs
%_systemd_dir/systemd-quotacheck
%_systemd_dir/systemd-random-seed
%_systemd_dir/systemd-remount-fs
%_systemd_dir/systemd-reply-password
%_systemd_dir/systemd-rfkill
%_systemd_dir/systemd-sleep
%_systemd_dir/systemd-socket-proxyd
%_systemd_dir/systemd-ssh-issue
%_systemd_dir/systemd-ssh-proxy
%_systemd_dir/systemd-update-done
%_systemd_dir/systemd-update-helper
%_systemd_dir/systemd-update-utmp
%_systemd_dir/systemd-user-runtime-dir
%_systemd_dir/systemd-user-sessions
%_systemd_dir/systemd-validatefs
%_systemd_dir/systemd-vconsole-setup
%_systemd_dir/systemd-volatile-root
%_systemd_dir/systemd-sysroot-fstab-check
%_systemd_dir/systemd-sysv-install
%_systemd_dir/systemd-sulogin-shell
%_systemd_dir/systemd-xdg-autostart-condition
%_man5dir/systemd.pcrlock*
%_systemd_dir/systemd-sbsign
%_man1dir/systemd-sbsign*
%_systemd_dir/systemd-keyutil
%_man1dir/systemd-keyutil*
%if_enabled tpm2
%_systemd_dir/systemd-measure
%_systemd_dir/systemd-pcrlock
%_prefix/lib/pcrlock.d
%if_enabled bootloader
%_systemd_dir/systemd-pcrextend
%_systemd_dir/systemd-tpm2-setup
%_systemd_dir/systemd-tpm2-clear
%_systemd_dir/systemd-tpm2-swtpm
%_man8dir/systemd-pcrosseparator*
%_man1dir/systemd-measure*
%_man8dir/systemd-pcrlock*
%_man8dir/systemd-pcrfs*
%_man8dir/systemd-pcrphase*
%_man8dir/systemd-pcrmachine*
%_man8dir/systemd-pcrextend*
%_man8dir/systemd-tpm2*
%endif
%endif

%_env_dir/99-environment.conf
%_mandir/man[58]/*environment*
#%%dir %%_systemd_dir/system.conf.d
#%%_systemd_dir/system.conf.d/env-path.conf

%_unitdir/*
%_gen_dir/*
%_user_unitdir/*
%_user_presetdir/*
%_user_gen_dir/*
%_user_env_gen_dir/*
%_systemd_dir/initrd-preset/*

%exclude %_gen_dir/systemd-import-generator
%exclude %_unitdir/system.slice.d/10-oomd-per-slice-defaults.conf
%exclude %_unitdir/user.slice.d/10-oomd-per-slice-defaults.conf
%exclude %_user_unitdir/slice.d/10-oomd-per-slice-defaults.conf

%if_enabled networkd
%exclude %_unitdir/*networkd*
%exclude %_unitdir/systemd-network-generator.service
%exclude %_unitdir/*resolv*
%exclude %_unitdir/*/*resolv*
%endif
%if_enabled resolve
%exclude %_unitdir/*resolved*
%endif
%if_enabled timesyncd
%exclude %_unitdir/*timesyncd*
%exclude %_unitdir/*time-wait-sync*
%exclude %_unitdir/dbus-org.freedesktop.timesync1.service
%endif
%if_enabled microhttpd
%exclude %_unitdir/systemd-journal-gatewayd*
%exclude %_unitdir/systemd-journal-remote*
%endif
%if_enabled libcurl
%exclude %_unitdir/systemd-journal-upload*
%endif
%if_enabled bootloader
%exclude %_unitdir/systemd-bootctl.socket
%exclude %_unitdir/*/systemd-bootctl.socket
%exclude %_unitdir/systemd-bootctl@.service
%exclude %_unitdir/systemd-sysupdate-notify-bootctl.socket
%exclude %_unitdir/systemd-sysupdate-notify-bootctl@.service
%endif
%if_enabled efi
%exclude %_unitdir/systemd-boot-random-seed.service
%exclude %_unitdir/*/systemd-boot-random-seed.service
%exclude %_unitdir/systemd-bless-boot.service
%exclude %_unitdir/systemd-boot-update.service
%exclude %_unitdir/systemd-boot-clear-sysfail.service
%endif
%if_enabled coredump
%exclude %_unitdir/systemd-coredump*
%exclude %_unitdir/*/systemd-coredump*
%endif
%if_enabled homed
%exclude %_unitdir/systemd-homed*
%endif

%exclude %_unitdir/*udev*
%exclude %_unitdir/*/*udev*

%exclude %_unitdir/*.machine1.*
%exclude %_unitdir/*.import1.*
%exclude %_unitdir/*.portable1.*
%exclude %_unitdir/systemd-machined.*
%exclude %_unitdir/systemd-importd.*
%exclude %_unitdir/sockets.target.wants/systemd-machined.socket
%exclude %_unitdir/sockets.target.wants/systemd-importd.socket
%exclude %_unitdir/machine.slice
%exclude %_unitdir/machines.target
%exclude %_unitdir/machines.target.wants
%exclude %_unitdir/*/machines.target
%exclude %_unitdir/var-lib-machines.mount
%exclude %_unitdir/*/var-lib-machines.mount
%exclude %_unitdir/systemd-mountfsd.*
%exclude %_unitdir/systemd-nsresourced.*
%exclude %_unitdir/systemd-nspawn@.service
%if_enabled vmspawn
%exclude %_unitdir/systemd-vmspawn@.service
%endif
%exclude %_unitdir/*/systemd-sysusers.service
%exclude %_unitdir/systemd-sysusers.service
%exclude %_unitdir/systemd-portabled.service
%if_enabled sysinstall
%exclude %_unitdir/systemd-sysinstall*
%exclude %_unitdir/*/systemd-sysinstall*
%endif
%exclude %_user_unitdir/*.machine1.*
%exclude %_user_unitdir/*.import1.*
%exclude %_user_unitdir/*.portable1.*
%exclude %_user_unitdir/systemd-machined.*
%exclude %_user_unitdir/systemd-importd.*
%exclude %_user_unitdir/sockets.target.wants/systemd-machined.socket
%exclude %_user_unitdir/sockets.target.wants/systemd-importd.socket
%exclude %_user_unitdir/machine.slice
%exclude %_user_unitdir/machines.target
%exclude %_user_unitdir/systemd-nspawn@.service
%if_enabled vmspawn
%exclude %_user_unitdir/systemd-vmspawn@.service
%endif
%exclude %_user_unitdir/systemd-portabled.service
%exclude %_user_unitdir/portable

%_man1dir/busctl.*
%_man1dir/run0.*
%_man1dir/systemd-ac-power.*
%_mandir/*/systemd-ask-password*
%_man1dir/systemd-cat.*
%_man1dir/systemd-cgls.*
%_man1dir/systemd-cgtop.*
%_man1dir/systemd-delta.*
%_man1dir/systemd-detect-virt.*
%_man1dir/systemd-dissect.*
%_man1dir/mount.ddi.*
%_man1dir/systemd-inhibit.*
%_man1dir/systemd-id128.*
%_man1dir/systemd-mount.*
%_man1dir/systemd-umount.*
%_man1dir/systemd-notify.*
%_man1dir/systemd-path.*
%_man1dir/systemd-run.*
%_man1dir/systemd-vpick.*
%_man1dir/systemd-socket-activate.*
%_mandir/*/systemd-ssh*
%_mandir/*/systemd-tty-ask-password*
%_man1dir/systemd.*
%_mandir/*/*journald*
%_man5dir/capsule*
%_man5dir/localtime*
%_man5dir/*-release*
%_man5dir/*sleep.conf*
%_man5dir/*system.conf*
%_man5dir/*systemd1*
%_man5dir/*user*
%_man5dir/systemd.automount*
%_man5dir/systemd.exec*
%_man5dir/systemd.kill*
%_man5dir/systemd.mount*
%_man5dir/systemd.path*
%_man5dir/systemd.preset*
%_man5dir/systemd.resource-control*
%_man5dir/systemd.scope*
%_man5dir/systemd.service*
%_man5dir/systemd.slice*
%_man5dir/systemd.socket*
%_man5dir/systemd.swap*
%_man5dir/systemd.target*
%_man5dir/systemd.timer*
%_man5dir/systemd.unit*
%_mandir/*/*vconsole*

%_man7dir/*
%exclude %_man7dir/hwdb*
%exclude %_man7dir/udev*
%if_enabled efi
%exclude %_man7dir/systemd-boot*
%exclude %_man7dir/sd-boot*
%endif
%if_enabled bootloader
%exclude %_man7dir/systemd-stub*
%exclude %_man7dir/sd-stub*
%exclude %_man7dir/linux*.efi.stub*
%endif

%_man8dir/systemd-boot-check*
%_man8dir/systemd-confext-initrd*
%_man8dir/systemd-debug-generator*
%_man8dir/systemd-factory-reset*
%_man8dir/systemd-fsck*
%_man8dir/systemd-fstab-generator*
%_man8dir/systemd-getty-generator*
%_man8dir/systemd-gpt-auto-generator*
%_man8dir/systemd-growfs*
%_man8dir/systemd-loop*
%_man8dir/systemd-hibernate*
%_man8dir/*sleep*
%_man8dir/systemd-kexec*
%_man8dir/systemd-makefs*
%_man8dir/systemd-mkswap*
%_man8dir/systemd-quota*
%_man8dir/systemd-random-seed*
%_man8dir/systemd-remount*
%_man8dir/systemd-rfkill*
%_man8dir/systemd-run-generator*
%_man8dir/systemd-socket-proxyd*
%_man8dir/systemd-soft-reboot*
%_man8dir/systemd-suspend*
%_man8dir/systemd-sysext-initrd*
%_man8dir/systemd-system-update-generator*
%_man8dir/systemd-update-utmp*
%_man8dir/systemd-user-sessions*
%_man8dir/systemd-update-done*
%_man8dir/systemd-halt*
%_man8dir/systemd-reboot*
%_man8dir/systemd-poweroff*
%_man8dir/systemd-validatefs*
%_man8dir/systemd-volatile-root*
%_man8dir/systemd-xdg-autostart-generator*
%_mandir/*/*login*
%_mandir/*/*userdb*
%_mandir/*/*hostname*
%exclude %_man8dir/*myhostname*
%exclude %_man8dir/*mymachines*
%_mandir/*/*locale*
%_mandir/*/*timedate*
%_man5dir/*LogControl1*
%_mandir/*/*oom*

%exclude %_man3dir/*
%exclude %_datadir/factory
%exclude %_tmpfilesdir/etc.conf

%if_enabled efi
%exclude %_gen_dir/systemd-bless-boot-generator
%if_enabled bootloader
%exclude %_systemd_dir/boot
%endif
%endif
%if_enabled tests
%exclude %_systemd_dir/tests
%endif

%_presetdir/85-display-manager.preset
%_presetdir/90-default.preset
%_presetdir/90-systemd.preset
%_presetdir/99-default-disable.preset

%_udev_rulesdir/70-uaccess.rules
%_udev_rulesdir/71-seat.rules
%_udev_rulesdir/73-seat-late.rules
%_udev_rulesdir/90-vconsole.rules
%_udev_rulesdir/99-systemd.rules

%_datadir/systemd/kbd-model-map
%_datadir/systemd/language-fallback-map
%_datadir/mime/packages/io.systemd.xml

%_datadir/dbus-1/services/*
%exclude %_datadir/dbus-1/services/org.freedesktop.machine1.service
%exclude %_datadir/dbus-1/services/org.freedesktop.import1.service
%exclude %_datadir/dbus-1/services/org.freedesktop.portable1.service
%ghost %config(noreplace) %_sysconfdir/systemd/logind.conf
%_systemd_dir/logind.conf
%_datadir/dbus-1/system.d/*
%exclude %_datadir/dbus-1/system.d/org.freedesktop.resolve1.conf
%exclude %_datadir/dbus-1/system.d/org.freedesktop.network1.conf
%exclude %_datadir/dbus-1/system.d/org.freedesktop.machine1.conf
%exclude %_datadir/dbus-1/system.d/org.freedesktop.import1.conf
%exclude %_datadir/dbus-1/system.d/org.freedesktop.portable1.conf
%exclude %_datadir/dbus-1/system.d/org.freedesktop.timesync1.conf
%if_enabled homed
%exclude %_datadir/dbus-1/system.d/org.freedesktop.home1.conf
%endif
%_datadir/dbus-1/system-services/*
%exclude %_datadir/dbus-1/system-services/org.freedesktop.resolve1.service
%exclude %_datadir/dbus-1/system-services/org.freedesktop.network1.service
%exclude %_datadir/dbus-1/system-services/org.freedesktop.machine1.service
%exclude %_datadir/dbus-1/system-services/org.freedesktop.import1.service
%exclude %_datadir/dbus-1/system-services/org.freedesktop.portable1.service
%exclude %_datadir/dbus-1/system-services/org.freedesktop.timesync1.service
%if_enabled homed
%exclude %_datadir/dbus-1/system-services/org.freedesktop.home1.service
%endif

%if_enabled polkit
%_datadir/polkit-1/actions/*.policy
%_datadir/polkit-1/rules.d/10-systemd-logind-root-ignore-inhibitors.rules.example
%exclude %_datadir/polkit-1/actions/org.freedesktop.resolve1.policy
%exclude %_datadir/polkit-1/actions/org.freedesktop.network1.policy
%exclude %_datadir/polkit-1/actions/org.freedesktop.machine1.policy
%exclude %_datadir/polkit-1/actions/org.freedesktop.import1.policy
%exclude %_datadir/polkit-1/actions/org.freedesktop.portable1.policy
%if_enabled sysinstall
%exclude %_datadir/polkit-1/actions/io.systemd.sysinstall.policy
%endif
%if_enabled homed
%exclude %_datadir/polkit-1/actions/org.freedesktop.home1.policy
%endif
%endif

%ghost %dir %attr(2755, root, systemd-journal) %verify(not mode) %_logdir/journal
%ghost %attr(0700,root,root) %dir %_logdir/private
%ghost %attr(0700,root,root) %dir %_cachedir/private
%ghost %attr(0700,root,root) %dir %_sharedstatedir/private
%_logdir/README.logs
%_systemd_dir/catalog/*

%ghost %dir %_sharedstatedir/private/systemd
%_rpmlibdir/journal-catalog.filetrigger
%ghost %_sharedstatedir/%name/catalog/database
%ghost %_sharedstatedir/%name/random-seed
%ghost %_sharedstatedir/%name/linger

%_datadir/bash-completion/completions/*
%exclude %_datadir/bash-completion/completions/udevadm
%exclude %_datadir/bash-completion/completions/bootctl
%exclude %_datadir/bash-completion/completions/importctl
%exclude %_datadir/bash-completion/completions/machinectl
%exclude %_datadir/bash-completion/completions/systemd-nspawn
%exclude %_datadir/bash-completion/completions/portablectl
%exclude %_datadir/bash-completion/completions/systemd-analyze
%exclude %_datadir/bash-completion/completions/systemd-hwdb
%if_enabled sysinstall
%exclude %_datadir/bash-completion/completions/systemd-sysinstall
%endif
%_datadir/zsh/site-functions/*
%exclude %_datadir/zsh/site-functions/_udevadm
%exclude %_datadir/zsh/site-functions/_bootctl
%if_enabled sysinstall
%exclude %_datadir/zsh/site-functions/_systemd-sysinstall
%endif
%exclude %_datadir/zsh/site-functions/_machinectl
%exclude %_datadir/zsh/site-functions/_systemd-nspawn
%exclude %_datadir/zsh/site-functions/_systemd-analyze
%exclude %_datadir/zsh/site-functions/_systemd-hwdb
%if_enabled vmspawn
%exclude %_datadir/bash-completion/completions/systemd-vmspawn
%endif
%if_enabled networkd
%exclude %_datadir/bash-completion/completions/networkctl
%exclude %_datadir/zsh/site-functions/_networkctl
%endif
%if_enabled resolve
%exclude %_datadir/bash-completion/completions/resolvectl
%exclude %_datadir/bash-completion/completions/systemd-resolve
%exclude %_datadir/zsh/site-functions/_resolvectl
%endif
%if_enabled coredump
%exclude %_datadir/bash-completion/completions/coredumpctl
%exclude %_datadir/zsh/site-functions/_coredumpctl
%endif
%if_enabled homed
%exclude %_datadir/bash-completion/completions/homectl
%endif

%_defaultdocdir/%name-%version
# may be need adapt for ALTLinux?
%_bindir/kernel-install
%_man8dir/kernel-install.*
%_kernel_installdir/*
%_prefix/lib/kernel/install.conf
%exclude %_kernel_installdir/60-ukify.install

%_bindir/systemd-mute-console
%_man1dir/systemd-mute-console*

%if_enabled tpm2
%if_enabled bootloader
%dir %_prefix/lib/nvpcr
%_prefix/lib/nvpcr/*.nvpcr
%_man8dir/systemd-pcrnvdone.service.*
%_man8dir/systemd-pcrproduct.service.*
%endif
%endif

%_man5dir/confext.conf*
%_man5dir/sysext.conf*

%if_enabled polkit
%_datadir/polkit-1/rules.d/empower.rules
%endif

# systemd-sysupdate / sysupdated / updatectl
%_systemd_dir/systemd-sysupdate
%_systemd_dir/systemd-sysupdated
%_bindir/updatectl
%_mandir/*/*sysupdate*
%_man1dir/updatectl.*

%_bindir/systemd-mstack
%_sbindir/mount.mstack
%_man1dir/systemd-mstack.*
%_man1dir/mount.mstack.*

%_systemd_dir/systemd-report
%_man1dir/systemd-report.*
%_systemd_dir/systemd-report-basic
%_systemd_dir/systemd-report-cgroup
%_systemd_dir/systemd-report-files
%_systemd_dir/systemd-report-sign-tsm
%_man8dir/systemd-report-files*
%_man8dir/systemd-report-sign-tsm*
%if_enabled openssl
%_systemd_dir/systemd-report-sign-plain
%_man8dir/systemd-report-sign-plain*
%if_enabled tpm2
%_systemd_dir/systemd-report-sign-tpm2
%_man8dir/systemd-report-sign-tpm2*
%endif
%endif

%_bindir/storagectl
%_sbindir/mount.storage
%_systemd_dir/systemd-storage-block
%_systemd_dir/systemd-storage-fs
%_man1dir/storagectl.*
%_man1dir/mount.storage.*
%_man8dir/systemd-storage-block*
%_man8dir/systemd-storage-fs*

%_systemd_dir/systemd-clonesetup
%_man5dir/clonetab.*
%_man8dir/systemd-clonesetup*

%if_enabled libcurl
%_systemd_dir/systemd-imds
%_systemd_dir/systemd-imdsd
%_man1dir/systemd-imds*
%_man8dir/systemd-imds*
%if_enabled sysusers
%_sysusersdir/systemd-imds.conf
%endif
%endif

%_man8dir/systemd-confext-sysroot*
%_man8dir/systemd-sysext-sysroot*

%_tmpfilesdir/root.conf

%_tmpfilesdir/20-systemd-varlink.conf
%_datadir/user-tmpfiles.d/20-systemd-varlink.conf

%files -n libsystemd
%_libdir/libsystemd.so.*

%files -n libsystemd-devel
%_libdir/*.so
%exclude %_libdir/*udev*.so
%_pkgconfigdir/*.pc
%exclude %_pkgconfigdir/*udev*.pc
%_datadir/pkgconfig/systemd.pc
%_includedir/systemd
%_man3dir/*
%_datadir/dbus-1/interfaces/*
%exclude %_man3dir/udev*
%exclude %_man3dir/libudev*

%if_enabled static_libsystemd
%files -n libsystemd-devel-static
%_libdir/libsystemd.a
%endif

%files -n libnss-systemd
%_libdir/libnss_systemd.so.*
%_man8dir/*nss?systemd.*

%files -n libnss-myhostname
%_libdir/libnss_myhostname.so.*
%_man8dir/*myhostname.*

%files -n libnss-mymachines
%_libdir/libnss_mymachines.so.*
%_man8dir/*mymachines.*

%files -n libnss-resolve
%_libdir/libnss_resolve.so.*
%_man8dir/*nss*resolve*

%files -n pam_%name
%config %_sysconfdir/pam.d/systemd-user
%_pam_modules_dir/pam_systemd.so
%_pam_modules_dir/pam_systemd_loadkey.so
%_man8dir/pam_systemd.*
%_man8dir/pam_systemd_loadkey.*

%if_enabled homed
%files -n pam_%{name}_home
%_pam_modules_dir/pam_systemd_home.so
%_man8dir/pam_systemd_home.*

%files homed
%ghost %config(noreplace) %_sysconfdir/systemd/homed.conf
%_systemd_dir/homed.conf
%_bindir/homectl
%_datadir/bash-completion/completions/homectl
%_bindir/systemd-home-fallback-shell
%_systemd_dir/systemd-homed
%_systemd_dir/systemd-homework
%_unitdir/systemd-homed*
%_datadir/dbus-1/system.d/org.freedesktop.home1.conf
%_datadir/dbus-1/system-services/org.freedesktop.home1.service
%if_enabled polkit
%_datadir/polkit-1/actions/org.freedesktop.home1.policy
%endif
%_man1dir/homectl.*
%_man5dir/*home*
%_mandir/*/systemd-homed*
%endif

%files tmpfiles-common
%_tmpfilesdir/legacy.conf
%_tmpfilesdir/x11.conf
%_tmpfilesdir/tmp.conf
%_tmpfilesdir/var.conf
%_tmpfilesdir/home.conf

%files sysctl-common
%config(noreplace) %_sysconfdir/sysctl.d/99-sysctl.conf
%_sysconfdir/sysctl.conf
%_sysctldir/10-map-count.conf
%_sysctldir/49-coredump-disable.conf
%_sysctldir/50-default.conf
%_sysctldir/50-net.conf
%_sysctldir/50-mmap-min-addr.conf
%if %_lib == lib64
%_sysctldir/50-pid-max.conf
%endif

%files modules-common
%config(noreplace) %verify(not md5 size mtime) %_sysconfdir/modules-load.d/modules.conf
%_sysconfdir/modules

%if_enabled networkd
%files networkd
%_bindir/networkctl
%_datadir/bash-completion/completions/networkctl
%_datadir/zsh/site-functions/_networkctl
%ghost %config(noreplace) %_sysconfdir/systemd/networkd.conf
%_systemd_dir/networkd.conf
%_datadir/dbus-1/system.d/org.freedesktop.network1.conf
%_datadir/dbus-1/system-services/org.freedesktop.network1.service
%if_enabled polkit
%_datadir/polkit-1/rules.d/systemd-networkd.rules
%_datadir/polkit-1/actions/org.freedesktop.network1.policy
%endif
%_systemd_dir/systemd-network-generator
%_presetdir/85-networkd.preset
%_systemd_dir/systemd-networkd
%_systemd_dir/systemd-networkd-wait-online
%_modprobedir/systemd.conf
%_tmpfilesdir/systemd-network.conf
%_unitdir/*networkd*
%_unitdir/systemd-network-generator.service
%_unitdir/altlinux-*resolv*
%_unitdir/*/*resolv*
%_systemd_dir/network/80-6rd-tunnel.network
%_systemd_dir/network/80-auto-link-local.network.example
%_systemd_dir/network/80-container-host0.network
%_systemd_dir/network/80-wifi-adhoc.network
%_systemd_dir/network/80-wifi-ap.network.example
%_systemd_dir/network/80-wifi-station.network.example
%_systemd_dir/network/89-ethernet.network.example
%_mandir/*/*networkd*
%_mandir/*/systemd-network-generator*
%_mandir/*/*netdev*
%_mandir/*/*network1*
%_man1dir/networkctl.*
%_man5dir/systemd.network.*
%if_enabled sysusers
%_sysusersdir/systemd-network.conf
%endif
%endif

%if_enabled resolve
%files resolved
%ghost %config(noreplace) %_sysconfdir/systemd/resolved.conf
%_systemd_dir/resolved.conf
%_datadir/dbus-1/system.d/org.freedesktop.resolve1.conf
%_datadir/dbus-1/system-services/org.freedesktop.resolve1.service
%if_enabled polkit
%_datadir/polkit-1/actions/org.freedesktop.resolve1.policy
%endif
%_systemd_dir/systemd-resolved
%_systemd_dir/resolv.conf
%_bindir/resolvectl
%_bindir/systemd-resolve
%_datadir/bash-completion/completions/resolvectl
%_datadir/bash-completion/completions/systemd-resolve
%_datadir/zsh/site-functions/_resolvectl
# TODO: Provides: /sbin/resolvconf ?
%exclude %_sbindir/resolvconf
# TODO: package systemd-resolve.conf
%exclude %_tmpfilesdir/systemd-resolve.conf
# Use *resolved* (trailing 'd') so systemd-networkd-resolve-hook.socket is not
# listed here — it belongs to networkd.
%_unitdir/*resolved*
%_mandir/*/*resolved*
%_mandir/*/*resolve1*
%_mandir/*/*dnssd*
%_man1dir/resolvectl.*
%_man1dir/resolvconf.*
%_man5dir/dnssec-trust-anchors.d.*
%_man5dir/systemd.dns-delegate*
%_man5dir/systemd.negative.*
%_man5dir/systemd.positive.*
%_man5dir/systemd.rr.*
%if_enabled sysusers
%_sysusersdir/systemd-resolve.conf
%endif
%endif

%files oomd-defaults
%_systemd_dir/oomd.conf.d/10-oomd-defaults.conf
%_unitdir/system.slice.d/10-oomd-per-slice-defaults.conf
%_unitdir/user.slice.d/10-oomd-per-slice-defaults.conf
%_user_unitdir/slice.d/10-oomd-per-slice-defaults.conf

%files container
%dir %_sysconfdir/systemd/nspawn
%_datadir/dbus-1/system.d/org.freedesktop.machine1.conf
%_datadir/dbus-1/system.d/org.freedesktop.import1.conf
%_bindir/importctl
%_bindir/machinectl
%_bindir/systemd-nspawn
%_datadir/bash-completion/completions/importctl
%_datadir/bash-completion/completions/machinectl
%_datadir/bash-completion/completions/systemd-nspawn
%_datadir/zsh/site-functions/_machinectl
%_datadir/zsh/site-functions/_systemd-nspawn
%_systemd_dir/import-pubring.pgp
%dir %_systemd_dir/oci-registry
%_systemd_dir/oci-registry/*.oci-registry
%_tmpfilesdir/systemd-nspawn.conf
%_unitdir/*.machine1.*
%_unitdir/*.import1.*
%_unitdir/systemd-machined.*
%_unitdir/systemd-importd.*
%_unitdir/sockets.target.wants/systemd-machined.socket
%_unitdir/sockets.target.wants/systemd-importd.socket
%_unitdir/systemd-mountfsd.*
%_unitdir/systemd-nsresourced.*
%_unitdir/machine.slice
%_unitdir/machines.target
%dir %_unitdir/machines.target.wants
%_unitdir/*/machines.target
%_unitdir/var-lib-machines.mount
%_unitdir/*/var-lib-machines.mount
%_unitdir/systemd-nspawn@.service
%_user_unitdir/*.machine1.*
%_user_unitdir/*.import1.*
%_user_unitdir/systemd-machined.*
%_user_unitdir/systemd-importd.*
%_user_unitdir/sockets.target.wants/systemd-machined.socket
%_user_unitdir/sockets.target.wants/systemd-importd.socket
%_user_unitdir/machine.slice
%_user_unitdir/machines.target
%_user_unitdir/systemd-nspawn@.service
%_systemd_dir/systemd-machined
%_systemd_dir/systemd-export
%_systemd_dir/systemd-import*
%_systemd_dir/systemd-mountfsd
%_systemd_dir/systemd-mountwork
%_systemd_dir/systemd-nsresourced
%_systemd_dir/systemd-nsresourcework
%_systemd_dir/systemd-pull
%_gen_dir/systemd-import-generator
%_systemd_dir/network/80-container-host0-tun.network
%_systemd_dir/network/80-container-vb.network
%_systemd_dir/network/80-container-ve.network
%_systemd_dir/network/80-container-vz.network
%_systemd_dir/network/80-namespace-ns.network
%_systemd_dir/network/80-namespace-ns-tun.network
%_systemd_dir/network/80-vm-vt.network
%_datadir/dbus-1/system-services/org.freedesktop.machine1.service
%_datadir/dbus-1/system-services/org.freedesktop.import1.service
%_datadir/dbus-1/services/org.freedesktop.machine1.service
%_datadir/dbus-1/services/org.freedesktop.import1.service
%if_enabled polkit
%_datadir/polkit-1/actions/org.freedesktop.import1.policy
%_datadir/polkit-1/actions/org.freedesktop.machine1.policy
%endif
%_mandir/*/*nspawn*
%_mandir/*/*mountfsd*
%_mandir/*/*nsresourced*
%_mandir/*/*machine*
%_mandir/*/*import*
%exclude %_man3dir/*machine*
%exclude %_man8dir/*mymachines.*
%exclude %_man8dir/*machine-id*
%exclude %_man1dir/systemd-imds-import*
%exclude %_man1dir/systemd-machine-id-setup.*
%exclude %_man5dir/machine-id.*
%exclude %_man5dir/machine-info.*
%exclude %_man8dir/systemd-machine-tag@*
%exclude %_man8dir/systemd-pcrmachine*
%if_enabled vmspawn
%_bindir/systemd-vmspawn
%_datadir/bash-completion/completions/systemd-vmspawn
%_unitdir/systemd-vmspawn@.service
%_user_unitdir/systemd-vmspawn@.service
%_mandir/*/*vmspawn*
%endif

%files portable
%_tmpfilesdir/portables.conf
%_unitdir/systemd-portabled.service
%_unitdir/*.portable1.*
%_user_unitdir/systemd-portabled.service
%_user_unitdir/*.portable1.*
%dir %_systemd_dir/portable
%dir %_systemd_dir/portable/profile
%_systemd_dir/portable/profile/*
%dir %_user_unitdir/portable
%dir %_user_unitdir/portable/profile
%_user_unitdir/portable/profile/*
%_bindir/portablectl
%_datadir/bash-completion/completions/portablectl
%_systemd_dir/systemd-portabled
%_datadir/dbus-1/system.d/org.freedesktop.portable1.conf
%_datadir/dbus-1/system-services/org.freedesktop.portable1.service
%_datadir/dbus-1/services/org.freedesktop.portable1.service
%if_enabled polkit
%_datadir/polkit-1/actions/org.freedesktop.portable1.policy
%endif
%_mandir/*/*portable*

%if_enabled timesyncd
%files timesyncd
%ghost %config(noreplace) %_sysconfdir/systemd/timesyncd.conf
%_systemd_dir/timesyncd.conf
%_presetdir/85-timesyncd.preset
%_systemd_dir/systemd-timesyncd
%_systemd_dir/systemd-time-wait-sync
%_systemd_dir/ntp-units.d/80-systemd-timesync.list
%_datadir/dbus-1/system.d/org.freedesktop.timesync1.conf
%_datadir/dbus-1/system-services/org.freedesktop.timesync1.service
%_unitdir/systemd-timesyncd.service
%_unitdir/systemd-time-wait-sync.service
%_unitdir/dbus-org.freedesktop.timesync1.service
%_mandir/*/*timesync*
%_mandir/*/*time-wait-sync*
%ghost %dir %_sharedstatedir/%name/timesync
%ghost %_sharedstatedir/%name/timesync/clock
%if_enabled sysusers
%_sysusersdir/systemd-timesync.conf
%endif
%endif

%files analyze
%_bindir/systemd-analyze
%_datadir/bash-completion/completions/systemd-analyze
%_datadir/zsh/site-functions/_systemd-analyze
%_man1dir/systemd-analyze.*

%if_enabled microhttpd
%files journal-remote
%dir %attr(2755,systemd-journal-remote,systemd-journal-remote) %_logdir/journal/remote
%ghost %config(noreplace) %_sysconfdir/systemd/journal-remote.conf
%_systemd_dir/journal-remote.conf
%_systemd_dir/systemd-journal-gatewayd
%_systemd_dir/systemd-journal-remote
%_unitdir/systemd-journal-gatewayd.*
%_unitdir/systemd-journal-remote*
%_datadir/systemd/gatewayd
%_man8dir/systemd-journal-gatewayd.*
%_man8dir/systemd-journal-remote.*
%_man5dir/journal-remote.conf.*
%_man5dir/journal-upload.conf.*

%if_enabled sysusers
%_sysusersdir/systemd-remote.conf
%endif

%if_enabled libcurl
%ghost %config(noreplace) %_sysconfdir/systemd/journal-upload.conf
%_systemd_dir/journal-upload.conf
%ghost %dir %_sharedstatedir/%name/journal-upload
%ghost %dir %_sharedstatedir/private/systemd/journal-upload
%_systemd_dir/systemd-journal-upload
%_unitdir/systemd-journal-upload.service
%_man8dir/systemd-journal-upload*
%endif
%endif

%if_enabled bootloader
%files boot-efi
%dir %_systemd_dir/boot
%dir %_systemd_dir/boot/efi
%_systemd_dir/boot/efi/*
%_man7dir/systemd-stub*
%_man7dir/sd-stub*
%_man7dir/linux*.efi.stub*

%files boot-efi-checkinstall
%endif

%files boot-tools
%_bindir/bootctl
%if_enabled bootloader
%_unitdir/systemd-bootctl.socket
%_unitdir/sockets.target.wants/systemd-bootctl.socket
%_unitdir/systemd-bootctl@.service
%_unitdir/systemd-sysupdate-notify-bootctl.socket
%_unitdir/systemd-sysupdate-notify-bootctl@.service
%endif
%_man1dir/bootctl.*
%_datadir/bash-completion/completions/bootctl
%_datadir/zsh/site-functions/_bootctl

%if_enabled efi
%files boot
%_gen_dir/systemd-bless-boot-generator
%_systemd_dir/systemd-bless-boot
%_unitdir/systemd-bless-boot.service
%_unitdir/systemd-boot-random-seed.service
%_unitdir/sysinit.target.wants/systemd-boot-random-seed.service
%_unitdir/systemd-boot-update.service
%_unitdir/systemd-boot-clear-sysfail.service
%_man5dir/loader*
%_man7dir/systemd-boot*
%_man7dir/sd-boot*
%_man8dir/systemd-bless*
%_man8dir/systemd-boot*
%exclude %_man8dir/systemd-boot-check*
%endif

%if_enabled bootloader
%files ukify
%_bindir/ukify
%_systemd_dir/ukify
%_man1dir/ukify.*
%_prefix/lib/kernel/uki.conf
%_kernel_installdir/60-ukify.install
%endif

%if_enabled sysinstall
%files sysinstall
%_bindir/systemd-sysinstall
%_unitdir/systemd-sysinstall.service
%_unitdir/systemd-sysinstall.socket
%_unitdir/systemd-sysinstall@.service
%_unitdir/sockets.target.wants/systemd-sysinstall.socket
%_unitdir/system-install.target.wants/systemd-sysinstall.service
%if_enabled polkit
%_datadir/polkit-1/actions/io.systemd.sysinstall.policy
%endif
%_datadir/bash-completion/completions/systemd-sysinstall
%_datadir/zsh/site-functions/_systemd-sysinstall
%_man8dir/systemd-sysinstall*
%endif

%if_enabled coredump
%files coredump
%ghost %config(noreplace) %_sysconfdir/systemd/coredump.conf
%_systemd_dir/coredump.conf
%_systemd_dir/systemd-coredump
%_bindir/*coredumpctl
%_datadir/bash-completion/completions/coredumpctl
%_datadir/zsh/site-functions/_coredumpctl
%_sysctldir/50-coredump.conf
%_unitdir/systemd-coredump*
%_unitdir/*/systemd-coredump*
%_man1dir/*coredumpctl.*
%_man5dir/coredump.conf.*
%_man8dir/systemd-coredump*
%dir %_sharedstatedir/%name/coredump
%if_enabled sysusers
%_sysusersdir/systemd-coredump.conf
%endif
%endif

%files stateless
%dir %_datadir/factory
%_datadir/factory/*
%if_enabled ldconfig
%_unitdir/ldconfig.service
%_unitdir/sysinit.target.wants/ldconfig.service
%endif
%if_enabled sysusers
%_unitdir/systemd-sysusers.service
%_unitdir/sysinit.target.wants/systemd-sysusers.service
%_man8dir/systemd-sysusers.service.*
%_sysusersdir/basic.conf
%_tmpfilesdir/etc.conf
%endif

%if_enabled standalone_binaries
%files utils-standalone
%_bindir/busctl.standalone
%_altdir/systemd-busctl-standalone

%_systemd_dir/systemd-modules-load.standalone
%_altdir/systemd-modules-load-standalone

%_bindir/systemd-repart.standalone
%_altdir/systemd-repart-standalone

%_systemd_dir/systemd-shutdown.standalone
%_altdir/systemd-shutdown-standalone

%_systemd_dir/systemd-sysctl.standalone
%_altdir/systemd-sysctl-standalone

%if_enabled sysusers
%_bindir/systemd-sysusers.standalone
%_altdir/systemd-sysusers-standalone
%endif #sysuser

%_bindir/systemd-tmpfiles.standalone
%_altdir/systemd-tmpfiles-standalone
%endif

%files utils-filetriggers
%_rpmlibdir/systemd-tmpfiles.filetrigger
%_rpmlibdir/systemd-sysusers.filetrigger
%_rpmlibdir/systemd-modules-load.filetrigger
%_rpmlibdir/systemd-sysctl.filetrigger

%if_enabled tests
%files tests
%_systemd_dir/tests
%endif

%files -n libudev1
%_libdir/libudev.so.*

%files -n libudev-devel
%_includedir/libudev.h
%_libdir/libudev.so
%_pkgconfigdir/libudev.pc
%_datadir/pkgconfig/udev.pc
%_man3dir/udev*
%_man3dir/libudev*

%if_enabled static_libudev
%files -n libudev-devel-static
%_libdir/libudev.a
%endif

%files -n udev
%dir %_sysconfdir/systemd/network
%dir %_sysconfdir/udev
%dir %_sysconfdir/udev/rules.d
%dir %_sysconfdir/udev/hwdb.d
%ghost %config(noreplace) %_sysconfdir/udev/*.conf
%ghost %_sysconfdir/udev/hwdb.bin
%config(noreplace) %_sysconfdir/scsi_id.config
%config(noreplace) %_sysconfdir/sysconfig/udevd
%_initdir/udev*
%_unitdir/*udev*
# Only *.wants/ symlinks; a bare */*udev* would double-list the udev-trigger drop-in
# already pulled in by *udev* above.
%_unitdir/*.wants/*udev*
%dir %_systemd_dir/network
%_systemd_dir/network/*.link
%_tmpfilesdir/static-nodes-permissions.conf
%dir %_udevdir
%_udevdir/*
%_bindir/udevadm
%_sbindir/udevadm
%_sbindir/udevd
%_bindir/systemd-hwdb
%_systemd_dir/systemd-udevd
%_rpmlibdir/udev.filetrigger
%_rpmlibdir/udev-hwdb.filetrigger
%_mandir/*/*udev*
%_mandir/*/*hwdb*
%_mandir/*/*.link*
%_man5dir/systemd.device*
%_man5dir/iocost*
%exclude %_man3dir/*
%_datadir/bash-completion/completions/udevadm
%_datadir/bash-completion/completions/systemd-hwdb
%_datadir/zsh/site-functions/_udevadm
%_datadir/zsh/site-functions/_systemd-hwdb

# systemd
%exclude %_udev_rulesdir/70-uaccess.rules
%exclude %_udev_rulesdir/71-seat.rules
%exclude %_udev_rulesdir/73-seat-late.rules
%exclude %_udev_rulesdir/90-vconsole.rules
%exclude %_udev_rulesdir/99-systemd.rules

%changelog
* Sun Nov 15 2026 Egor Ignatov <egori@altlinux.org> 1:262.2-alt1
- 262.2.
- Drop systemd dependency on systemd-container and systemd-portable:
  + move user units of machined, importd and portabled to their subpackages;
  + move systemd-dissect and mount.ddi from systemd-container to systemd.
- Split systemd-boot-efi into systemd-boot-efi, systemd-boot-tools and systemd-boot:
  + systemd-boot-efi carries the EFI binaries and systemd-stub(7) only;
  + systemd-boot-tools carries bootctl, its varlink units and completions;
  + systemd-boot carries the services, systemd-bless-boot and the ESP update;
  + systemd-boot obsoletes systemd-boot-trigger and requires bootloader-utils
    >= 0.6.0-alt1 for its kernel-install filetrigger.
- bootctl is no longer in systemd: install systemd-boot-tools to get it back.
- Package systemd-sysinstall separately, it needs bootctl and the EFI binaries.
- Enable polkit-agent-helper.socket of polkit 127 in the default preset.
- Require libkmod and libmount for systemd-utils-standalone.
- Ship 50-depmod.install of kernel-install.

* Tue Oct 13 2026 Egor Ignatov <egori@altlinux.org> 1:262-alt1
- 262.
- Split systemd-resolved out of systemd-networkd (closes: #60729):
  + enable systemd-resolved with systemd-networkd on new installations;
  + keep systemd-resolved state on upgrades;
  + systemd-resolved answers LLMNR on port 5355 by default.
- Drop systemd-timesyncd dependency on systemd-networkd.
- Wait for any link with DNS in altlinux-*resolv services (closes: #32470).
- Drop systemd dependency on systemd-boot-efi (closes: #52832):
  + systemd-ukify requires systemd-boot-efi for the EFI stubs now;
  + install systemd-boot-efi explicitly to use systemd-boot.
- Package systemd-firstboot without enabling it on first boot (closes: #60350).
- Own systemd-coredump@.service.wants directory (closes: #50781).
- Add pam_rootok and pam_umask to systemd-user PAM config.
- Use common-login in systemd-run0 PAM config (closes: #60730).
- Enable bpf-framework on x86_64 and aarch64:
  + systemd-nsresourced user namespace API;
  + RestrictFileSystems=, SocketBind*= and RestrictNetworkInterfaces=.
- Require libraries loaded via dlopen() since v261.
- Start systemd-coredump.socket when systemd-coredump is installed.
- Preset systemd-container units on first install: mountfsd, nsresourced, machines.target.
- Do not require swtpm-tools for systemd-tpm2-swtpm.service.
- Drop python3(zstd) from systemd-ukify dependencies.
- Set / permissions to 0555 by new upstream tmpfiles.d/root.conf.

* Mon Aug 10 2026 Alexey Shabalin <shaba@altlinux.org> 1:260.4-alt2
- Enable getty@.service on upgrades to restore the autovt@.service alias dropped
  upstream in v260, unless it is already set up, e.g. taken over by kmscon (ALT#60052).
- Ship the dbus-org.freedesktop.timesync1.service alias, needed for dbus
  activation of org.freedesktop.timesync1 (ALT#53694).

* Thu Jul 30 2026 Alexey Shabalin <shaba@altlinux.org> 1:260.4-alt1
- 260.4.
- Add registry.altlinux.org OCI registry mapping and an "alt" image alias for importctl pull-oci.
- Drop SysV/rc-local generator packaging: removed upstream in v260.
- Own new v260 directories: %_systemd_dir/varlink-bridges, %_datadir/user-tmpfiles.d
  and %_sysconfdir/user-tmpfiles.d.
- Backport upstream fix for systemd-update-utmp: libaudit 4.2 rejects the too long
  "systemd-update-utmp" comm with EINVAL, breaking the service on boot and shutdown.
- Create the "clock" group required by the rtc/ptp udev rules since v258.
- Pin static uid/gid for the groups and service accounts.

* Thu Jul 30 2026 Alexey Shabalin <shaba@altlinux.org> 1:259.8-alt1
- 259.8.

* Fri Jul 24 2026 Ivan A. Melnikov <iv@altlinux.org> 1:259.7-alt2
- NMU: Package nvpcr only if bootloader and tpm2 are enabled
  (fixes FTBFS on riscv64 and loongarch64).

* Sat Jul 18 2026 Alexey Shabalin <shaba@altlinux.org> 1:259.7-alt1
- 259.7.
- Enable systemd-sysupdate.
- Restore the cloud@altlinux.org image-signing key in the vendor import keyring.

* Wed Jul 08 2026 Alexey Shabalin <shaba@altlinux.org> 1:258.9-alt1
- 258.9.
- Accept NSS aliases for canonicalized user records (PR#42452).

* Fri Feb 27 2026 Alexey Shabalin <shaba@altlinux.org> 1:258.5-alt1
- 258.5.

* Thu Feb 19 2026 Alexey Shabalin <shaba@altlinux.org> 1:258.4-alt1
- 258.4.
- Add /usr/lib/systemd/system/user.slice.d/10-oomd-per-slice-defaults.conf (ALT#57794).

* Tue Dec 23 2025 Alexey Shabalin <shaba@altlinux.org> 1:258.3-alt1
- 258.3.

* Fri Nov 14 2025 Alexey Shabalin <shaba@altlinux.org> 1:258.2-alt1
- 258.2.
- Fix add [SUCCESS=merge] to /etc/nsswitch.conf.

* Wed Oct 15 2025 Alexey Shabalin <shaba@altlinux.org> 1:258.1-alt1
- 258.1.
- Fix update nsswitch.conf.

* Thu Sep 18 2025 Alexey Shabalin <shaba@altlinux.org> 1:258-alt1
- 258.
- Drop support SYSV configs from /etc/sysconfig (network, i18n).

* Thu Sep 18 2025 Alexey Shabalin <shaba@altlinux.org> 1:257.9-alt1
- 257.9.

* Tue Aug 19 2025 Alexey Shabalin <shaba@altlinux.org> 1:257.8-alt1
- 257.8.

* Thu Jun 26 2025 Alexey Shabalin <shaba@altlinux.org> 1:257.7-alt1
- 257.7.

* Fri Jun 06 2025 Maria Alexeeva <alxvmr@altlinux.org> 1:257.6-alt2
- Add tcb support in sysusers.

* Fri May 30 2025 Alexey Shabalin <shaba@altlinux.org> 1:257.6-alt1
- 257.6 (Fixes: CVE-2025-4598).

* Wed Apr 30 2025 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:257.5-alt3
- Add a new boot-efi-checkinstall subpackage to check that systemd-boot EFI
  binary is signed properly.

* Fri Apr 11 2025 Alexey Shabalin <shaba@altlinux.org> 1:257.5-alt2
- system-preset, user-preset, system-generators, user-generators dirs in /etc
  packaged to systemd-filesystem.

* Sun Apr 06 2025 Alexey Shabalin <shaba@altlinux.org> 1:257.5-alt1
- 257.5
- Moved config files to /usr/lib/systemd.
  The files installed in /etc/systemd were "empty".
- Moved old format sysvinit only /etc/udev/udev.conf to /etc/sysconfig/udevd.

* Wed Mar 19 2025 Alexey Shabalin <shaba@altlinux.org> 1:255.18-alt1
- 255.18
- drop "-p" flag from agetty's login options (ALT#53483)

* Sun Jan 05 2025 Alexey Shabalin <shaba@altlinux.org> 1:255.16-alt1
- 255.16

* Thu Oct 10 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.13-alt1
- 255.13

* Tue Sep 24 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.12-alt1
- 255.12

* Mon Sep 02 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.11-alt1
- 255.11

* Tue Aug 06 2024 Ivan A. Melnikov <iv@altlinux.org> 1:255.10-alt2
- Fix systemd-binfmt filetrigger (ALT#51035).
- Fix build w/o tmp2 (fixes FTBFS on loongarch64 and riscv64).
- Make sure bootctl man page is present when there is
  the binary (backported upstream fix).

* Fri Jul 26 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.10-alt1
- 255.10

* Tue Jul 09 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.9-alt1
- 255.9.
- Add systemd-filesystem package.

* Tue Jun 25 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.8-alt1
- 255.8

* Fri Jun 21 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.7-alt1
- 255.7
- Merge systemd-sysvinit to main systemd package.
- Return "Provide necessary environment variables to generators" patch.
- Build with qrencode support (and bsod service).
- Build with systemd-vmspawn.

* Mon May 27 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.6-alt3
- Revert "systemd.pc: Fix compatibility with current package specs".
- Build with systemd macros from rpm-build.

* Sat May 25 2024 Arseny Maslennikov <arseny@altlinux.org> 1:255.6-alt2
- Fix compatibility with packages which install files outside %%_prefix, IOW,
  in the legacy unmerged-usr locations. (thanks to sin@)

* Mon May 13 2024 Alexey Shabalin <shaba@altlinux.org> 1:255.6-alt1
- 255.6
- Migrate from /lib to /usr/lib (usrmerge).
- Build with p11kit and fido2 support.

* Thu Apr 18 2024 Arseny Maslennikov <arseny@altlinux.org> 1:254.10-alt2
- Adapted the package for filesystem >= 3:
  + put /bin after /usr/bin in default PATH for spawned processes;
  + fix symlink targets which were relative for standalone legacy directories.
  This makes us incompatible with filesystem < 3.
  See https://altlinux.org/Usrmerge for more information.

* Tue Mar 05 2024 Alexey Shabalin <shaba@altlinux.org> 1:254.10-alt1
- 254.10
- Increase vm.max_map_count (ALT#48094)

* Mon Feb 05 2024 Alexey Shabalin <shaba@altlinux.org> 1:254.9-alt1
- 254.9
- Add busctl to standalone utils package.

* Thu Dec 07 2023 Alexey Shabalin <shaba@altlinux.org> 1:254.7-alt1
- 254.7 (Fixes: CVE-2023-31439)

* Thu Oct 05 2023 Ivan A. Melnikov <iv@altlinux.org> 1:254.5-alt1.2
- NMU: fix build w/o tpm2

* Thu Oct 05 2023 Ivan A. Melnikov <iv@altlinux.org> 1:254.5-alt1.1
- NMU: build w/o tpm2 on loongarch64, riscv64 and mipsel
- don't require libseccomp when seccomp is disabled (thx asheplyakov@).

* Mon Oct 02 2023 Alexey Shabalin <shaba@altlinux.org> 1:254.5-alt1
- 254.5

* Mon Sep 25 2023 Alexey Shabalin <shaba@altlinux.org> 1:254.4-alt1
- 254.4
- Build with passwdqc instead of pwquality.
- Install 99-default-disable.preset to user-preset dir.
- Package /etc/systemd/nspawn to container package.

* Thu Aug 10 2023 Alexey Shabalin <shaba@altlinux.org> 1:253.8-alt1
- 253.8

* Thu Jul 27 2023 Alexey Shabalin <shaba@altlinux.org> 1:253.7-alt1
- 253.7

* Thu Jun 01 2023 Alexey Shabalin <shaba@altlinux.org> 1:253.5-alt1
- 253.5
- Enabled IMA support.
- Set first-boot-full-preset=true.
- Decreased default-timeout-sec and default-user-timeout-sec to 45.
- Set system-uid-max and system-gid-max to 999.
- Add ukify package.
- Add dirs to systemd package:
  + /etc/systemd/system.conf.d
  + /lib/systemd/system.conf.d
  + /etc/systemd/user.conf.d
  + /usr/lib/systemd/user.conf.d
- Drop udev 60-raw.rules.
- Add systemd-repart and systemd-shutdown to standalone utils package.

* Mon Mar 06 2023 Alexey Shabalin <shaba@altlinux.org> 1:252.7-alt1
- 252.7

* Sat Feb 18 2023 Alexey Shabalin <shaba@altlinux.org> 1:252.6-alt1
- 252.6

* Tue Feb 07 2023 Alexey Shabalin <shaba@altlinux.org> 1:252.5-alt1
- 252.5
- Set default status format to combined.
- Added "98-default-mac-none.link" to keep default MAC address of bridge/bond/team
- Set create-log-dirs to false and mkdir for journal in spec (fixed ALT#44399)

* Mon Jan 09 2023 Alexey Shabalin <shaba@altlinux.org> 1:252.4-alt1
- 252.4 (Fixes: CVE-2022-45873)
- Don't read locale settings from /etc/sysconfig/i18n.
- Update systemd-oomd defaults to friendlier values.
- Moved core and shared libs to /%%lib/systemd for multiarch.
- Moved homectl and userdbctl to %%_bindir

* Thu Dec 22 2022 Alexey Shabalin <shaba@altlinux.org> 1:251.10-alt1
- 251.10 (Fixes: CVE-2022-4415)

* Tue Dec 06 2022 Slava Aseev <ptrnine@altlinux.org> 1:251.8-alt3
- Provide necessary environment variables to user-managed generators.

* Fri Dec 02 2022 Evgeny Sinelnikov <sin@altlinux.org> 1:251.8-alt2
- Fix libnss-systemd postinstall scriptlet for compatibility with libnss-role
  conflict in order of modules in group NSS database (closes: #44505).
- Fix postuninstall scriptlets for cleanup systemd and mymachines NSS modules.

* Tue Nov 08 2022 Alexey Shabalin <shaba@altlinux.org> 1:251.8-alt1
- 251.8

* Thu Nov 03 2022 Alexey Shabalin <shaba@altlinux.org> 1:251.7-alt1
- 251.7 (Fixes: CVE-2022-45873)

* Thu Oct 06 2022 Alexey Shabalin <shaba@altlinux.org> 1:251.5-alt1
- 251.5

* Fri Sep 02 2022 Alexey Shabalin <shaba@altlinux.org> 1:251.4-alt1
- 251.4.
- add group sgx (ALT #41661).

* Thu Aug 11 2022 Oleg Solovyov <mcpain@altlinux.org> 1:249.12-alt3
- backport oomd commit from upstream (d784a8d)

* Fri May 06 2022 Alexey Shabalin <shaba@altlinux.org> 1:249.12-alt2
- Backport fixes nspawn.
- Don't enable audit by default.

* Mon May 02 2022 Alexey Shabalin <shaba@altlinux.org> 1:249.12-alt1
- 249.12.
- Replace egrep by "grep -E".

* Thu Apr 21 2022 Alexey Shabalin <shaba@altlinux.org> 1:249.11-alt1
- 249.11.
- udev is owner of /etc/systemd/network dir.
- disable firstboot service.

* Wed Feb 16 2022 Alexey Shabalin <shaba@altlinux.org> 1:249.10-alt1
- 249.10 (Fixes: CVE-2021-4034)

* Fri Jan 14 2022 Alexey Shabalin <shaba@altlinux.org> 1:249.9-alt1
- 249.9 (Fixes: CVE-2021-3997)

* Mon Dec 27 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt8
- Provides ntp-server was disable temporary in systemd-timesyncd.

* Sat Dec 25 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt7
- Add /etc/sysctl.conf to systemd-sysctl-common package.
- Add /etc/modules to new systemd-modules-common package.
- Add Provides/Obsoletes systemd-utils to systemd-utils-standalone package.
- Add Conflicts systemd to systemd-utils-standalone package.

* Tue Dec 21 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt6
- Fix package org.freedesktop.systemd1.policy (ALT#41595).
- Avoid chrooted-resolv requirements.

* Wed Dec 15 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt5
- update-helper: add missing loop over user units

* Sat Nov 27 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt4
- unit_is_bound_by_inactive: fix return pointer check

* Sat Nov 27 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt3
- Merge services files to main systemd package.
- Merge utils files to main systemd package.

* Tue Nov 23 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt2
- Add requires libnss-systemd to main systemd package for allow
  use units with dynamic users.

* Mon Nov 22 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.7-alt1
- 249.7

* Thu Nov 11 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.6-alt1
- 249.6

* Thu Oct 28 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.5-alt2
- Disable pager Hyperlink ANSI sequence support.
- Update post scripts for nss modules.

* Mon Oct 18 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.5-alt1
- 249.5
- Migrate to macros from rpm-macros-systemd.
- Add post script for update bootloader.

* Sun Sep 05 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.4-alt2
- Fixed systemd-oom user name typo.

* Thu Sep 02 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.4-alt1
- 249.4
- Disable build static libudev and libsystemd.
- Moved kernel.core_uses_pid=1 from 50-default.conf to 50-coredump.conf.
- Packaged /lib/systemd/systemd-update-helper for use in rpm macroses and filetriggers.
- Switched to use systemd-update-helper in systemd.filetrigger.
- Added filetrigger for sustemd user units.

* Sun Aug 22 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.3-alt2
- Fix read env from /lib/environment.d/*.conf.
- Allow execute system-generators from /usr/lib for compat.
- Add tests package.
- Execute systemctl reload-or-restart --marked services in rpm filetrigger.

* Wed Aug 18 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.3-alt1
- v249-stable snapshot
- Move common sysctl configs to new systemd-sysctl-common package (ALT #40588).
- Package /lib/systemd/system-shutdown and /lib/systemd/system-sleep dirs (ALT #39349).
- Delete resovconf(openresolv) settings before add (ALT #33589).

* Wed Jul 21 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.1-alt2
- Move sysusers configs to stateless package (ALT #40396).
- Move common tmpfiles configs to new systemd-tmpfiles-common package (ALT #40396).
- Package systemd-stateless as noarch.
- Drop systemd-stateless requies in systemd-journal-remote.

* Tue Jul 20 2021 Alexey Shabalin <shaba@altlinux.org> 1:249.1-alt1
- 249.1 (Fixes: CVE-2021-33910)
- Enable build stanadlone utils.
- Add alternatives for shared and standalone utils.
- Move systemd-sysusers to utils package.
- Merge standalone utils to systemd-utils-standalone package.
- Move rpm filetriggers to systemd-utils-filetriggers.

* Fri Jul 09 2021 Alexey Shabalin <shaba@altlinux.org> 1:249-alt1
- 249
- Add rpm filetrigger for systemd-modules-load.
- Drop altlinux-clock-setup.service.
- Add condition for build with bpf-framework (disabled).
- Define SBAT options for ALT Linux.
- Define system user GID as in setup package.
- Add migrate /etc/sysconfig/ i18n, keyboard, consolefont, network files/variables to %%post.
- Enable default LLMNR mode for systemd-resolver.
- Disable build standalone utils.

* Wed Jul 07 2021 Dmitry V. Levin <ldv@altlinux.org> 1:248.3-alt3
- NMU.
- Reverted all changes introduced in the previous release due to regressions
  (closes: #40392).
- Update from the previous release has not been tested due to urgency,
  all users of 248.3-alt2 are advised to wait for the next release.

* Sat Jun 26 2021 Alexey Shabalin <shaba@altlinux.org> 1:248.3-alt2
- Add rpm filetrigger for systemd-modules-load.
- Add rpm filetriggers for standalone utils.
- Switch to systemd-tmpfiles.standalone in udevd.init SysV script.
- udev do not requires systemd-utils.
- Drop altlinux-clock-setup.service.
- Add Conflicts with startup.
- Merge services files to main systemd package.
- Merge utils files to main systemd package.
- Add migrate /etc/sysconfig/ i18n, keyboard, consolefont, network files/variables to %%post.

* Thu May 27 2021 Alexey Shabalin <shaba@altlinux.org> 1:248.3-alt1
- 248.3
- Create systemd-oomd-defaults subpackage to install unit drop-ins that will
  configure systemd-oomd to monitor and act.
- Build systemd-resolved with:
  + DNSSEC disabled by default
  + mDNS disabled by default
  + LLMNR support in resolve-only mode by default.
- Merge udev-rules and udev-hwdb to udev package.

* Fri May 07 2021 Alexey Shabalin <shaba@altlinux.org> 1:248.2-alt1
- 248.2

* Wed Feb 10 2021 Alexey Shabalin <shaba@altlinux.org> 1:247.3-alt2
- Add efi_pstore kernel module requires to systemd-pstore.service

* Wed Feb 03 2021 Alexey Shabalin <shaba@altlinux.org> 1:247.3-alt1
- 247.3
- Enable systemd-pstore.service by default.

* Wed Dec 16 2020 Alexey Shabalin <shaba@altlinux.org> 1:247.2-alt1
- 247.2
- Move 80-container-host0.network to networkd subpackage.
- Add separate packages for standalone binaries:
  + systemd-modules-load
  + systemd-sysctl
  + systemd-sysusers
  + systemd-tmpfiles

* Tue Dec 08 2020 Alexey Shabalin <shaba@altlinux.org> 1:247.1-alt1
- 247.1

* Tue Dec 08 2020 Stanislav Levin <slev@altlinux.org> 1:247-alt2
- Backported fix for systemd GH#17768.

* Fri Nov 27 2020 Alexey Shabalin <shaba@altlinux.org> 1:247-alt1
- 247

* Sun Nov 08 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.6-alt5
- add cloud@altlinux.org key to import-pubring.gpg

* Mon Oct 19 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.6-alt4
- revert kernelinstalldir path /usr/lib/kernel/install.d -> /lib/kernel/install.d
- build systemd-boot for arm

* Fri Oct 16 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.6-alt3
- dhcp-server: offer router address as next-server (sbolshakov@)

* Sat Oct 03 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.6-alt2
- kernelinstalldir path /usr/lib/kernel/install.d -> /lib/kernel/install.d
- install kernel-install script to /sbin
- move systemd-boot and bootctl utils to systemd-boot-efi package

* Mon Sep 21 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.6-alt1
- 246.6

* Wed Sep 16 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.5-alt1
- 246.5

* Tue Sep 08 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.4-alt1
- 246.4

* Mon Aug 10 2020 Alexey Shabalin <shaba@altlinux.org> 1:246.1-alt1
- 246.1

* Mon Aug 03 2020 Alexey Shabalin <shaba@altlinux.org> 1:246-alt1
- 246

* Mon Jul 27 2020 Alexey Shabalin <shaba@altlinux.org> 1:245.7-alt1
- 245.7

* Tue Jul 07 2020 Nikita Ermakov <arei@altlinux.org> 1:245.6-alt2
- disable kexec-tools for riscv64

* Thu Jun 04 2020 Alexey Shabalin <shaba@altlinux.org> 1:245.6-alt1
- 245.6

* Thu Apr 30 2020 Alexey Shabalin <shaba@altlinux.org> 1:245.5-alt1
- 245.5

* Fri Apr 10 2020 Mikhail Gordeev <obirvalger@altlinux.org> 1:245.4-alt2
- add resolve files, located at /run, to the list of tracked by altlinux-libresolv files

* Wed Apr 08 2020 Alexey Shabalin <shaba@altlinux.org> 1:245.4-alt1
- 245.4

* Mon Mar 30 2020 Alexey Shabalin <shaba@altlinux.org> 1:245.3-alt1
- 245.3 (v245-stable branch)
- drop altlinux-kmsg-loglevel.service and altlinux-save-dmesg.service

* Tue Mar 24 2020 Alexey Shabalin <shaba@altlinux.org> 1:245.2-alt1
- 245.2 (v245-stable branch)

* Fri Mar 13 2020 Alexey Shabalin <shaba@altlinux.org> 1:245-alt3
- disable p11kit support (before enable, need move libp11-kit and libffi to /lib)

* Wed Mar 11 2020 Alexey Shabalin <shaba@altlinux.org> 1:245-alt2
- v245-stable branch (084df9c616fdfbcbf3d7fbe7dc6b975f1fa359d2)

* Fri Mar 06 2020 Alexey Shabalin <shaba@altlinux.org> 1:245-alt1
- 245
- move org.freedesktop.timesync1.service from systemd-service to systemd-timesyncd
- move resolve1 and network1 polkit policy from systemd-services to systemd-networkd
- build with -Dlink-networkd-shared=false and -Dlink-timesyncd-shared=false
- fixed package network.target and network-online.target
- package userdb to systemd-services
- build systemd-homed

* Mon Feb 17 2020 Alexey Shabalin <shaba@altlinux.org> 1:244.3-alt2
- move systemd-network-generator.service to systemd-networkd package
- avoid requires quota package

* Sun Feb 16 2020 Alexey Shabalin <shaba@altlinux.org> 1:244.3-alt1
- 244.3 (Fixes: CVE-2020-1712)

* Thu Dec 19 2019 Alexey Shabalin <shaba@altlinux.org> 1:244.1-alt1
- 244.1 (v244-stable branch)

* Wed Dec 04 2019 Alexey Shabalin <shaba@altlinux.org> 1:244-alt1
- 244
- switch default-hierarchy to unified (cgroup-v2)
- drop udev-extras package

* Fri Nov 22 2019 Alexey Shabalin <shaba@altlinux.org> 1:243.4-alt1
- 243.4 from stable branch

* Tue Nov 05 2019 Alexey Shabalin <shaba@altlinux.org> 1:243-alt4
- move completions to systemd-services (ALT #37352)
- group add vmusers in pre for udev package (ALT #37200)

* Mon Oct 14 2019 Alexey Shabalin <shaba@altlinux.org> 1:243-alt3
- merge with v243-stable ef677436aa203c24816021dd698b57f219f0ff64
- add symlink /usr/bin/systemctl -> /bin/systemctl for compat with other distros
- merge bash and zsh completion packages to utils and udev

* Sun Sep 29 2019 Alexey Shabalin <shaba@altlinux.org> 1:243-alt2
- merge with v243-stable fab6f010ac6c3bc93a10868de722d7c8c3622eb9

* Tue Sep 03 2019 Alexey Shabalin <shaba@altlinux.org> 1:243-alt1
- 243

* Fri Aug 09 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt11
- merge with v242-stable 07f0549ffe3413f0e78b656dd34d64681cbd8f00

* Thu Jul 18 2019 Dmitry Terekhin <jqt4@altlinux.org> 1:242-alt10.0.mips1
- build w/o lto on mipsel

* Wed Jul 17 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt10
- merge with v242-stable 572385e13566f9ca442ee3b46742159b905b4712:
  + networkd: fix link_up()
  + conf-parser: fix continuation handling
- random-util: eat up bad RDRAND values seen on AMD CPUs

* Tue Jul 16 2019 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:242-alt9
- udev: sysvinit-script:
  + do not use /dev mount options for /run;
  + add default for $tmpfs_options variable.

* Wed May 22 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt8
- silent execute egrep in rpm filetrigger

* Tue May 21 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt7
- add systemd-sysusers.filetrigger
- update rpm filetriggers
- add condition for run update resolv.conf

* Wed May 15 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt6
- merge with v242-stable 298d13df7ef1097fa4801de573f668cef23a22b3
- units: add usb-gadget.target (sbolshakov@)
- dhcp-server: offer router address as next-server (sbolshakov@)

* Sat May 04 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt5
- merge with v242-stable db2e367bfc3b119609f837eb973d915f6c550b2f

* Wed Apr 24 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt4
- update rpm systemd.filetrigger

* Sat Apr 20 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt3
- fix path in systemd.pc (ALT #36634)

* Fri Apr 19 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt2
- update patch timezone detection(mrdrew@)

* Sat Apr 13 2019 Alexey Shabalin <shaba@altlinux.org> 1:242-alt1
- 242 (Fixes: CVE-2019-3842)
- move execute systemctl daemon-reexec from post-script to filetrigger
- add requires systemd to libnss-systemd package (ALT #36267)
- move LOCKFILE to /run/lock in udev init script (ALT #35888)

* Tue Apr 09 2019 Andrey Bychkov <mrdrew@altlinux.org> 1:241-alt5
- this change includes the following (closes: #32346):
  + possibility to get the time zone from /etc/sysconfig/clock
  + set-timezone call adds the time zone to /etc/sysconfig/clock as well
  + user notification shown when two sources have different time zones
  + rollback of the change that had the file copied in case of separate /usr;
  now a symlink is created when calling set-timezone.

* Mon Apr 01 2019 Alexey Shabalin <shaba@altlinux.org> 1:241-alt4
- merge with v241-stable branch
- fixed error 'too many arguments' in rpm filetrigger (ALT #36461)

* Tue Feb 19 2019 Alexey Shabalin <shaba@altlinux.org> 1:241-alt3
- backport patches from master:
  + backlight: handle loading truncated file
  + udev-rules: update log messages about OWNER= or GROUP= settings on --resolve=names=never
    This also set lower log level for the messages. (fixes ALT#36135)
  + udev-rule, ethtool: several coding style cleanups

* Tue Feb 19 2019 Alexey Shabalin <shaba@altlinux.org> 1:241-alt2
- Fixes for the following security vulnerabilities:
  + CVE-2019-6454: systemd (PID1) crash with specially crafted D-Bus message

* Fri Feb 15 2019 Alexey Shabalin <shaba@altlinux.org> 1:241-alt1
- 241
- allow execute logind without systemd

* Fri Jan 11 2019 Alexey Shabalin <shaba@altlinux.org> 1:240-alt4
- merge with v240-stable branch
- udevadm: refuse to run trigger, control, settle and monitor commands in chroot
- sd-device: do not try SO_RCVBUF when setting receive buffer size
- sd-device: enable SO_PASSCRED again after fork()
- add build options -Dbump-proc-sys-fs-file-max=false and -Dbump-proc-sys-fs-nr-open=false
- build libsystemd as static and add libsystemd-devel-static package
- build libudev as static and add libudev-devel-static package

* Tue Jan 08 2019 Mikhail Efremov <sem@altlinux.org> 1:240-alt3
- journald: set a limit on the number of fields once more.
- Backported patches from upstream (fixes: CVE-2018-16864, CVE-2018-16865).

* Fri Jan 04 2019 Alexey Shabalin <shaba@altlinux.org> 1:240-alt2
- backport patches from upstream master (fixes ALT#35843, ALT#35840)

* Mon Dec 31 2018 Alexey Shabalin <shaba@altlinux.org> 1:240-alt1
- 240
- install systemd-run to /bin (for allow execute from udev rules for lvm2)
- install upstream completions for bash4

* Mon Oct 29 2018 Alexey Shabalin <shaba@altlinux.org> 1:239-alt3
- merge with v239-stable
- Fixes for the following security vulnerabilities:
  + CVE-2018-15688 dhcp6: make sure we have enough space for the DHCP6 option header
  + CVE-2018-15687 chown-recursive: rework the recursive logic to use O_PATH

* Mon Sep 17 2018 Alexey Shabalin <shaba@altlinux.org> 1:239-alt2
- merge with v239-stable
- build with libmicrohttpd-0.9.59

* Fri Jun 22 2018 Alexey Shabalin <shaba@altlinux.ru> 1:239-alt1
- 239
- backport some patches from master
- add portable package
- mount /run/user/500 with noexec
- static link systemd-udev and systemctl with libsystemd-shared
- build with gnu-efi suuport (systemd boot loader)
- Revert "Make hostnamed/localed/logind/machined/timedated D-Bus activatable"
- Revert "Start logind on demand via libpam-systemd"

* Wed May 16 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt8
- merge with v238-stable branch
- add "noexec" for /run/lock mount option

* Fri Apr 13 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt7
- merge with v238-stable branch

* Fri Apr 06 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt6
- move to systemd-utils package:
  + systemctl
  + journalctl
  + libsystemd-shared
- drop packages:
  + journalctl
  + libsystemd-shared
  + bash-completion-journalctl
  + zsh-completion-journalctl
- clenup Conflicts

* Tue Apr 03 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt5
- drop Conflicts in udev-rules (fixed update from p8)

* Fri Mar 30 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt4
- order all /*/sbin before /*/bin (thx imz@)
- add drop-in config with defined PATH for user
- split udev-rule-generator to separate package
- set default-kill-user-processes=true

* Thu Mar 29 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt3
- update Requires for allow update udev after systemd

* Sat Mar 24 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt2
- merge with v238-stable branch
- add group render

* Mon Mar 12 2018 Alexey Shabalin <shaba@altlinux.ru> 1:238-alt1
- 238
- fix build systemd.directive man
- move "journalctl --update-catalog" from %%post to filetrigger
- move "udevadm hwdb" from %%post to filetrigger
- add filetriggers for systemd-sysctl,systemd-binfmt

* Wed Feb 14 2018 Ivan Zakharyaschev <imz@altlinux.org> 1:237-alt3
- libsystemd doesn't obsolete the old split libs anymore (with
  different filenames), so that legacy binaries linked with them are
  not "obsoleted", too, whereas some new binaries can be installed.
  (That's in the spirit of shared libs policy.)
  (Note that the compat libraries are not packaged in any package now.)

* Tue Feb 13 2018 Alexey Shabalin <shaba@altlinux.ru> 1:237-alt2
- merge with v237-stable branch
- include additional directories in ProtectSystem
- let graphical-session-pre.target be manually started
- fix order in PATH (ALT #34527)
- add conflicts to ConsoleKit2 for logind

* Mon Jan 29 2018 Alexey Shabalin <shaba@altlinux.ru> 1:237-alt1
- 237
- build with libidn2

* Tue Jan 23 2018 Alexey Shabalin <shaba@altlinux.ru> 1:236-alt1
- 236

* Tue Nov 14 2017 Alexey Shabalin <shaba@altlinux.ru> 1:235-alt3
- fixed udevadm path in units

* Tue Nov 14 2017 Alexey Shabalin <shaba@altlinux.ru> 1:235-alt2
- fixed udevadm path in rules
- fixed man pages

* Wed Nov 08 2017 Alexey Shabalin <shaba@altlinux.ru> 1:235-alt1
- 235
- use default upstream path /bin (not /sbin) for binary
- enable sysusers and build stateless package

* Thu Oct 19 2017 Ivan Zakharyaschev <imz@altlinux.org> 1:234-alt4
- udevd.init (SysV): fix creating static device inodes (ALT: #34031).
  (Use an option introduced in v209 for "unsafe" tmpfiles actions,
  because the static devices are listed as such by kmod.)
- This also helps the unmounting of NFS when halting after having
  upgraded/reinstalled udev (& other) on a system with SysV init
  (ALT: #34019) by a lucky coincidence.

* Fri Aug 11 2017 Paul Wolneykien <manowar@altlinux.org> 1:234-alt3
- Fix: Make --root option really work (closes: 33749).

* Tue Jul 18 2017 Alexey Shabalin <shaba@altlinux.ru> 1:234-alt2
- merge with v234-stable branch
- avoid plymouth requires

* Thu Jul 13 2017 Alexey Shabalin <shaba@altlinux.ru> 1:234-alt1
- 234

* Thu Apr 27 2017 Anton Farygin <rider@altlinux.ru> 1:233-alt2
- added /lib/systemd/systemd-machined provides to systemd-container

* Thu Mar 02 2017 Alexey Shabalin <shaba@altlinux.ru> 1:233-alt1
- 233

* Mon Feb 13 2017 Alexey Shabalin <shaba@altlinux.ru> 1:232-alt3.git.486b3d0
- update conflicts

* Thu Feb 02 2017 Alexey Shabalin <shaba@altlinux.ru> 1:232-alt2.git.486b3d0
- upstream snapshot of master 486b3d08dbf6c6b0b20e2960990f864d5d95fd37

* Sun Nov 06 2016 Alexey Shabalin <shaba@altlinux.ru> 1:232-alt1
- 232
- split container support to systemd-container
- add libnss-systemd package

* Fri Sep 30 2016 Alexey Shabalin <shaba@altlinux.ru> 1:231-alt3
- build with libidn support
- backport upstream patches for networkd
- fix for the empty notify message
- build with option --without-kill-user-processes

* Fri Aug 05 2016 Alexey Shabalin <shaba@altlinux.ru> 1:231-alt2
- build without libidn support (ALT #32362)

* Wed Jul 27 2016 Alexey Shabalin <shaba@altlinux.ru> 1:231-alt1
- 231

* Mon May 23 2016 Alexey Shabalin <shaba@altlinux.ru> 1:230-alt1
- 230
- Drop libsystemd-{id128,daemon,login,journal}.so compat libs
- Remove systemd-bootchart

* Wed May 18 2016 Mikhail Efremov <sem@altlinux.org> 1:229-alt6
- Patch from upstream:
    + strbuf: set the proper character when creating new nodes
      (closes: #32060).

* Thu Apr 28 2016 Eugene Prokopiev <enp@altlinux.ru> 1:229-alt5
- fix alt-specific simpleresolv units

* Wed Apr 27 2016 Alexey Shabalin <shaba@altlinux.ru> 1:229-alt4
- fixed insecure core_pattern (ALT #32029)
- add enable kdm4 to preset (ALT #32027)

* Fri Apr 15 2016 Alexey Shabalin <shaba@altlinux.ru> 1:229-alt3
- Don't enable audit by default.
- drop support /lib/udev/devices.
- systemd-networkd-wait online times out with ipv6 disabled
- backport many patches from upstream master (see git log)

* Tue Apr 12 2016 Eugene Prokopiev <enp@altlinux.ru> 1:229-alt2
- add alt-specific simpleresolv units (closes: #31276)

* Fri Feb 19 2016 Alexey Shabalin <shaba@altlinux.ru> 1:229-alt1
- 229
- enable seccomp support
- useradd systemd-coredump to systemd-coredump package
- add alias tmpfiles.service for systemd-tmpfiles-setup.service
- return udevd-final service for copy generated rules to /etc/udev/rules.d/

* Tue Dec 08 2015 Alexey Shabalin <shaba@altlinux.ru> 1:228-alt2
- package dir /etc/systemd/network to systemd-networkd

* Wed Nov 18 2015 Alexey Shabalin <shaba@altlinux.ru> 1:228-alt1
- 228
- update altlinux-libresolv and altlinux-openresolv units
- disable use compiled-in list of DNS and NTP Google servers

* Tue Nov 03 2015 Alexey Shabalin <shaba@altlinux.ru> 1:227-alt1
- 227

* Tue Sep 08 2015 Alexey Shabalin <shaba@altlinux.ru> 1:226-alt1
- 226

* Wed Sep 02 2015 Alexey Shabalin <shaba@altlinux.ru> 1:225-alt2
- enable nss-mymachines in /etc/nsswitch.conf
- always install libnss-myhostname and libnss-mymachines

* Fri Aug 28 2015 Alexey Shabalin <shaba@altlinux.ru> 1:225-alt1
- 225

* Mon Aug 10 2015 Alexey Shabalin <shaba@altlinux.ru> 1:224-alt1
- 224
- drop python subpackages

* Thu Jul 23 2015 Alexey Shabalin <shaba@altlinux.ru> 1:222-alt2
- tmpfiles: downgrade errors when a file system does not support file attributes

* Wed Jul 15 2015 Alexey Shabalin <shaba@altlinux.ru> 1:222-alt1
- 222
- several patches from master

* Tue Jun 30 2015 Alexey Shabalin <shaba@altlinux.ru> 1:221-alt4
- backport patches from upstream master
- add systemd-firstboot to utils package
- autostart machines.target for multi-user.target

* Thu Jun 25 2015 Alexey Shabalin <shaba@altlinux.ru> 1:221-alt3
- backport patches from upstream master
- add --no-redirect for chkconfig in systemd-sysv-install

* Wed Jun 24 2015 Alexey Shabalin <shaba@altlinux.ru> 1:221-alt2
- add add_findreq_skiplist %%_x11sysconfdir/xinit.d/*

* Mon Jun 22 2015 Alexey Shabalin <shaba@altlinux.ru> 1:221-alt1
- 221

* Fri May 22 2015 Alexey Shabalin <shaba@altlinux.ru> 1:220-alt1
- 220
- add patches from master
- build with gcrypt support

* Wed Mar 04 2015 Alexey Shabalin <shaba@altlinux.ru> 1:219-alt2
- v219-stable snapshot 0436d5c5f4b39ba8177437fa92f082f8ef1830fb

* Tue Feb 24 2015 Alexey Shabalin <shaba@altlinux.ru> 1:219-alt1
- 219
- drop systemd-devel package

* Wed Nov 19 2014 Alexey Shabalin <shaba@altlinux.ru> 1:217-alt3
- sync with v217-stable branch

* Wed Nov 12 2014 Alexey Shabalin <shaba@altlinux.ru> 1:217-alt2
- udev hwdb: Change error message regarding missing hwdb.bin back to debug.

* Wed Oct 29 2014 Alexey Shabalin <shaba@altlinux.ru> 1:217-alt1
- 217

* Tue Sep 23 2014 Alexey Shabalin <shaba@altlinux.ru> 1:216-alt4
- backport fixes for timesyncd from upstream master
- backport many fixes for mem leak from upstream master

* Mon Sep 15 2014 Alexey Shabalin <shaba@altlinux.ru> 1:216-alt3
- move systemd-machine-id-setup to systemd-utils
- move configs /etc/{machine-info,hostname,vconsole.conf,locale.conf} to systemd-utils
- move all units files frorm systemd-utils,systemd-services to systemd

* Mon Sep 15 2014 Alexey Shabalin <shaba@altlinux.ru> 1:216-alt2
- move systemd-{halt,poweroff,reboot,shutdown} man pages to systemd package

* Fri Sep 05 2014 Alexey Shabalin <shaba@altlinux.ru> 1:216-alt1
- 216
- drop use /proc/sys/kernel/hotplug in init script (ALT#30275)
- split zsh completions for systemd, journalctl, udev (ALT#29698)
- update altlinux-openresolv units
- run first_time before display-manager (ALT#29200)
- add systemd-logind shell wrapper
- revert allow copy to /etc/localtime (Debian patch)
- make hostnamed/localed/logind/machined/timedated D-Bus activatable (Debian patch)
- split systemd-network support from main tmpfiles.d/systemd.conf
- move hostnamed/localed/logind/machined/timedated and *ctl utils to systemd-service package
- split pam_systemd to separate package
- add libnss-mymachines, libnss-resolve packages

* Fri Aug 15 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt14
- add altlinux-openresolv unit to networkd package

* Fri Aug 15 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt13
- fixed networkd and timesyncd preset

* Thu Aug 14 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt12
- split networkd and timesyncd into a separate packages

* Tue Aug 05 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt11
- set default polling interval on removable devices as well
- sysv: order initscripts which provide $network before network.target
- sysv-generator: do not generate 'Wants' symlinks to generated service files that will be shadowed by a native unit
- altlinux-update_chrooted.service -> altlinux-libresolv.path

* Tue Jul 08 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt10
- backport patches for generator from upstream master
- fix preun journal-gateway
- drop detect and set default.target
- update presets services
- skip log_parse_environment for initrd

* Wed Jul 02 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt9
- add alias for halt and reboot services
- don't do automatic cleanup in $XDG_RUNTIME_DIR

* Tue Jul 01 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt8
- drop prefdm.service
- add preset for display managers

* Mon Jun 30 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt7
- update ALTLinux units

* Mon Jun 30 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt6
- units: networkd - don't order wait-online.service before network.target
- libudev: queue - watch entire directory to allow the re-use of the watch descriptor

* Sat Jun 28 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt5
- backport fixes from upstream master branch

* Fri Jun 27 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt3
- revert "add systemd-vconsole-setup@.service for another way localize ttyX"
- revert "start systemd-ask-password-wall.service after getty@tty1.service"
- revert "increase RestartSec to 5 sec for getty services"

* Fri Jun 27 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt2
- snapshot v214-stable branch
- fixed sysv generator
- don't create symlinks /var/run, /var/lock (ALT#30138)

* Mon Jun 23 2014 Alexey Shabalin <shaba@altlinux.ru> 1:214-alt1
- switch to v214-stable branch

* Thu May 08 2014 Alexey Shabalin <shaba@altlinux.ru> 1:210-alt8
- increase RestartSec to 5 sec for getty services (ALT#30061)

* Thu Apr 24 2014 Alexey Shabalin <shaba@altlinux.ru> 1:210-alt7
- v210-stable snapshot (1ba98e163ed872d8744ff644e3d255b4be171bc6)
- fixed typo, /lib/systemd/network should work fine
- revert patch "udev always rename network"
- start systemd-sysctl.service after systemd-module-load.service
- start systemd-ask-password-wall.service after getty@tty1.service
- drop default enabled getty.target.wants/getty@tty*.service
- add systemd-vconsole-setup@.service for another way localize ttyX
- add config with "TTYVTDisallocate=no" for getty@tty1.service
- apply 1003-udev-netlink-null-rules.patch from opensuse
- drop network.service unit - use sysvinit script
- rename 99-default.preset to 99-default-disable.preset
- add 90-default.preset

* Mon Apr 14 2014 Sergey V Turchin <zerg@altlinux.org> 1:210-alt4.2
- NMU: don't disable getty for tty1 because prefdm have conflict
- NMU: don't disable plymouth-quit for xdm-like

* Wed Apr 09 2014 Sergey V Turchin <zerg@altlinux.org> 1:210-alt4.1
- NMU: disable getty for tty1 by default (ALT#29959)
- NMU: don't run prefdm before plymouth-quit

* Thu Mar 20 2014 Alexey Shabalin <shaba@altlinux.ru> 1:210-alt4
- v210-stable snapshot (28be65e12016d365783ac9646bf588ec68352b75)

* Wed Mar 19 2014 Gleb F-Malinovskiy <glebfm@altlinux.org> 1:210-alt3
- systemd-tmpfiles.filetrigger:
 + Skip filetrigger if root is fake (e.g. in hasher) (ALT#29895).
 + Move to utils subpackage.

* Fri Mar 07 2014 Alexey Shabalin <shaba@altlinux.ru> 1:210-alt2
- snapshot of systemd-stable/v210-stable
- update bash3 completions
- new distribution-agnostic configs should be redefine old configs

* Tue Feb 25 2014 Alexey Shabalin <shaba@altlinux.ru> 1:210-alt1
- 210
- build systemd-networkd
- drop systemd-startup-nologin.conf tmpfile, used upstream systemd-nologin.conf
- add and define conditions for seccomp(disabled), IMA(disabled), selinux(enabled), apparmor(disabled)
- updated bash3 completions
- all systemd-* libraries moved to libsystemd package
- update %%post
- renamed 80-net-name-slot.rules to 80-net-setup-link.rules
- give systemd-logind access to /proc when it's mounted with hidepid option
- /boot -> /boot/efi in efi-boot-generator
- return time zone setup from /etc/sysconfig/clock
- return hostname setup from /etc/sysconfig/network
- build python module
- build gtk-doc packages (libudev-devel-doc, libgudev-devel-doc)
- delete old dir /var/lib/systemd/random-seed

* Thu Jan  2 2014 Ivan Zakharyaschev <imz@altlinux.org> 1:208-alt4
- declare the file conflicts with systemd pkgs before the split of journalctl
  (Epoch 1 for the split pkg, so that the new split journalctl from Sisyphus
  or any branches conflicts with Epoch 0 old pkgs)
- declare shaba@ as the maintainer

* Thu Jan  2 2014 Ivan Zakharyaschev <imz@altlinux.org> 208-alt3
- split journalctl into a separate pkg
  (to be used for querying without systemd) (ALT#29674)

* Thu Oct 17 2013 Alexey Shabalin <shaba@altlinux.ru> 208-alt2
- update udev.init for create static inodes for SysV

* Wed Oct 02 2013 Alexey Shabalin <shaba@altlinux.ru> 208-alt1
- 208

* Tue Oct 01 2013 Alexey Shabalin <shaba@altlinux.ru> 207-alt3.git.a0f70805
- fixed post install (ALT#29411)

* Mon Sep 30 2013 Alexey Shabalin <shaba@altlinux.ru> 207-alt2.git.a0f70805
- fixed mount /usr (ALT#29407)
- default kernel.sysrq = 1 (ALT#29366)
- fixed error about /var/lib/systemd/random-seed

* Mon Sep 23 2013 Alexey Shabalin <shaba@altlinux.ru> 207-alt1.git.a0f70805
- upstream git snapshot a0f708053ba42c8289caed1107f498bbf332e204

* Wed Jul 24 2013 Alexey Shabalin <shaba@altlinux.ru> 206-alt1
- 206

* Fri Jul 05 2013 Alexey Shabalin <shaba@altlinux.ru> 205-alt1
- 205
- add udev.filetrigger for reload udev rules

* Thu Jun 13 2013 Sergey V Turchin <zerg@altlinux.org> 204-alt5
- turn off tmp.mount by default (ALT#29066)

* Wed May 29 2013 Alexey Shabalin <shaba@altlinux.ru> 204-alt4
- fix permition of /run/lock/serial (ALT#29032)
- move tmpfiles.d/{tmp.conf,x11.conf} to systemd-utils

* Mon May 27 2013 Alexey Shabalin <shaba@altlinux.ru> 204-alt3
- move /etc/modules-load.d/modules.conf from systemd to systemd-utils

* Fri May 17 2013 Alexey Shabalin <shaba@altlinux.ru> 204-alt2
- fix permitions for ALTLinux in /lib/tmpfiles.d/legacy.conf
- move sysctl  and tmpfiles configs to systemd-utils
- use /sbin/systemd-tmpfiles for create static inodes in SysV init script
- add systemd-coredump package

* Thu May 16 2013 Michael Shigorin <mike@altlinux.org> 204-alt1.1
- NMU: apply F18 patch to revert upstream breakage of ethX/ethY
  renaming, see also RH#896135, FDO#53837, FDO#56929

* Sun May 12 2013 Alexey Shabalin <shaba@altlinux.ru> 204-alt1
- 204
- add symlink /bin/systemctl -> /sbin/systemctl

* Wed May 08 2013 Alexey Shabalin <shaba@altlinux.ru> 203-alt1
- 203
- move root utils to /sbin
- split systemd-bash3 completion to several files
- disable build python module
- add systemd-utils package

* Tue Apr 09 2013 Alexey Shabalin <shaba@altlinux.ru> 201-alt1
- 201

* Mon Apr 08 2013 Alexey Shabalin <shaba@altlinux.ru> 200-alt3
- run systemd-vconsole-setup before getty.target

* Mon Apr 08 2013 Alexey Shabalin <shaba@altlinux.ru> 200-alt2
- fixed custom font in console
- remove conflict with hal for udev

* Fri Apr 05 2013 Alexey Shabalin <shaba@altlinux.ru> 200-alt1
- 200

* Tue Mar 12 2013 Alexey Shabalin <shaba@altlinux.ru> 198-alt1
- 198
- add systemd-journal-gateway package

* Tue Feb 12 2013 Alexey Shabalin <shaba@altlinux.ru> 197-alt6
- revert --action=add in systemd-udev-trigger.service

* Mon Feb 11 2013 Alexey Shabalin <shaba@altlinux.ru> 197-alt5
- mask 80-net-name-slot.rules in udev-rule-generator-net

* Thu Feb 07 2013 Alexey Shabalin <shaba@altlinux.ru> 197-alt4
- revert persistent net generator
- split package udev-rule-generator to udev-rule-generator-cdrom and udev-rule-generator-net
- add more preset dirs
- only enforce ALTLinux's disable-by-default policy

* Wed Feb 06 2013 Alexey Shabalin <shaba@altlinux.ru> 197-alt3
- move 75-net-description.rules and 75-tty-description.rules from udev-extras to udev-rules
- add default preset policy

* Tue Jan 29 2013 Alexey Shabalin <shaba@altlinux.ru> 197-alt2
- add --action=add to udevadm trigger in udevd.init
- add strict inter-package dependencies

* Wed Jan 16 2013 Alexey Shabalin <shaba@altlinux.ru> 197-alt1
- 197
- drop 75-persistent-net-generator.rules and write_net_rules
- revert support ALTLinux configuration files for console,locale,hostname
- build libnss-myhostname as separate package
- enable build bootchart
- fixed /etc/firsttime.d support

* Thu Nov 29 2012 Alexey Shabalin <shaba@altlinux.ru> 196-alt1
- 196
- move completion to separate noarch packages:
  bash-completion-systemd, bash-completion-udev, zsh-completion-systemd
- provide syslogd-daemon because the journal is fine as a syslog implementation
- add udev-hwdb package

* Thu Nov 22 2012 Alexey Shabalin <shaba@altlinux.ru> 195-alt3
- drop altlinux-storage-init.service,altlinux-wait-storage.service,altlinux-storage-init-late.service

* Thu Nov 22 2012 Alexey Shabalin <shaba@altlinux.ru> 195-alt2
- drop rtc.conf from modules-load.d

* Tue Oct 23 2012 Alexey Shabalin <shaba@altlinux.ru> 195-alt1
- 195

* Mon Oct 08 2012 Alexey Shabalin <shaba@altlinux.ru> 194-alt2
- add 60-raw.rules from util-linux

* Thu Oct 04 2012 Alexey Shabalin <shaba@altlinux.ru> 194-alt1
- 194

* Mon Oct 01 2012 Alexey Shabalin <shaba@altlinux.ru> 193-alt2
- drop altlinux-swap.service
- add /etc/profile.d/systemd.sh and export
  SYSTEMD_PAGER="/usr/bin/less -FR" (ALT#27784)

* Fri Sep 28 2012 Alexey Shabalin <shaba@altlinux.ru> 193-alt1
- 193
- add support build with microhttpd, but disable

* Thu Sep 27 2012 Alexey Shabalin <shaba@altlinux.ru> 192-alt1
- 192

* Fri Sep 21 2012 Alexey Shabalin <shaba@altlinux.ru> 190-alt1
- 190
- mask legacy services: halt, single, netfs
- fix load font on tty1-6 - add and autorun systemd-vconsole-setup@.service
- add package contains python binds for systemd APIs

* Tue Sep 18 2012 Alexey Shabalin <shaba@altlinux.ru> 189-alt4
- exclude run tmpfiles systemd-startup-nologin.conf from filetrigger
  for upgrade systemd. (ALT#27749)
- move create /run/nologin to separate file systemd-startup-nologin.conf.

* Fri Sep 14 2012 Alexey Shabalin <shaba@altlinux.ru> 189-alt3
- because initrd drop udev db, need full rebuild with udevadm trigger

* Wed Sep 12 2012 Alexey Shabalin <shaba@altlinux.ru> 189-alt2
- move libsystemd-journal,libsystemd-id128{-devel} to separate packages
- systemd-devel as noarch without any requires;
  many packages require pkgconfig/systemd.pc only

* Tue Aug 28 2012 Alexey Shabalin <shaba@altlinux.ru> 189-alt1
- snapshot fe1fed02c7637a2c18cd575f78be7fda27972148
- build without FSS (gcrypt and qrencode)

* Thu Aug 09 2012 Alexey Shabalin <shaba@altlinux.ru> 188-alt1
- 188
- update prefdm.service
- fix rule_generator.functions for udev > 185

* Wed Aug 08 2012 Alexey Shabalin <shaba@altlinux.ru> 187-alt5
- add rtc.conf to modules-load.d for load rtc kernel module at boot time
- drop altlinux-loadmodules.service
  add symlink /etc/modules-load.d/modules.conf -> /etc/modules
- add export SYSTEMD_LOG_TARGET=syslog in udev init script for don't log to kmsg (ALT#27610)

* Wed Aug 08 2012 Alexey Shabalin <shaba@altlinux.org> 187-alt4
- call multipath and kpartx with -u
- fix typo in altlinux-storage-init

* Wed Aug 08 2012 Alexey Shabalin <shaba@altlinux.org> 187-alt3
- run prefdm after getty.target
- add rpm filetrigger for create tmpfiles
- add Conflicts: DeviceKit (ALT#27612)
- add ploop devices to skip rules (ALT#27083)

* Wed Aug 01 2012 Alexey Shabalin <shaba@altlinux.ru> 187-alt2
- update network.service
- add a storage setup after cryptsetup.target
- cleanup spec
- update ALTLinux specific unit files
- add unit file for run scripts from /etc/firsttime.d after install distro
- add unit for update /etc/issue and /etc/issue.net files
- add systemd-rc-local-generator for ALTLinux
- add Conflicts: hal

* Fri Jul 20 2012 Alexey Shabalin <shaba@altlinux.ru> 187-alt1
- 187

* Mon Jul 16 2012 Alexey Shabalin <shaba@altlinux.ru> 186-alt1
- 186
- fix path to udev binary in init script (ALT#27471)
- change Obsoletes to Conflicts for libudev

* Wed Jun 20 2012 Alexey Shabalin <shaba@altlinux.ru> 185-alt3
- fix install - add Obsoletes: libudev < 185-alt3 (ALT#27472)

* Wed Jun 20 2012 Alexey Shabalin <shaba@altlinux.org> 185-alt2
- rename libudev to libudev1.
- return cd rule generator (ALT#26389).
- run setsysfont as ExecStartPre for getty instead of fbsetfont
  service.
- units: avoid redundant VT clearing by agetty (thx Michal Schmidt).
- ALTLinux support: Don't set LANG to "C" by default. (thx Mikhail Efremov) (ALT#27408).

* Tue Jun 05 2012 Alexey Shabalin <shaba@altlinux.ru> 185-alt1
- 185
- add udev subpackages
- drop gtk subpackage (move to systemd-ui)

* Fri Mar 16 2012 Alexey Shabalin <shaba@altlinux.ru> 44-alt1
- v44

* Mon Mar 05 2012 Alexey Shabalin <shaba@altlinux.ru> 43-alt2
- split libsystemd-daemon(-devel) and libsystemd-login(-devel) packages

* Wed Feb 22 2012 Alexey Shabalin <shaba@altlinux.ru> 43-alt1
- v43
- merge units into the main package

* Fri Jan 13 2012 Alexey Shabalin <shaba@altlinux.ru> 37-alt3
- adapt for filesystem-2.3.10-alt1

* Mon Nov 14 2011 Vitaly Kuznetsov <vitty@altlinux.ru> 37-alt2.1
- Rebuild with Python-2.7

* Tue Nov 01 2011 Alexey Shabalin <shaba@altlinux.ru> 37-alt2
- rebuild with libcryptsetup-1.4.0

* Wed Oct 12 2011 Alexey Shabalin <shaba@altlinux.ru> 37-alt1
- v37
- mask SYSV plymouth service

* Fri Sep 23 2011 Alexey Shabalin <shaba@altlinux.ru> 36-alt1
- v36

* Thu Sep 01 2011 Alexey Shabalin <shaba@altlinux.ru> 35-alt1
- v35

* Mon Aug 29 2011 Alexey Shabalin <shaba@altlinux.ru> 34-alt1
- v34

* Mon Aug 22 2011 Alexey Shabalin <shaba@altlinux.ru> 33-alt2.gite1915
- fix ABRT on service file reloading

* Mon Aug 08 2011 Alexey Shabalin <shaba@altlinux.ru> 33-alt1
- v33

* Thu Jul 28 2011 Alexey Shabalin <shaba@altlinux.ru> 31-alt1
- v31
- add devel package

* Thu Jun 16 2011 Alexey Shabalin <shaba@altlinux.ru> 29-alt1
- v29

* Fri Jun 10 2011 Alexey Shabalin <shaba@altlinux.ru> 28-alt3
- allow enable/disable symlinks for ALTLinux
- enable chkconfig support in systemctl for ALTLinux

* Sun Jun 05 2011 Alexey Shabalin <shaba@altlinux.ru> 28-alt2
- rebuild with new libnotify

* Sun May 29 2011 Alexey Shabalin <shaba@altlinux.ru> 28-alt1
- v28

* Sun May 22 2011 Alexey Shabalin <shaba@altlinux.ru> 27-alt2
- backported fixes from upstream

* Fri May 20 2011 Alexey Shabalin <shaba@altlinux.ru> 27-alt1
- v27
- mask /etc/init.d/killall
- add Requires: libnss-myhostname
- drop previus patch for pull rpcbind.target to multi-user.target,
  nfs services must requires rpcbind.target

* Sat May 14 2011 Alexey Shabalin <shaba@altlinux.ru> 26-alt3
- update network.service
- pull rpcbind.target to multi-user.target

* Sat May 07 2011 Alexey Shabalin <shaba@altlinux.ru> 26-alt2
- move systemd-analyze(python) tool to subpackage

* Wed May 04 2011 Alexey Shabalin <shaba@altlinux.ru> 26-alt1
- v26
- /var/lock and /var/run on tmpfs
- add altlinux-kmsg-loglevel.service
- add altlinux-save-dmesg.service

* Tue Mar 22 2011 Alexey Shabalin <shaba@altlinux.ru> 20-alt3
- disable legacy services: fbsetfont and keytable

* Mon Mar 21 2011 Alexey Shabalin <shaba@altlinux.ru> 20-alt2
- disable swap enable by systemd, use altlinux-swap.service
- disable "SysVConsole" legacy output to console

* Wed Mar 09 2011 Alexey Shabalin <shaba@altlinux.ru> 20-alt1
- v20

* Fri Mar 04 2011 Alexey Shabalin <shaba@altlinux.ru> 19-alt3.git20110301
- add workaround Conflicts: SysVinit < 2.86-alt2 in sysvinit-utils

* Wed Mar 02 2011 Alexey Shabalin <shaba@altlinux.ru> 19-alt2.git20110301
- upstream snapshot 20110301

* Tue Mar 01 2011 Alexey Shabalin <shaba@altlinux.ru> 19-alt1
- v19
- add condstop, condreload for compatibility with ALTLinux

* Mon Feb 28 2011 Alexey Shabalin <shaba@altlinux.ru> 18-alt2.git20110225
- upstream snapshot 20110225
- modify altlinux-clock for run only when /etc/adjtime is missing, and use hwclock-load
- add support mount /proc with gid=proc
- add network.service

* Thu Feb 17 2011 Alexey Shabalin <shaba@altlinux.ru> 18-alt1
- v18

* Tue Feb 15 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt9.20110213
- add one altlinux-storage-init service (with altlinux-storage-init script) instead of altlinux-lvm, altlinux-multipath, altlinux-raid services

* Tue Feb 15 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt8.20110213
- fix run clock service
- add altlinux-swap service
- add altlinux-lvm, altlinux-multipath, altlinux-raid services

* Mon Feb 14 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt7.20110213
- adapt completion for bash3; thx to iv@
- add altlinux-clock service
- fix work with plymoth
- package dir /etc/modules-load.d and add example
- add quota services to local-fs.target
- build with libcryptsetup support

* Wed Feb 09 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt6.20110209
- upstream snapshot
- plymouth support
- drop multipath and evms services

* Mon Feb 07 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt5
- add multipath service
- add update_chrooted service
- add idetune service
- add evms service to git (but not install)

* Fri Feb 04 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt4
- add load legacy module configuration from /etc/modules
- use hwclock-load.service instead init.d/clock
- use systemd-random-seed-load.service instead init.d/random

* Thu Feb 03 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt3
- don't use sysinit
- fix symlink path for rc-local

* Tue Feb 01 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt2
- add prefdm service
- fix syslog name service
- add Before=sysinit.target to sysinit.service
- use mingetty instead of agetty

* Tue Jan 25 2011 Alexey Shabalin <shaba@altlinux.ru> 17-alt1
- version 17

* Fri Jan 14 2011 Alexey Shabalin <shaba@altlinux.ru> 16-alt1
- version 16

* Fri Nov 19 2010 Alexey Shabalin <shaba@altlinux.ru> 13-alt1
- version 13

* Sun Sep 19 2010 Alexey Shabalin <shaba@altlinux.ru> 10-alt1
- version 10 + snapshot Sep 22 2010

* Thu Sep 09 2010 Alexey Shabalin <shaba@altlinux.ru> 9-alt1
- version 9

* Thu Aug 26 2010 Alexey Shabalin <shaba@altlinux.ru> 8-alt1
- version 8
- build with libaudit

* Wed Aug 25 2010 Alexey Shabalin <shaba@altlinux.ru> 7-alt1
- version 7
- build with selinux

* Fri Jul 09 2010 Alexey Shabalin <shaba@altlinux.ru> 2-alt1
- version 2

* Wed Jul 07 2010 Alexey Shabalin <shaba@altlinux.ru> 1-alt1
- initial build for ALTLinux
