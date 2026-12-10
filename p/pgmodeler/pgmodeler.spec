Name: pgmodeler
Version: 2.0.1
Release: alt1

Summary: PostgreSQL Database Modeler

License: GPLv3
Group: Databases
Url: http://pgmodeler.com.br/

# Source-git: https://github.com/pgmodeler/pgmodeler.git
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-qt5 rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ libpq-devel libxml2-devel libXext-devel postgresql-devel
BuildRequires: qt6-base-devel qt6-svg-devel


%description
pgModeler - PostgreSQL Database Modeler - is an open source data modeling tool designed for PostgreSQL.
No more DDL commands written by hand let pgModeler do the job for you! This software reunites the concepts
of entity-relationship diagrams and the features that PostgreSQL implements as extensions of SQL standards.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_SKIP_INSTALL_RPATH=OFF \
    -DPGM_PREFIX=%prefix \
    -DPGM_BINDIR=%_bindir \
    -DPGM_PRIVATEBINDIR=%_bindir \
    -DPGM_PRIVATELIBDIR=%_libdir/%name \
    -DPGM_PLUGINSDIR=%_libdir/%name/plugins \
    -DPGM_SHAREDIR=%_datadir/%name \
    -DPGM_CONFDIR=%_datadir/%name/conf \
    -DPGM_DOCDIR=%_datadir/%name \
    -DPGM_LANGDIR=%_datadir/%name/lang \
    -DPGM_SAMPLESDIR=%_datadir/%name/samples \
    -DPGM_SCHEMASDIR=%_datadir/%name/schemas

%cmake_build

%install
%cmake_install

%files
%doc README.md CHANGELOG.md RELEASENOTES.md
%_bindir/%name
%_bindir/%name-cli
%_bindir/%name-ch
%_bindir/%name-se
%_datadir/%name/
%_libdir/%name/

%changelog
* Thu Dec 10 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.1-alt1
- new version 2.0.1

* Thu Nov 26 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.0-alt1
- new version 2.0.0
- switched to CMake.
- added BuildRequires: rpm-build-cmake and rpm-macros-cmake.

* Wed Mar 11 2026 Vitaly Lipatov <lav@altlinux.ru> 1.2.3-alt1
- new version 1.2.3

* Wed Feb 28 2024 Vitaly Lipatov <lav@altlinux.ru> 1.1.0-alt1
- new version 1.1.0 (with rpmrb script)

* Mon Dec 25 2023 Vitaly Lipatov <lav@altlinux.ru> 1.0.6-alt1
- new version 1.0.6 (with rpmrb script)
- switch to Qt6

* Fri Feb 14 2020 Vitaly Lipatov <lav@altlinux.ru> 0.9.2-alt1
- new version 0.9.2 (with rpmrb script)
- use _libdir

* Sat Jun 30 2018 Vitaly Lipatov <lav@altlinux.ru> 0.9.1-alt1
- new version 0.9.1 (with rpmrb script)

* Tue Jan 03 2017 Vitaly Lipatov <lav@altlinux.ru> 0.9.0-alt1
- new version 0.9.0 (with rpmrb script)

* Tue Aug 16 2016 Vitaly Lipatov <lav@altlinux.ru> 0.8.2-alt1
- build 0.8.2 release
- PostgreSQL version agnostic build

* Sun Dec 06 2015 Vitaly Lipatov <lav@altlinux.ru> 0.8.2-alt0beta
- initial build for ALT Linux Sisyphus

