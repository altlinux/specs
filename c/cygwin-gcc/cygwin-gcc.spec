%define target x86_64-pc-cygwin
%define cross_base %_prefix/libexec/cygwin
%define sysroot %cross_base/%target/sys-root
%define target_prefix %sysroot/usr
%define gcc_libdir %cross_base/lib/gcc/%target/15
%define gcc_libexecdir %cross_base/libexec/gcc/%target/15

Name: cygwin-gcc
Version: 15.3.0
Release: alt1

Summary: C and C++ cross compiler for Cygwin x86_64

License: GPL-3.0-or-later AND GPL-3.0-or-later WITH GCC-exception-3.1
Group: Development/C
URL: https://gcc.gnu.org/
# Source-url: https://ftp.gnu.org/gnu/gcc/gcc-%version/gcc-%version.tar.xz
Source: %name-%version.tar
Patch1: 0001-Always-define-WIN32_LEAN_AND_MEAN-before-windows.h.patch
Patch2: 0002-add-m-no-align-vector-insn-option-for-i386.patch
Patch3: 0003-Cygwin-use-SysV-ABI-on-x86_64.patch
Patch4: 0004-Cygwin-add-dummy-pthread-tsaware-and-large-address-a.patch
Patch5: 0005-Cygwin-handle-dllimport-properly-in-medium-model-V2.patch
Patch6: 0006-Cygwin-MinGW-skip-test.patch
Patch7: 0008-Cygwin-__cxa-atexit.patch
Patch8: 0009-Cygwin-libgomp-soname.patch
Patch9: 0010-Cygwin-g-time.patch
Patch10: 0011-Cygwin-newlib-ftm.patch
Patch11: 0012-Cygwin-define-STD_UNIX.patch
Patch12: 0013-Cygwin-libstdc-fix-a-handle-leak-in-mutex_base.patch
Patch13: 0601-libgcc-Respect-inhibit_libc-in-enable-execute-stack-.patch
Patch14: 1002-cygwin-ld-flags.patch

