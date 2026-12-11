%define target x86_64-pc-cygwin
%define sysroot %_prefix/libexec/cygwin/%target/sys-root
%define target_prefix %sysroot/usr

Name: cygwin-zlib
Version: 1.4
Release: alt1

Summary: zlib compression library for Cygwin x86_64

License: Zlib
Group: Development/C
URL: https://zlib.net/
BuildArch: noarch
# Source-url: https://zlib.net/zlib-%version.tar.gz
Source: %name-%version.tar
Patch2: zlib-1.3.2-configure.patch
Patch3: zlib-1.3.2-gzopen_w.patch
BuildRequires: cygwin64-filesystem cygwin64-binutils cygwin64-gcc
BuildRequires: cygwin64-w32api-headers
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
zlib compression library cross compiled from source for Cygwin x86_64.

%package -n cygwin64-zlib
Summary: zlib target library and development files for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-zlib
Cygwin zlib DLL, headers, import and static libraries for cross development.

%prep
%setup
%patch2 -p2
%patch3 -p2

%build
CHOST=%target ./configure --prefix=/usr
%make_build -f win32/Makefile.gcc \
    CC=%target-gcc AR=%target-ar RC=%target-windres STRIP=: \
    CFLAGS="-O2 -g -pipe" SHAREDLIB=cygz.dll IMPLIB=libz.dll.a all

%install
%make_install -f win32/Makefile.gcc \
    DESTDIR=%buildroot%sysroot BINARY_PATH=/usr/bin \
    INCLUDE_PATH=/usr/include LIBRARY_PATH=/usr/lib \
    prefix=/usr SHARED_MODE=1 SHAREDLIB=cygz.dll IMPLIB=libz.dll.a install

%files -n cygwin64-zlib
%doc README LICENSE
%target_prefix/bin/cygz.dll
%target_prefix/include/zlib.h
%target_prefix/include/zconf.h
%target_prefix/lib/libz*
%target_prefix/lib/pkgconfig/zlib.pc

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 1.4-alt1
- initial build for Sisyphus.

