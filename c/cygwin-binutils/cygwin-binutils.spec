%define target x86_64-pc-cygwin
%define sysroot %_prefix/libexec/cygwin/%target/sys-root

Name: cygwin-binutils
Version: 2.47
Release: alt1

Summary: GNU binary utilities for the Cygwin x86_64 target

License: GPL-3.0-or-later AND LGPL-2.1-or-later
Group: Development/Other
URL: https://www.gnu.org/software/binutils/
# Source-url: https://ftp.gnu.org/gnu/binutils/binutils-%version.tar.xz
Source: %name-%version.tar
Patch0: w32api-sysroot.patch

BuildRequires: gcc-c++ flex bison texinfo perl-podlators zlib-devel libzstd-devel
BuildRequires: cygwin64-filesystem

%description
Linux-hosted assembler, linker and binary inspection tools targeting Cygwin.

%package -n cygwin64-binutils
Summary: GNU binary utilities for x86_64-pc-cygwin
Group: Development/Other

%description -n cygwin64-binutils
GNU assembler, linker, resource compiler and binary tools for Cygwin x86_64.

%prep
%setup
%patch0 -p1

%build
mkdir build
cd build
../configure --build=%_build --host=%_host --target=%target \
    --prefix=%_prefix/libexec/cygwin --bindir=%_bindir \
    --libdir=%_libdir/cygwin-binutils --mandir=%_mandir --infodir=%_infodir \
    --with-sysroot=%sysroot --disable-nls \
    --disable-werror --with-system-zlib --disable-gdb \
    --disable-sim --disable-gprofng --disable-libdecnumber
%make_build

%install
%makeinstall_std -C build
rm -rf %buildroot%_infodir %buildroot%_includedir
rm -f %buildroot%_libdir/libbfd* %buildroot%_libdir/libopcodes* %buildroot%_libdir/libiberty*
find %buildroot -name '*.la' -delete

%files -n cygwin64-binutils
%doc COPYING COPYING3
%_bindir/%target-*
%_prefix/libexec/cygwin/%target/bin/*
%_prefix/libexec/cygwin/%target/lib/ldscripts/
%_mandir/man1/%target-*
%_libdir/cygwin-binutils/bfd-plugins/

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 2.47-alt1
- initial build for Sisyphus.

