%define target x86_64-pc-cygwin
%define cross_base %_prefix/libexec/cygwin
%define target_prefix %cross_base/%target/sys-root/usr

Name: cygwin-w32api-runtime
Version: 14.0.0
Release: alt1

Summary: Windows API import libraries for Cygwin x86_64

License: ZPL-2.1 AND ALT-Public-Domain
Group: Development/C
URL: https://www.mingw-w64.org/
BuildArch: noarch
# Source-url: https://downloads.sourceforge.net/mingw-w64/mingw-w64-v%version.tar.bz2
Source: %name-%version.tar
BuildRequires: cygwin64-filesystem cygwin64-binutils cygwin64-w32api-headers
BuildRequires: cygwin64-gcc-bootstrap cygwin64-bootstrap-headers
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
Windows API import libraries built from mingw-w64 source in Cygwin mode.

%package -n cygwin64-w32api-runtime
Summary: Windows API import libraries for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-w32api-runtime
Import libraries for the Windows API used by the Cygwin cross toolchain.
These libraries use the Cygwin target and do not provide a MinGW toolchain.

%prep
%setup

%build
export PATH=%cross_base/bootstrap-gcc/bin:$PATH
mkdir build
cd build
../mingw-w64-crt/configure --build=%_build --host=%target \
    --prefix=%target_prefix --libdir=%target_prefix/lib/w32api \
    --includedir=%target_prefix/include/w32api \
    --enable-w32api --disable-lib32 --enable-lib64 \
    CFLAGS="-O2 -g" LDFLAGS=""
%make_build

%install
export PATH=%cross_base/bootstrap-gcc/bin:$PATH
%makeinstall_std -C build
rm -f %buildroot%target_prefix/include/w32api/*.c
mkdir -p %buildroot%cross_base/%target/bootstrap/usr/lib
ln -s ../../../sys-root/usr/lib/w32api %buildroot%cross_base/%target/bootstrap/usr/lib/w32api

%files -n cygwin64-w32api-runtime
%doc COPYING DISCLAIMER DISCLAIMER.PD
%target_prefix/lib/w32api/
%cross_base/%target/bootstrap/usr/lib/w32api

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 14.0.0-alt1
- initial build for Sisyphus.

