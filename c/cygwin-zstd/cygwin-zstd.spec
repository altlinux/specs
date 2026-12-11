%define target x86_64-pc-cygwin
%define sysroot %_prefix/libexec/cygwin/%target/sys-root
%define target_prefix %sysroot/usr

Name: cygwin-zstd
Version: 1.6.0
Release: alt1

Summary: Zstandard compression library for Cygwin x86_64

License: BSD-3-Clause OR GPL-2.0-only
Group: Development/C
URL: https://github.com/meta/zstd
BuildArch: noarch
# Source-url: https://github.com/meta/zstd/releases/download/v%version/zstd-%version.tar.gz
Source: %name-%version.tar
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake
BuildRequires: cygwin64-filesystem cygwin64-binutils cygwin64-gcc cygwin64-gcc-c++
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
Zstandard compression library cross compiled from source for Cygwin x86_64.

%package -n cygwin64-zstd
Summary: Zstandard target library and development files for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-zstd
Cygwin Zstandard DLL, headers and libraries for cross development.

%prep
%setup

%build
%cmake -S build/cmake -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_TOOLCHAIN_FILE=/usr/share/cygwin/toolchain-cygwin64.cmake \
    -DCMAKE_C_FLAGS:STRING="-O2 -g -pipe" \
    -DCMAKE_CXX_FLAGS:STRING="-O2 -g -pipe" \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
    -DZSTD_BUILD_PROGRAMS=OFF -DZSTD_BUILD_TESTS=OFF \
    -DZSTD_BUILD_SHARED=ON -DZSTD_BUILD_STATIC=ON
%cmake_build

%install
DESTDIR=%buildroot%sysroot cmake --install %_cmake__builddir

%files -n cygwin64-zstd
%doc LICENSE COPYING README.md
%target_prefix/bin/*.dll
%target_prefix/include/*
%target_prefix/lib/*

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 1.6.0-alt1
- initial build for Sisyphus.

