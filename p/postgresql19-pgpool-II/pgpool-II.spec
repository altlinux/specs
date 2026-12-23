%define pg_ver 19
%define prog_name pgpool-II
%define sname pgpool
%define enable_llvm %(if pg_server_config --configure | grep -q LLVM_CONFIG ; then echo 1; else echo 0; fi)
ExcludeArch: %ix86

Name: postgresql%pg_ver-%prog_name
Version: 4.8.0
Release: alt1
Summary: Pgpool is a connection pooling/replication server for PostgreSQL
License: BSD
Group: Databases
# Source git://git.postgresql.org/git/pgpool2.git
Url: http://www.pgpool.net
Source: %prog_name-%version.tar
Source1: pgpool.service
Source2: pgpool.tmpfiles
Source3: pgpool.init
Source4: pgpool.sysconfig
Patch0: 0001-Update-path-for-socket-and-log.patch
Patch1: 0002-pgpool-II-4.6.3-fix-build-doc.patch
Patch2: 0003-pgpool-II-4.8.0-fix-build-doc.patch

BuildRequires: OpenSP
BuildRequires: docbook-style-dsssl
BuildRequires: docbook-style-dsssl-utils
BuildRequires: docbook-style-xsl
BuildRequires: perl-parent
BuildRequires: xsltproc
#BuildRequires: libfreetds-devel
BuildRequires: flex
BuildRequires: postgresql%pg_ver-server-devel
BuildRequires: libpam-devel
BuildRequires: libmemcached-devel
BuildRequires: libssl-devel

Provides: pgpool2 = %EVR
Conflicts: pgpool2 < %EVR
Requires: postgresql%pg_ver-server
%add_findprov_skiplist %_libdir/libpgpoolpcp.so*
%filter_from_requires /^libpgpoolpcp\.so.*/d

%description
pgpool-II is a inherited project of pgpool (to classify from
pgpool-II, it is sometimes called as pgpool-I). For those of
you not familiar with pgpool-I, it is a multi-functional
middle ware for PostgreSQL that features connection pooling,
replication and load balancing functions. pgpool-I allows a
user to connect at most two PostgreSQL servers for higher
availability or for higher search performance compared to a
single PostgreSQL server.

Postgresql extensions libraries and sql files for pgpool-II.

%prep
%setup -n %prog_name-%version
%patch0 -p1
%patch1 -p1
%patch2 -p1

%build
export CC=%__cc
export CXX=%__cxx

%autoreconf
%configure \
    --disable-static \
    --with-pam \
    --with-openssl \
    --disable-rpath \
    --with-memcached=%_includedir/libmemcached \
    --sysconfdir=%_sysconfdir/%sname

%make_build
%make_build -C src/sql/pgpool-recovery
%make_build -C src/sql/pgpool-regclass
%make_build -C src/sql/pgpool_adm
%make_build -C doc all

%install
%make DESTDIR=%buildroot install
%make DESTDIR=%buildroot install -C src/sql/pgpool-recovery
%make DESTDIR=%buildroot install -C src/sql/pgpool-regclass
%make DESTDIR=%buildroot install -C src/sql/pgpool_adm

mkdir -p %buildroot{{%_logdir,%_datadir}/%sname,%_unitdir,%_initdir,%_tmpfilesdir,%_man1dir,%_man8dir}

install -p -m644 %SOURCE1 %buildroot%_unitdir/%sname.service
install -p -m644 %SOURCE2 %buildroot%_tmpfilesdir/%sname.conf
install -p -m755 %SOURCE3 %buildroot%_initdir/%sname
install -p -m644 -D %SOURCE4 %buildroot%_sysconfdir/sysconfig/%sname

mv %buildroot%_sysconfdir/%sname/pcp.conf.sample %buildroot%_sysconfdir/%sname/pcp.conf
mv %buildroot%_sysconfdir/%sname/pgpool.conf.sample %buildroot%_sysconfdir/%sname/pgpool.conf
mv %buildroot%_sysconfdir/%sname/pool_hba.conf.sample  %buildroot%_sysconfdir/%sname/pool_hba.conf
mv %buildroot%_sysconfdir/%sname/failover.sh.sample %buildroot%_sysconfdir/%sname/failover.sh
mv %buildroot%_sysconfdir/%sname/follow_primary.sh.sample %buildroot%_sysconfdir/%sname/follow_primary.sh
mv %buildroot%_sysconfdir/%sname/pgpool_remote_start.sample %buildroot%_sysconfdir/%sname/pgpool_remote_start
mv %buildroot%_sysconfdir/%sname/recovery_1st_stage.sample %buildroot%_sysconfdir/%sname/recovery_1st_stage