BuildRequires: gcc-c++ flex bison texinfo perl-podlators libgmp-devel libmpfr-devel libmpc-devel zlib-devel
BuildRequires: cygwin64-filesystem cygwin64-binutils cygwin64-w32api-headers
BuildRequires: cygwin64-w32api-runtime cygwin64 cygwin64-default-manifest
%brp_strip_none %gcc_libdir/* %target_prefix/*
%add_verify_elf_skiplist %gcc_libdir/* %target_prefix/*
%add_findreq_skiplist %gcc_libdir/*-gdb.py %cross_base/share/gcc-15/*

%description
Linux-hosted GCC for the x86_64-pc-cygwin target, including C and C++ and
the target runtime libraries. Cygwin itself is a separate source package.

%package common
Summary: Documentation for the Cygwin cross compiler
Group: Development/C
BuildArch: noarch

%description common
Common license and introductory documentation for Cygwin GCC.

%package -n cygwin64-cpp
Summary: C preprocessor for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-cpp
Cygwin cross C preprocessor and C language frontend.

%package -n cygwin64-gcc
Summary: C cross compiler for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-gcc
C compiler, libgcc and support libraries for the Cygwin x86_64 target.

%package -n cygwin64-gcc-c++
Summary: C++ cross compiler for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-gcc-c++
C++ compiler, headers, import libraries and libstdc++ DLL for Cygwin x86_64.

%prep
%setup
%patch1 -p1
%patch2 -p1
%patch3 -p1
%patch4 -p1
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1

%build
export gcc_cv_libc_provides_ssp=yes
export glibcxx_cv_realpath=yes
mkdir build
cd build
../configure --build=%_build --host=%_host --target=%target \
    --prefix=%cross_base --bindir=%_bindir --libexecdir=%cross_base/libexec \
    --mandir=%_mandir --infodir=%_infodir --with-sysroot=%sysroot \
    --with-as=%_bindir/%target-as --with-ld=%_bindir/%target-ld \
    --with-gnu-as --with-gnu-ld --enable-languages=c,c++,lto \
    --disable-bootstrap --disable-multilib --disable-nls --disable-werror \
    --enable-shared --enable-shared-libgcc --enable-threads=posix \
    --enable-lto --enable-libatomic --enable-libgomp --enable-libquadmath \
    --disable-libssp --disable-libcc1 --disable-libstdcxx-pch \
    --with-system-zlib --enable-checking=release --enable-__cxa_atexit \
    --enable-version-specific-runtime-libs --with-gcc-major-version-only \
    --with-default-libstdcxx-abi=gcc4-compatible --disable-symvers
%make_build

%install
%makeinstall_std -C build
rm -rf %buildroot%_infodir %buildroot%_mandir/man7
rm -rf %buildroot%gcc_libdir/include-fixed %buildroot%gcc_libdir/testsuite
find %buildroot -name '*.la' -delete
mkdir -p %buildroot%target_prefix/bin
find %buildroot%cross_base/lib/gcc/%target -name '*.dll' -exec mv -t %buildroot%target_prefix/bin {} +
# GCC searches these support files; symlinks also generate host package dependencies.
ln -s %_bindir/%target-as %buildroot%gcc_libdir/as
ln -s %_bindir/%target-ld %buildroot%gcc_libdir/ld
ln -s %gcc_libexecdir/cc1 %buildroot%gcc_libdir/cc1
ln -s %target_prefix/lib/libcygwin.a %buildroot%gcc_libdir/libcygwin.a
ln -s %target_prefix/lib/default-manifest.o %buildroot%gcc_libdir/default-manifest.o

%files common
%doc README COPYING3 COPYING.RUNTIME

%files -n cygwin64-cpp
%_bindir/%target-cpp
%gcc_libexecdir/cc1
%_mandir/man1/%target-cpp.1*

%files -n cygwin64-gcc
%_bindir/%target-gcc*
%_bindir/%target-gcov*
%_bindir/%target-lto-dump
%dir %cross_base/lib
%dir %cross_base/lib/gcc
%dir %cross_base/lib/gcc/%target
%dir %gcc_libdir
%dir %cross_base/libexec
%dir %cross_base/libexec/gcc
%dir %cross_base/libexec/gcc/%target
%dir %gcc_libexecdir
%gcc_libdir/as
%gcc_libdir/ld
%gcc_libdir/cc1
%gcc_libdir/default-manifest.o
%gcc_libdir/libcygwin.a
%gcc_libdir/*.o
%gcc_libdir/libatomic*
%gcc_libdir/libgcc*
%gcc_libdir/libgcov*
%gcc_libdir/libgomp*
%gcc_libdir/libquadmath*
%dir %gcc_libdir/include
%gcc_libdir/include/*.h
%gcc_libdir/install-tools/
%gcc_libdir/plugin/
%gcc_libexecdir/collect2
%gcc_libexecdir/lto*
%gcc_libexecdir/liblto_plugin.so
%gcc_libexecdir/install-tools/
%gcc_libexecdir/plugin/
%target_prefix/bin/cyggcc_s-seh-1.dll
%target_prefix/bin/cygatomic-1.dll
%target_prefix/bin/cyggomp-1.dll
%target_prefix/bin/cygquadmath-0.dll
%_mandir/man1/%target-gcc.1*
%_mandir/man1/%target-gcov*.1*
%_mandir/man1/%target-lto-dump.1*

%files -n cygwin64-gcc-c++
%_bindir/%target-g++
%_bindir/%target-c++
%gcc_libexecdir/cc1plus
%gcc_libexecdir/g++-mapper-server
%gcc_libdir/include/c++/
%gcc_libdir/libstdc++*
%gcc_libdir/libsupc++*
%target_prefix/bin/cygstdc++-6.dll
%dir %cross_base/share
%cross_base/share/gcc-15/
%_mandir/man1/%target-g++.1*

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 15.3.0-alt1
- initial build for Sisyphus.

