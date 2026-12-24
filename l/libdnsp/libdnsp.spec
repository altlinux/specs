Name: libdnsp
Version: 0.0.1
Release: alt1

Summary: C library for Samba AD DNS administration over MS-DNSP
License: GPL-3.0-or-later
Group: System/Libraries
Url: https://altlinux.space/samael-fhts/libdnsp
Source: %name-%version.tar

BuildRequires: cmake >= 3.20
BuildRequires: ctest gcc-c++ pkgconfig
BuildRequires: samba-devel >= 4.19
# These minimums do not guarantee a compatible SDK/PIDL pair.
# CMake checks generation of the selected IDL during configuration.
BuildRequires: samba-pidl >= 4.19
BuildRequires: libkrb5-devel
BuildRequires: pkgconfig(ndr) >= 3.0.1

%description
libdnsp provides a synchronous C API for managing DNS zones, nodes and
resource records on Samba Active Directory domain controllers over MS-DNSP.
The public headers are usable from C and C++ without Samba or Qt types.

%package devel
Summary: Development files for libdnsp
Group: Development/C
Requires: %name = %EVR

%description devel
Headers, pkg-config metadata and CMake package configuration for developing
C and C++ applications using libdnsp.

%prep
%setup

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DCMAKE_INSTALL_LIBDIR=%_lib \
    -DDNSP_BUILD_TESTS=ON
%cmake_build

%install
%cmake_install
cp -p samba/README.md SAMBA.md

%check
# Only offline tests are registered with CTest; live DC tests are opt-in.
%ctest

%files
%doc LICENSE.md README.md SAMBA.md
%_libdir/libdnsp.so.*

%files devel
%doc TESTING.md
%_includedir/libdnsp/
%_libdir/libdnsp.so
%_libdir/pkgconfig/libdnsp.pc
%_libdir/cmake/LibDnsp/

%changelog
* Wed Dec 23 2026 Semyon Knyazev <samael@altlinux.org> 0.0.1-alt1
- Initial build for ALT Linux.
