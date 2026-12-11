%define target x86_64-pc-cygwin
%define cross_base %_prefix/libexec/cygwin
%define bootstrap_prefix %cross_base/bootstrap-gcc
%define bootstrap_sysroot %cross_base/%target/bootstrap

Name: cygwin-gcc-bootstrap
Version: 15.3.0
Release: alt1

Summary: Bootstrap C and C++ cross compiler for Cygwin x86_64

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
BuildRequires: cygwin64-filesystem cygwin64-binutils
BuildRequires: cygwin64-w32api-headers cygwin64-bootstrap-headers

# Host ELF tools are processed normally; target archives use the target strip.
%brp_strip_none %bootstrap_prefix/lib/gcc/%target/*
%add_verify_elf_skiplist %bootstrap_prefix/lib/gcc/%target/*

%description
First-stage C/C++ compiler and minimal libgcc for building Windows API import
libraries and the Cygwin runtime entirely from source.

%package -n cygwin64-gcc-bootstrap
Summary: Bootstrap C compiler and minimal libgcc for Cygwin x86_64
Group: Development/C

%description -n cygwin64-gcc-bootstrap
Minimal C compiler in a private prefix for the initial Cygwin build.
It is built without target runtime libraries or target program execution.

%package -n cygwin64-gcc-c++-bootstrap
Summary: Bootstrap C++ compiler for Cygwin x86_64
Group: Development/C

%description -n cygwin64-gcc-c++-bootstrap
C++ frontend used to build the Cygwin runtime before libstdc++ is available.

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
mkdir build
cd build
../configure --build=%_build --host=%_host --target=%target \
    --prefix=%bootstrap_prefix --libexecdir=%bootstrap_prefix/libexec \
    --with-sysroot=%bootstrap_sysroot \
    --with-as=%_bindir/%target-as --with-ld=%_bindir/%target-ld \
    --with-gnu-as --with-gnu-ld --enable-languages=c,c++ \
    --disable-bootstrap --disable-multilib --disable-nls --disable-werror \
    --disable-shared --disable-shared-libgcc --disable-threads \
    --disable-lto --disable-gcov --disable-libatomic --disable-libgomp \
    --disable-libquadmath --disable-libssp --disable-libcc1 \
    --with-system-zlib --enable-checking=release --enable-__cxa_atexit \
    --enable-version-specific-runtime-libs --with-gcc-major-version-only
%make_build all-gcc
%make_build all-target-libgcc CFLAGS_FOR_TARGET="-O2 -Dinhibit_libc"

%install
%make_install -C build DESTDIR=%buildroot install-gcc install-target-libgcc
rm -rf %buildroot%bootstrap_prefix/share
find %buildroot -name '*.la' -delete
mkdir -p %buildroot%_bindir
ln -s ../libexec/cygwin/bootstrap-gcc/bin/%target-gcc %buildroot%_bindir/%target-gcc-bootstrap
ln -s ../libexec/cygwin/bootstrap-gcc/bin/%target-g++ %buildroot%_bindir/%target-g++-bootstrap
mkdir -p %buildroot%bootstrap_prefix/%target
ln -s %bootstrap_sysroot/usr/include %buildroot%bootstrap_prefix/%target/include

%files -n cygwin64-gcc-bootstrap
%doc COPYING3 COPYING.RUNTIME
%_bindir/%target-gcc-bootstrap
%dir %bootstrap_prefix
%dir %bootstrap_prefix/bin
%dir %bootstrap_prefix/libexec
%dir %bootstrap_prefix/libexec/gcc
%dir %bootstrap_prefix/libexec/gcc/%target
%dir %bootstrap_prefix/libexec/gcc/%target/15
%bootstrap_prefix/bin/%target-gcc*
%bootstrap_prefix/bin/%target-cpp
%bootstrap_prefix/lib/
%bootstrap_prefix/libexec/gcc/%target/15/cc1
%bootstrap_prefix/libexec/gcc/%target/15/collect2
%bootstrap_prefix/libexec/gcc/%target/15/install-tools/
%bootstrap_prefix/libexec/gcc/%target/15/plugin/
%bootstrap_prefix/libexec/gcc/%target/15/lto-wrapper
%dir %bootstrap_prefix/%target
%bootstrap_prefix/%target/include

%files -n cygwin64-gcc-c++-bootstrap
%_bindir/%target-g++-bootstrap
%bootstrap_prefix/bin/%target-g++
%bootstrap_prefix/bin/%target-c++
%bootstrap_prefix/libexec/gcc/%target/15/cc1plus

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 15.3.0-alt1
- initial build for Sisyphus.

