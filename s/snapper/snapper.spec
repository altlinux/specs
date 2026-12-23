# systemd units for snapper
%define snapper_svcs snapper-boot.service snapper-boot.timer snapper-cleanup.service snapper-cleanup.timer snapper-timeline.service snapper-timeline.timer snapperd.service
%define snapper_backup_svcs snapper-backup.service snapper-backup.timer snapper-sync.service

%define soname 8
%define _unpackaged_files_terminate_build 1

Name: snapper
Version: 0.13.2
Group: System/Base
Release: alt2
Summary: Tool for filesystem snapshot management
License: GPL-2.0-only
Url: http://snapper.io
Source0: %name-%version.tar
Patch0: %name-alt.patch
VCS: https://github.com/openSUSE/snapper

BuildRequires: autoconf
BuildRequires: automake
BuildRequires: libtool
BuildRequires: gettext
BuildRequires: gcc-c++
BuildRequires: make
BuildRequires: rpm-macros-systemd

BuildRequires: /usr/bin/xsltproc
BuildRequires: docbook-style-xsl
BuildRequires: libbtrfs-devel
BuildRequires: libmount-devel
BuildRequires: libselinux-devel
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: libacl-devel
BuildRequires: boost-devel
BuildRequires: e2fsprogs-devel
BuildRequires: libdbus-devel
BuildRequires: libjson-c-devel
BuildRequires: libe2fs-devel
BuildRequires: libncurses-devel
BuildRequires: libpam-devel
BuildRequires: zlib-devel
BuildRequires: libssl-devel
Requires: lib%name%soname = %EVR
Requires: diffutils

%description
Snapper helps you create, compare, and restore system snapshots-like
"save points" for your filesystems. It automatically cleans old snapshots to free
space and works with both Btrfs filesystems and LVM thin volumes. Ideal for
recovering lost files, tracking changes, or rolling back system updates.
Simple commands and a friendly interface make it easy for everyday users.

%package -n lib%name%soname
Summary: Library for filesystem snapshot management
Group: System/Base
Requires: util-linux
Requires: btrfs-progs
Requires: lib%name-common

%description -n lib%name%soname
This package contains the snapper shared library
for filesystem snapshot management.

%package -n snapper-backup
Requires: snapper = %EVR
Requires: jq
Summary: A backup program for snapper
Group: System/Base

%description -n snapper-backup
A backup program for snapshots created by snapper.

%package -n lib%name-common
Summary: Commmon files for lib%name
Group: System/Base
Requires: lib%name%soname = %EVR

%description -n lib%name-common
This package contains common files for the snapper shared library.

%package devel
Summary: Header files and development libraries for lib%name
Group: Development/Other
Requires: lib%name%soname = %EVR
Requires: libstdc++-devel
Requires: libacl-devel
Requires: boost-devel
Requires: libbtrfs-devel
Requires: libxml2-devel
Requires: libmount-devel

%description devel
This package contains header files and documentation for developing with
snapper.

%package tests
Summary: Integration tests for snapper
Group: Development/Other
Requires: lib%name%soname = %EVR

%description tests
%summary.

%package -n pam_snapper
Summary: PAM module for calling snapper
Group: System/Base
Requires: %name = %EVR

%description -n pam_snapper
A PAM module for calling snapper during user login and logout.


%prep
%setup
%patch0 -p1
# use libexecdir
find -type f -exec sed -i -e "s|/usr/lib/snapper|%_libexecdir/%name|g" {} ';'
sed -i -e "s|/usr/lib/systemd/system|%_unitdir|g"  data/Makefile.am
sed -i 's/man:snbk(5)/man:snbk(8)/' data/backup.timer

%build
autoreconf -vfi
%configure \
  --disable-ext4 \
  --disable-zypp \
  --enable-selinux \
  --with-pam-security=%_pam_modules_dir \
  %nil
%make_build

%install
%makeinstall_std
install -Dpm0644 data/sysconfig.snapper %buildroot%_sysconfdir/sysconfig/%name
# CmpDirs.cc uses private headers. Build it with -I. in the examples directory.
install -Dpm0644 -t examples/c++-lib/snapper snapper/Compare.h snapper/FileUtils.h
%find_lang %name
find %buildroot -name '*.la' -print -delete
rm -rf %buildroot%_sysconfdir/cron.hourly
rm -rf %buildroot%_sysconfdir/cron.daily
rm -rf %buildroot%_docdir/%name/COPYING
rm -rf %buildroot%_docdir/%name/AUTHORS

%check
make check

%post
%systemd_post %snapper_svcs

%preun
%systemd_preun %snapper_svcs

%postun
%systemd_postun_with_restart %snapper_svcs

%post -n snapper-backup
%systemd_post %snapper_backup_svcs

%preun -n snapper-backup
%systemd_preun %snapper_backup_svcs

