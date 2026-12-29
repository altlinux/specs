%define _unpackaged_files_terminate_build 1
%define abiversion 2

Name: sfcgal
Version: 2.3.1
Release: alt1

Summary: C++ library for OGC Simple Features geometry operations

# SFCGAL is LGPL-2.0-or-later; its use of CGAL GPL modules makes the
# distributed library GPL-3.0-or-later (see upstream README.md).
License: GPL-3.0-or-later
Group: System/Libraries
Url: https://gitlab.com/sfcgal/SFCGAL
# Source-url: https://gitlab.com/sfcgal/SFCGAL/-/archive/v%version/SFCGAL-v%version.tar.bz2
Source: %name-%version.tar
Patch0: sfcgal-medial-axis-test-i586.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ /usr/bin/ctest
BuildRequires: cgal-devel >= 5.6
BuildRequires: boost-devel boost-program_options-devel boost-test-devel
BuildRequires: libgmpxx-devel libmpfr-devel nlohmann-json-devel

%description
SFCGAL is a C++ wrapper library around CGAL supporting ISO 19107 and
OGC Simple Features for 2D and 3D operations. Its C and C++ APIs provide
standard geometry types with exact rational coordinates and geometric
algorithms, including operations used by PostGIS.

%package -n lib%name%abiversion
Summary: Shared SFCGAL geometry library
Group: System/Libraries

%description -n lib%name%abiversion
SFCGAL provides geometry types and operations compatible with OGC Simple
Features through C and C++ APIs. This package contains the shared library.

%package -n lib%name-devel
Summary: Development files for SFCGAL
Group: Development/C++

%description -n lib%name-devel
Headers, linker library and CMake and pkg-config metadata for developing
applications using SFCGAL.

%prep
%setup
%patch0 -p1

%build
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_SKIP_RPATH=ON \
    -DSFCGAL_BUILD_DOC=OFF \
    -DSFCGAL_BUILD_TESTS=ON
%cmake_build

%install
%cmake_install

%check
LD_LIBRARY_PATH="$PWD/%_cmake__builddir/src" %ctest

%files -n lib%name%abiversion
%doc AUTHORS README.md NEWS LICENSE
%_libdir/libSFCGAL.so.%abiversion
%_libdir/libSFCGAL.so.%version

%files -n lib%name-devel
%_includedir/SFCGAL/
%_libdir/libSFCGAL.so
%_libdir/cmake/SFCGAL/
%_pkgconfigdir/sfcgal.pc
%_bindir/sfcgal-config

%changelog
* Mon Dec 28 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.1-alt1
- new version 2.3.1

* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.0-alt1
- initial build for Sisyphus (closes: #55723)

