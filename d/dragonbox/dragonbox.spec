%define _unpackaged_files_terminate_build 1

%define soname 1

Name: dragonbox
Version: 1.1.3
Release: alt1

Summary: Fast float-to-string conversion algorithm (C++ library)
License: Apache-2.0 WITH LLVM-exception OR BSL-1.0
Group: Development/C++
Url: https://github.com/jk-jeon/dragonbox
Vcs: https://github.com/jk-jeon/dragonbox.git

Source: %name-%version.tar
Patch0: dragonbox-shared-lib.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: cmake
BuildRequires: ctest
BuildRequires: gcc-c++

%description
Dragonbox is an algorithm for converting floating-point numbers to their
shortest decimal representations.  This package provides a header-only C++
implementation of the algorithm together with a shared helper library
for std::to_chars-like conversion.

%package -n libdragonbox_to_chars%soname
Summary: Shared library for dragonbox
Group: System/Libraries

%description -n libdragonbox_to_chars%soname
Shared library implementing std::to_chars-like floating-point conversion
based on the Dragonbox algorithm.

%package devel
Summary: Development files for dragonbox
Group: Development/C++
Requires: libdragonbox_to_chars%soname = %EVR
Requires: libstdc++-devel

%description devel
Development files for dragonbox, a C++ library implementing a fast
float-to-string conversion algorithm.

%prep
%setup
%autopatch -p1

%build
%cmake \
  -DCMAKE_BUILD_TYPE=Release \
  -DDRAGONBOX_ENABLE_SUBPROJECT=ON \
  #
%cmake_build

%check
ctest --test-dir %_cmake__builddir/subproject/test --output-on-failure

%install
%cmake_install

%files -n libdragonbox_to_chars%soname
%_libdir/libdragonbox_to_chars.so.%soname
%_libdir/libdragonbox_to_chars.so.%version

%files devel
%doc README.md LICENSE-Apache2-LLVM LICENSE-Boost
%_includedir/dragonbox-%version/
%_libdir/libdragonbox_to_chars.so
%_libdir/cmake/dragonbox-%version/

%changelog
* Mon Nov 23 2026 Ilya Muhamadeev <nicourced@altlinux.org> 1.1.3-alt1
- Initial build.
