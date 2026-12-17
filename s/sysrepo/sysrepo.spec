%define _unpackaged_files_terminate_build 1
%define abiversion 8

Name: sysrepo
Version: 5.5.2
Release: alt1
Summary: YANG-based configuration and operational data store
License: BSD-3-Clause  
Group: System/Libraries
Url: https://github.com/sysrepo/sysrepo

Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires:  gcc
#BuildRequires:  gcc-c++
BuildRequires: pkgconfig(libyang) >= 5.4.0

Requires: %name-tools
%description
YANG-based configuration and operational data store - runtime Applications can
use sysrepo to store their configuration modeled by provided YANG model
instead of using e.g. flat configuration files. Sysrepo will ensure data
consistency of the data stored in the data store and enforce data constraints
defined by YANG model.

%package -n lib%name%abiversion
Summary:  Shared library for %name
Group: Development/C
Requires(pre): shadow-utils

%description -n lib%name%abiversion
libs files for %name

%package -n %name-devel
Summary: Development package for %name
Group: Development/C

%description -n %name-devel
Files for development with %name.

%package -n %name-tools
Summary: tools for %name package
Group: Development/C

%description -n %name-tools
Executable tools for %name.

%prep
%setup
%autopatch -p1 

%build
export CFLAGS="%optflags"
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_INSTALL_PREFIX:PATH=%prefix \
    -DSYSREPO_UMASK=007 \
    -DSYSREPO_GROUP=sysrepo \
    -DNACM_SRMON_DATA_PERM=660 \
    -DNOTIFD_SETUP=OFF \
    -DREPO_SHM_SETUP=OFF \
    -DREPO_PATH=%_sysconfdir/sysrepo \
    -DSYSTEMD_UNIT_DIR=%_unitdir
%cmake_build

%install
%cmakeinstall_std
mkdir -p %buildroot%_sysconfdir/sysrepo
mkdir -p %buildroot%_libdir/sysrepo/plugins
mkdir -p %buildroot%_libdir/sysrepo-plugind/plugins

%pre -n lib%name%abiversion
getent group sysrepo >/dev/null || groupadd -r sysrepo

%files -n %name-devel
%_libdir/*.so
%_libdir/cmake/Sysrepo/
%_pkgconfigdir/*.pc
%_includedir/*.h
%_includedir/%name/
%_datadir/yang/modules/%name/
%_man1dir/*.1.*

%files -n lib%name%abiversion
%_libdir/*.so.%abiversion
%_libdir/*.so.%abiversion.*
%dir %attr(0770,root,sysrepo) %_sysconfdir/sysrepo
%dir %_libdir/%name
%dir %_libdir/%name/plugins
%dir %_libdir/%name-plugind
%dir %_libdir/%name-plugind/plugins

%files -n %name-tools
%_bindir/*
%_man8dir/*.8.*
%_datadir/%name/scripts/

%changelog
* Thu Dec 17 2026 Pavel Shilov <zerospirit@altlinux.org> 5.5.2-alt1
- updated from 5.1.0 to 5.5.2

* Thu Jul 23 2026 Pavel Shilov <zerospirit@altlinux.org> 5.1.0-alt1
- 4.5.4 -> 5.1.0

* Mon Apr 06 2026 Pavel Shilov <zerospirit@altlinux.org> 4.5.4-alt1
- 4.2.10 -> 4.5.4

* Sat Dec 20 2025 Pavel Shilov <zerospirit@altlinux.org> 4.2.10-alt1
- 3.7.11 -> 4.2.10

* Wed Aug 20 2025 Pavel Shilov <zerospirit@altlinux.org> 3.7.11-alt1
- 3.6.11 -> 3.7.11

* Mon Aug 04 2025 Pavel Shilov <zerospirit@altlinux.org> 3.6.11-alt2
- Added sysrepoctl tool to the sysrepo-tools package.

* Sat Jul 26 2025 Pavel Shilov <zerospirit@altlinux.org> 3.6.11-alt1
- 3.3.10 -> 3.6.11

* Mon Apr 07 2025 Pavel Shilov <zerospirit@altlinux.org> 3.3.10-alt1
- Build based on upstream version

* Sat Mar 02 2024 Pavel Shilov <zerospirit@altlinux.org> 2.2.60-alt1
- initial build for Sisyphus