cp doc/src/sgml/man1/* %buildroot%_man1dir/
cp doc/src/sgml/man8/* %buildroot%_man8dir/

rm -f %buildroot%_libdir/*.{a,la}

%post
# Migrate configs from pgpool < 4.2.1
if [ $1 -eq 2 ]; then
    [ ! -f %_sysconfdir/pcp.conf ] || mv -f %_sysconfdir/pcp.conf %_sysconfdir/%sname/pcp.conf
    [ ! -f %_sysconfdir/pgpool.conf ] || mv -f %_sysconfdir/pgpool.conf %_sysconfdir/%sname/pgpool.conf
    [ ! -f %_sysconfdir/pool_hba.conf ] || mv -f %_sysconfdir/pool_hba.conf %_sysconfdir/%sname/pool_hba.conf
    chown root:postgres %_sysconfdir/%sname/*
    chmod 640 %_sysconfdir/%sname/*
fi
%post_service %sname

%preun
%preun_service %sname

%files
%doc NEWS COPYING src/sample doc/src/sgml/html
%dir %attr(750,root,postgres) %_sysconfdir/%sname
%config(noreplace) %attr(640,root,postgres) %_sysconfdir/%sname/*
%config(noreplace) %_sysconfdir/sysconfig/%sname
%_bindir/*
%_initdir/*
%_libdir/*.so.*
%_libdir/pgsql/*.so
%if %{enable_llvm}
%_libdir/pgsql/bitcode/*
%endif
%_datadir/%sname
%_datadir/%prog_name
%_datadir/pgsql/extension/*
%_unitdir/*
%_tmpfilesdir/*
%_man1dir/*
%_man8dir/*
%attr(1775,root,postgres) %dir %_logdir/%sname

%changelog
* Wed Dec 23 2026 Alexei Takaseev <taf@altlinux.org> 4.8.0-alt1
- 4.8.0

* Fri Dec 11 2026 Alexei Takaseev <taf@altlinux.org> 4.7.4-alt1
- 4.7.4 (Fixes: CVE-2026-92872, CVE-2026-92873)
- Build for PostgreSQL 19

* Mon Oct 05 2026 Alexei Takaseev <taf@altlinux.org> 4.7.3-alt3
- Fix start in SysV-init (ALT #36161)

* Fri Oct 02 2026 Alexei Takaseev <taf@altlinux.org> 4.7.3-alt2
- (Fixes: CVE-2026-92867, CVE-2026-92868, CVE-2026-92869, CVE-2026-92870, CVE-2026-92871)

* Wed Sep 30 2026 Alexei Takaseev <taf@altlinux.org> 4.7.3-alt1
- 4.7.3

* Mon Sep 21 2026 Alexei Takaseev <taf@altlinux.org> 4.7.2-alt2
- Fix FTBS, build for 64-bit only

* Sun Jun 07 2026 Alexei Takaseev <taf@altlinux.org> 4.7.2-alt1
- 4.7.2

* Tue Mar 17 2026 Alexei Takaseev <taf@altlinux.org> 4.7.1-alt2
- Use LLVM if it used in PostgreSQL

* Fri Feb 27 2026 Alexei Takaseev <taf@altlinux.org> 4.7.1-alt1
- 4.7.1

* Fri Dec 26 2025 Alexei Takaseev <taf@altlinux.org> 4.7.0-alt1
- 4.7.0
- 0001-Update-path-for-socket-and-log.patch
- Build only for 64-bit arch's and PG > 17
- Enable pgpool_adm PostgreSQL extention

* Mon Dec 15 2025 Alexei Takaseev <taf@altlinux.org> 4.6.5-alt1
- 4.6.5

* Thu Nov 27 2025 Alexei Takaseev <taf@altlinux.org> 4.6.4-alt1
- 4.6.4

* Mon Aug 25 2025 Alexei Takaseev <taf@altlinux.org> 4.6.3-alt1
- 4.6.3

* Sat May 31 2025 Alexei Takaseev <taf@altlinux.org> 4.6.2-alt1
- 4.6.2
- Use default version gcc on E2k

* Thu May 15 2025 Alexei Takaseev <taf@altlinux.org> 4.6.1-alt1
- 4.6.1 (Fixes CVE-2025-46801)

* Mon Mar 17 2025 Alexei Takaseev <taf@altlinux.org> 4.6.0-alt2
- Fix build documentation with DocBook 4.5
- Fix permissions for /var/log/pgpool (ALT #53450)
- Enable JIT for loongarch64

* Tue Mar 04 2025 Alexei Takaseev <taf@altlinux.org> 4.6.0-alt1
- 4.6.0

* Thu Nov 28 2024 Alexei Takaseev <taf@altlinux.org> 4.5.5-alt1
- 4.5.5

* Tue Nov 05 2024 Alexei Takaseev <taf@altlinux.org> 4.5.4-alt1
- 4.5.4
- Use GCC 13

* Tue Oct 01 2024 Alexei Takaseev <taf@altlinux.org> 4.2.19-alt1
- 4.2.19 (Fixes CVE-2023-22332, CVE-2024-45624)

* Tue Feb 08 2022 Alexey Shabalin <shaba@altlinux.org> 4.2.7-alt1
- 4.2.7

* Thu Mar 11 2021 Alexey Shabalin <shaba@altlinux.org> 4.2.2-alt2
- Fixed config files permissions.

* Wed Feb 24 2021 Alexey Shabalin <shaba@altlinux.org> 4.2.2-alt1
- 4.2.2
- Execute service as postgres system user.
- Move old configs to /etc/pgpool dir.

* Sun Feb 07 2021 Alexey Shabalin <shaba@altlinux.org> 4.2.1-alt1
- 4.2.1
- Execute service as pgpool system user.
- Move configs to /etc/pgpool dir.

* Tue Jan 22 2019 Alexey Shabalin <shaba@altlinux.org> 4.0.2-alt1
- 4.0.2
- build for postgresql11

* Wed Aug 29 2018 Grigory Ustinov <grenka@altlinux.org> 3.7.4-alt1.1
- NMU: Rebuild with new openssl 1.1.0.

* Tue Jul 24 2018 Alexey Shabalin <shaba@altlinux.org> 3.7.4-alt1
- 3.7.4
- rename package pgpool-II-lib to libpcp
- rename package pgpool-II-devel to libpcp-devel
- add package postgresql10-pgpool-II with postgresql extension

* Mon Feb 06 2012 Alexander V Openkin <open@altlinux.ru> 3.1.2-alt2
- 3.1.2 init script fixed

* Thu Feb 02 2012 Alexander V Openkin <open@altlinux.ru> 3.1.2-alt1
- 3.1.2 release

* Thu Jul 28 2011 Alexander V Openkin <open@altlinux.ru> 3.0.4-alt1
- 3.0.4 release

* Wed Mar 09 2011 Alexander V Openkin <open@altlinux.ru> 3.0.3-alt1
- 3.0.3 release

* Fri Sep 24 2010 Konstantin Pavlov <thresh@altlinux.org> 2.3.3-alt0.M40.7
- Apply patch fixing EINTR problem with pgpool health check.
- Log to /var/log/pgpool instead of slow syslog.

* Fri Jul 30 2010 Alexander V Openkin <open@altlinux.ru> 2.2.5-alt0.M40.2
- 2.3.3 release 

* Wed Oct 14 2009 Alexander V Openkin <open@altlinux.ru> 2.2.5-alt1
- 2.2.5 release

* Fri May 22 2009 Alexander V Openkin <open@altlinux.ru> 2.2.2-alt2
- New init script read the /etc/pgpool.d directory and running many pgpool instance 

* Tue May 05 2009 Alexander V Openkin <open@altlinux.ru> 2.2.2-alt1
- 2.2.2 release, new init script. 

* Wed Oct 22 2008 Alexander V Openkin <open@altlinux.ru> 2.1-alt1
- 2.1 release 

* Wed Sep 05 2007 Alexander V Openkin <open@altlinux.ru> 1.2-alt1
- changed init script (logging to syslog) 

* Tue Aug 28 2007 Alexander V Openkin <open@altlinux.ru> 1.2-alt0.4
- 1.2 release 

* Fri Jul 20 2007 Alexander V Openkin <open@altlinux.ru> 1.1.1-alt0.2
- pool_process_query.c: Fix kind mismatch error when load_balance_mode is true

