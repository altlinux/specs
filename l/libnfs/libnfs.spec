%def_disable snapshot
%def_enable utils
%define sover 14
# running nfsd and root priviledges required
%def_disable check

Name: libnfs
Version: 5.0.3
Release: alt3

Summary: NFS client library
License: LGPLv2.1

Group: System/Libraries
Url: https://github.com/sahlberg/%name

%if_disabled snapshot
Source: %url/archive/%name-%version.tar.gz
%else
Vcs: https://github.com/sahlberg/libnfs.git
Source: %name-%version.tar
%endif
Patch1: CVE-2026-53689.patch
Patch2: CVE-2026-108985.patch

# Audit fixes (README.security-scan, upstream master May 2026, no CVE ids;
Patch3: 627e37d-zdr-malloc-clamp-1gb.patch
Patch4: 0a62821-nfs4-attr-sanity-check.patch
Patch5: 0e63985-nfs-no-recurse-dirent3.patch
Patch6: 504a70e4-nfs3-build-readdir-list.patch
Patch7: b661bb59-nfs-nfs4-iterative-dirent-lists.patch
Patch8: 3c23b77-zdr-clamp-max-size.patch

%{?_enable_check:BuildRequires(pre):rpm-macros-valgrind
BuildRequires: nfs-server sudo
%ifarch %valgrind_arches
BuildRequires: valgrind
%endif
}

%description
LIBNFS is a client library for accessing NFS shares over a network.

%package devel
Group: Development/C
Summary: NFS client library - development files
Requires: %name = %EVR

%description devel
LIBNFS is a client library for accessing NFS shares over a network.

This package provides libraries and header files for developing
applications that use %name.

%package utils
Summary: Utility programs for LibNFS
Group: Networking/Other
Requires: %name = %EVR

%description utils
This package provides utilities from LibNFS package.


%prep
%setup %{?_disable_snapshot:-n %name-%name-%version}
%autopatch -p1

%build
%add_optflags -Wno-error=discarded-qualifiers
%autoreconf
%configure --disable-static \
	%{?_disable_utils:--disable-utils}

%install
%makeinstall_std

%check
%make -k VERSION=3 test VERBOSE=1
%make -k VERSION=4 test VERBOSE=1

%files
%_libdir/%name.so.*
%doc README COPYING CHANGELOG

%files devel
%_includedir/nfsc/
%_libdir/%name.so
%_pkgconfigdir/%name.pc

%if_enabled utils
%files utils
%_bindir/nfs-ls
%_bindir/nfs-cat
%_bindir/nfs-cp
%_bindir/nfs-stat
%_man1dir/nfs-ls.1.*
%_man1dir/nfs-cat.1.*
%_man1dir/nfs-cp.1.*
%endif

%changelog
* Tue Dec 29 2026 Aleksandr Dovydenkov <asd@altlinux.org> 5.0.3-alt3
- fixes:
  + CVE-2026-53689
  + CVE-2026-108985
- security audit fixes from upstream README.security-scan.

* Tue Sep 15 2026 Aleksandr Dovydenkov <asd@altlinux.org> 5.0.3-alt2
- fix FTBFS

* Sun Feb 11 2024 Yuri N. Sedunov <aris@altlinux.org> 5.0.3-alt1
- 5.0.3

* Wed Aug 10 2022 Yuri N. Sedunov <aris@altlinux.org> 5.0.2-alt1
- 5.0.2

* Tue Mar 01 2022 Yuri N. Sedunov <aris@altlinux.org> 5.0.1-alt1
- updated to libnfs-5.0.1-3-g1703d44

* Wed Feb 13 2019 Yuri N. Sedunov <aris@altlinux.org> 4.0.0-alt1
- 4.0.0

* Sun Jul 08 2018 Yuri N. Sedunov <aris@altlinux.org> 3.0.0-alt1
- 3.0.0

* Sun Jun 25 2017 Yuri N. Sedunov <aris@altlinux.org> 2.0.0-alt1
- 2.0.0

* Thu Nov 17 2016 Yuri N. Sedunov <aris@altlinux.org> 1.11.0-alt1
- 1.11.0

* Fri Feb 05 2016 Yuri N. Sedunov <aris@altlinux.org> 1.10.0-alt1
- 1.10.0

* Tue Aug 11 2015 Yuri N. Sedunov <aris@altlinux.org> 1.9.8-alt1
- 1.9.8

* Tue Feb 10 2015 Yuri N. Sedunov <aris@altlinux.org> 1.9.7-alt1
- first build for Sisyphus
