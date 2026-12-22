%define sover 0

%def_disable clang

Name: libdjinterop
Version: 0.27.1
Release: alt1

Summary: C++ library for access to DJ record libraries

License: LGPL-3.0+
Group: System/Libraries
URL: https://github.com/xsco/libdjinterop
VCS: https://github.com/xsco/libdjinterop

# Source-url: https://github.com/xsco/libdjinterop/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
Patch0: %name-%version-%release.patch
Patch1: libdjinterop-0.20.2-alt-fix-GNUInstallDirs.patch

BuildRequires(pre): rpm-build-ninja
BuildRequires: cmake zlib-devel libsqlite3-devel
# build unit tests
BuildRequires: boost-filesystem-devel
%if_enabled clang
BuildRequires: clang-devel lld-devel
%else
BuildRequires: gcc-c++
%endif

%description
C++ library that allows access to database formats used to store information
about DJ record libraries.

%package -n %name%sover
Summary: Library for %name
Group: System/Libraries

%description -n %name%sover
C++ library that allows access to database formats used to store information
about DJ record libraries.

%package devel
Summary: Development files for %name
Group: Development/C++

%description devel
This package provides development files for %name.

%prep
%setup
%autopatch -p1

%build
%if_enabled clang
%define optflags_lto -flto=thin
export CC=clang
export CXX=clang++
export LDFLAGS="-fuse-ld=lld $LDFLAGS"
%endif
%cmake \
    -GNinja \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
#
cmake --build "%_cmake__builddir" -j%__nprocs

%install
%cmake_install

%files -n %name%sover
%doc LICENSE README.md
%_libdir/%name.so.%{sover}*

%files devel
%dir %_includedir/djinterop/
%dir %_includedir/djinterop/engine/
%dir %_includedir/djinterop/engine/v2/
%dir %_includedir/djinterop/engine/v3/
%_includedir/djinterop/*.hpp
%_includedir/djinterop/engine/*.hpp
%_includedir/djinterop/engine/v2/*.hpp
%_includedir/djinterop/engine/v3/*.hpp
%dir %_libdir/cmake/DjInterop/
%_libdir/cmake/DjInterop/*.cmake
%_pkgconfigdir/djinterop.pc
%_libdir/%name.so

%changelog
* Tue Dec 22 2026 Leontiy Volodin <lvol@altlinux.org> 0.27.1-alt1
- New version 0.27.1.
- Added VCS tag.

* Tue Apr 29 2025 Leontiy Volodin <lvol@altlinux.org> 0.24.3-alt3
- Added missing headers for install.

* Tue Apr 29 2025 Leontiy Volodin <lvol@altlinux.org> 0.24.3-alt2
- Fixed c++ version check for gcc above 10 or clang above 12.

* Mon Apr 28 2025 Leontiy Volodin <lvol@altlinux.org> 0.24.3-alt1
- New version 0.24.3.
- Added vcs tag.

* Fri Nov 29 2024 Leontiy Volodin <lvol@altlinux.org> 0.22.1-alt1
- New version 0.22.1.

* Mon Feb 26 2024 Leontiy Volodin <lvol@altlinux.org> 0.20.2-alt1
- Initial build for ALT Sisyphus (needed for mixxx 2.4.0).

