%define _unpackaged_files_terminate_build 1
%define _localstatedir /var

Name: sanlock
Version: 5.1.1
Release: alt1
Summary: A shared storage lock manager

Group: System/Configuration/Other
License: GPLv2 and GPLv2+ and LGPLv2+
Url: https://codeberg.org/sanlock/sanlock
Vcs: https://codeberg.org/sanlock/sanlock.git
Source: %name-%version.tar
Patch1: %name-%version-%release.patch

Requires: lib%name = %version-%release

BuildRequires(pre): rpm-build-python3
BuildRequires: libblkid-devel libuuid-devel libaio-devel libdevmapper-devel

%description
The sanlock daemon manages leases for applications running on a cluster
of hosts with shared storage.

%package -n lib%name
Summary: A shared disk lock manager library
Group: System/Libraries

%description -n lib%name
The %name-lib package contains the runtime libraries for sanlock,
a shared storage lock manager.
Hosts connected to a common SAN can use this to synchronize their
access to the shared disks.

%package devel
Summary: Development files for %name
Group: Development/C
Requires: lib%name = %version-%release

%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.

%prep
%setup
%patch1 -p1

%build
# upstream does not require configure
# upstream does not support _smp_mflags
CFLAGS=$RPM_OPT_FLAGS make -C wdmd
CFLAGS=$RPM_OPT_FLAGS make -C src

%install
make -C src \
        install LIBDIR=%_libdir \
        DESTDIR=%buildroot
make -C wdmd \
        install LIBDIR=%_libdir \
        DESTDIR=%buildroot

install -D -m 0644 init.d/sanlock.service %buildroot%_unitdir/sanlock.service
install -D -m 0644 init.d/sanlock.tmpfile %buildroot%_tmpfilesdir/sanlock.conf
install -D -m 0644 init.d/wdmd.service %buildroot%_unitdir/wdmd.service
install -D -m 0644 init.d/wdmd.tmpfile %buildroot%_tmpfilesdir/wdmd.conf
install -D -m 0644 init.d/wdmd.module %buildroot%_modulesloaddir/wdmd.conf
install -D -m 0755 init.d/systemd-wdmd %buildroot%_systemd_util_dir/systemd-wdmd

install -D -m 0644 src/logrotate.sanlock \
        %buildroot/etc/logrotate.d/sanlock

install -D -m 0644 init.d/sanlock.sysconfig \
        %buildroot/etc/sysconfig/sanlock

install -D -m 0644 init.d/wdmd.sysconfig \
        %buildroot/etc/sysconfig/wdmd

install -Dd -m 0755 %buildroot/etc/wdmd.d

%pre
groupadd -r -f %name >/dev/null 2>&1 ||:
useradd -r -d -M /run/%name -s /bin/false -c "sanlock user" -g %name -G disk %name >/dev/null 2>&1 ||:

%post
%post_service wdmd
%post_service sanlock

%preun
%preun_service wdmd
%preun_service sanlock

%files
%_unitdir/sanlock.service
%_tmpfilesdir/sanlock.conf
%_unitdir/wdmd.service
%_systemd_util_dir/systemd-wdmd
%_tmpfilesdir/wdmd.conf
%_modulesloaddir/wdmd.conf
%_sbindir/sanlock
%_sbindir/wdmd
%dir /etc/wdmd.d
%_man8dir/wdmd*
%_man8dir/sanlock*
%config(noreplace) %_sysconfdir/logrotate.d/sanlock
%config(noreplace) %_sysconfdir/sysconfig/sanlock
%config(noreplace) %_sysconfdir/sysconfig/wdmd

%files -n lib%name
%_libdir/libsanlock.so.*
%_libdir/libsanlock_client.so.*
%_libdir/libwdmd.so.*

%files devel
%_libdir/*.so
%_includedir/*
%_pkgconfigdir/*

%changelog
* Fri Nov 27 2026 Alexey Shabalin <shaba@altlinux.org> 5.1.1-alt1
- 5.1.1
- Remove fence, reset, python subpackages
- Remove support sysvinit.

* Tue Nov 25 2025 Alexey Shabalin <shaba@altlinux.org> 4.2.0-alt1
- 4.2.0

* Thu Oct 16 2025 Alexey Shabalin <shaba@altlinux.org> 4.1.0-alt1
- 4.1.0

* Fri Dec 06 2024 Alexey Shabalin <shaba@altlinux.org> 3.9.5-alt1
- 3.9.5

* Fri May 31 2024 Alexey Shabalin <shaba@altlinux.org> 3.9.3-alt1
- 3.9.3

* Fri May 03 2024 Alexey Shabalin <shaba@altlinux.org> 3.9.2-alt1
- 3.9.2

* Mon Jan 15 2024 Alexey Shabalin <shaba@altlinux.org> 3.9.0-alt1
- 3.9.0

* Fri Nov 03 2023 Alexey Shabalin <shaba@altlinux.org> 3.8.5-alt2
- Fixed wdmd.service unit
- Not package dir in /run because is a tmpfs

* Thu Nov 03 2022 Alexey Shabalin <shaba@altlinux.org> 3.8.5-alt1
- 3.8.5

* Mon Aug 23 2021 Alexey Shabalin <shaba@altlinux.org> 3.8.4-alt1
- 3.8.4

* Wed Nov 25 2020 Alexey Shabalin <shaba@altlinux.org> 3.8.2-alt1
- 3.8.2

* Sat May 16 2020 Alexey Shabalin <shaba@altlinux.org> 3.8.1-alt1
- 3.8.1

* Sun Mar 08 2020 Alexey Shabalin <shaba@altlinux.org> 3.8.0-alt2
- package native systemd units

* Thu Jul 11 2019 Alexey Shabalin <shaba@altlinux.org> 3.8.0-alt1
- 3.8.0
- switch to python3

* Fri Apr 26 2019 Alexey Shabalin <shaba@altlinux.org> 3.7.1-alt1
- 3.7.1

* Wed Apr 03 2019 Alexey Shabalin <shaba@altlinux.org> 3.7.0-alt1
- 3.7.0

* Tue Jan 09 2018 Alexey Shabalin <shaba@altlinux.ru> 3.6.0-alt1
- 3.6.0

* Fri Jun 17 2016 Alexey Shabalin <shaba@altlinux.ru> 3.4.0-alt1
- 3.4.0

* Tue Jun 30 2015 Alexey Shabalin <shaba@altlinux.ru> 3.2.4-alt1
- 3.2.4

* Wed Sep 24 2014 Alexey Shabalin <shaba@altlinux.ru> 3.2.1-alt1
- 3.2.1

* Fri Jan 31 2014 Alexey Shabalin <shaba@altlinux.ru> 3.1.0-alt1
- initial build