%files -f snapper.lang
%doc AUTHORS COPYING
%_bindir/snapper
%_sbindir/mksubvolume
%_sbindir/snapperd
%config(noreplace) %_sysconfdir/logrotate.d/snapper
%_unitdir/snapper-boot.service
%_unitdir/snapper-boot.timer
%_unitdir/snapper-cleanup.service
%_unitdir/snapper-cleanup.timer
%_unitdir/snapper-timeline.service
%_unitdir/snapper-timeline.timer
%_unitdir/snapperd.service
%_datadir/bash-completion/completions/snapper
%_datadir/zsh/site-functions/_snapper
%_datadir/dbus-1/system.d/org.opensuse.Snapper.conf
%_datadir/dbus-1/system-services/org.opensuse.Snapper.service
%_mandir/man8/%name.8*
%_mandir/man8/mksubvolume.8*
%_mandir/man8/snapperd.8*
%_mandir/man5/snapper-configs.5*
%_libexecdir/%name/installation-helper
%_libexecdir/%name/systemd-helper

%files tests
%dir %_libdir/snapper
%_libdir/snapper/testsuite/

%files -n lib%name%soname
%_libdir/libsnapper.so.%{soname}*

%files -n snapper-backup
%_sbindir/snbk
%_sbindir/snapper-sync
%dir %_sysconfdir/snapper/backup-configs
%dir %_sysconfdir/snapper/certs
%_datadir/bash-completion/completions/snbk
%_unitdir/snapper-backup.service
%_unitdir/snapper-backup.timer
%_unitdir/snapper-sync.service
%_unitdir/snapper-boot.timer.d
%_unitdir/snapper-timeline.timer.d
%_man8dir/snbk.8*
%_man8dir/snapper-sync.8*
%_man5dir/snapper-backup-configs.5*


%files -n lib%name-common
%dir %_sysconfdir/%name
%dir %_sysconfdir/%name/configs
%dir %_libexecdir/%name
%dir %_libexecdir/%name/plugins
%dir %_datadir/%name
%dir %_datadir/%name/config-templates
%_datadir/%name/config-templates/default
%dir %_datadir/%name/filters
%_datadir/%name/filters/*.txt
%config(noreplace) %_sysconfdir/sysconfig/%name

%files devel
%doc examples/c/*.c
%doc examples/c++-lib/*.cc examples/c++-lib/snapper
%_libdir/libsnapper.so
%_includedir/%name/

%files -n pam_snapper
%_pam_modules_dir/*
%prefix/lib/pam_snapper/
%_mandir/man8/pam_snapper.8*

%changelog
* Wed Dec 23 2026 Anton Farygin <rider@altlinux.org> 0.13.2-alt2
- fixed change detection for preserved mtimes and invalidated stale comparison lists
- prevented snapperd from recreating deleted configuration files
- validated all configuration keys before applying changes
- fixed LIBSNAPPER_VERSION_AT_LEAST in the public header
- packaged snapper-sync, its systemd files and man page in snapper-backup
- added systemd scriptlets for snapper-backup and fixed the timer's man page reference
- included the plugins directory in libsnapper-common
- included the private headers for CmpDirs.cc in the examples directory

* Tue Dec 22 2026 Anton Farygin <rider@altlinux.org> 0.13.2-alt1
- 0.13.1 -> 0.13.2

* Mon May 04 2026 Anton Farygin <rider@altlinux.org> 0.13.1-alt1
- 0.13.0 -> 0.13.1

* Sun Sep 14 2025 Anton Farygin <rider@altlinux.com> 0.13.0-alt1
- 0.12.2 -> 0.13.0

* Fri Apr 25 2025 Anton Farygin <rider@altlinux.com> 0.12.2-alt1
- 0.12.1 -> 0.12.2

* Wed Jan 15 2025 Anton Farygin <rider@altlinux.ru> 0.12.1-alt1
- 0.12.0 -> 0.12.1

* Mon Dec 02 2024 Anton Farygin <rider@altlinux.ru> 0.12.0-alt1
- 0.11.2 -> 0.12.0

* Mon Oct 07 2024 Anton Farygin <rider@altlinux.ru> 0.11.2-alt1
- 0.11.2
- added fix to build in "unmerged usr" environments

* Fri Jul 12 2024 Anton Farygin <rider@altlinux.ru> 0.11.1-alt1
- 0.11.1

* Sat Apr 27 2024 Anton Farygin <rider@altlinux.ru> 0.11.0-alt1
- 0.11.0

* Sat Dec 30 2023 Anton Farygin <rider@altlinux.ru> 0.10.7-alt1
- 0.10.7

* Sun Nov 26 2023 Anton Farygin <rider@altlinux.ru> 0.10.6-alt1
- 0.10.6

* Mon Jun 26 2023 Anton Farygin <rider@altlinux.ru> 0.10.5-alt1
- 0.10.5
- fix pam module path (closes: #46653)

* Sat Jun 03 2023 Anton Farygin <rider@altlinux.ru> 0.10.4-alt1
- first build for ALT, based on specfile from Fedora project
