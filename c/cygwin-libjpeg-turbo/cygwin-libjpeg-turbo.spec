%define target x86_64-pc-cygwin
%define sysroot %_prefix/libexec/cygwin/%target/sys-root
%define target_prefix %sysroot/usr

Name: cygwin-libjpeg-turbo
Version: 3.2.1
Release: alt1

Summary: JPEG library for Cygwin x86_64

License: BSD-3-Clause AND IJG AND Zlib
Group: Development/C
URL: https://libjpeg-turbo.org/
BuildArch: noarch
# Source-url: https://github.com/libjpeg-turbo/libjpeg-turbo/releases/download/%version/libjpeg-turbo-%version.tar.gz
Source: %name-%version.tar
BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake nasm
BuildRequires: cygwin64-filesystem cygwin64-binutils cygwin64-gcc cygwin64-gcc-c++
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
libjpeg-turbo cross compiled from source for Cygwin x86_64.

%package -n cygwin64-libjpeg-turbo
Summary: JPEG target libraries and development files for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-libjpeg-turbo
Cygwin libjpeg and TurboJPEG DLLs, headers and libraries for cross development.

%prep
%setup

%build
%cmake -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_TOOLCHAIN_FILE=/usr/share/cygwin/toolchain-cygwin64.cmake \
    -DCMAKE_C_FLAGS:STRING="-O2 -g -pipe" \
    -DCMAKE_CXX_FLAGS:STRING="-O2 -g -pipe" \
    -DCMAKE_INSTALL_PREFIX=/usr -DCMAKE_INSTALL_LIBDIR=lib \
    -DENABLE_SHARED=ON -DENABLE_STATIC=ON -DWITH_SIMD=ON
%cmake_build

%install
DESTDIR=%buildroot%sysroot cmake --install %_cmake__builddir
rm -f %buildroot%target_prefix/bin/*.exe
rm -rf %buildroot%target_prefix/share/man %buildroot%_docdir

%files -n cygwin64-libjpeg-turbo
%doc LICENSE.md README.md
%target_prefix/bin/*.dll
%target_prefix/include/*
%target_prefix/lib/*
%target_prefix/share/*

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 3.2.1-alt1
- initial build for Sisyphus.

