%define target x86_64-pc-cygwin
%define cross_base %_prefix/libexec/cygwin
%define target_prefix %cross_base/%target/sys-root/usr

Name: cygwin
Version: 3.6.12
Release: alt1

Summary: Cygwin runtime and development sysroot for Linux cross compilation

License: LGPL-3.0-or-later AND GPL-3.0-or-later
Group: Development/C
URL: https://cygwin.com/
BuildArch: noarch
# Source-script: .gear/get-source.sh
Source: %name-%version.tar
Patch0: cygwin-disabled-dumper-deps.patch
Patch1: cygwin-mkvers-includes.patch
BuildRequires: gcc-c++ autoconf automake texinfo
BuildRequires: cygwin64-filesystem cygwin64-binutils
BuildRequires: cygwin64-gcc-bootstrap cygwin64-gcc-c++-bootstrap
BuildRequires: cygwin64-bootstrap-headers
BuildRequires: cygwin64-w32api-headers cygwin64-w32api-runtime
BuildRequires: cygwin64-default-manifest
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
Stable Cygwin runtime built from source for the x86_64-pc-cygwin cross
toolchain, packaged separately from the compiler.

%package -n cygwin64
Summary: Stable Cygwin x86_64 runtime and development files
Group: Development/C

%description -n cygwin64
Cygwin DLL, newlib headers and import libraries for cross compilation.
The package contains the sysroot, without host-incompatible utilities.

%prep
%setup
%patch0 -p1
%patch1 -p1
touch winsup/cygwin/tlsoffsets*.h winsup/cygwin/devices.cc
winsup/autogen.sh

%build
export PATH=%cross_base/bootstrap-gcc/bin:$PATH
export CFLAGS_FOR_TARGET="-O2 -g -Wno-error"
export CXXFLAGS_FOR_TARGET="-O2 -g -Wno-error"
mkdir build
cd build
../configure --build=%_build --host=%_host --target=%target \
    --prefix=%target_prefix --with-cross-bootstrap --disable-dumper --disable-doc
# Stable 3.6 builds utilities by default. Only newlib and the core DLL are
# needed before libstdc++ exists; these are upstream make targets.
%make_build all-target-newlib configure-target-winsup
%make_build -C %target/winsup/cygwin

%install
export PATH=%cross_base/bootstrap-gcc/bin:$PATH
%make_install -C build DESTDIR=%buildroot tooldir=%target_prefix \
    gcc_tooldir=%target_prefix install-target-newlib
%makeinstall_std -C build/%target/winsup/cygwin \
    tooldir=%target_prefix gcc_tooldir=%target_prefix
rm -rf %buildroot%target_prefix/etc %buildroot%target_prefix/sbin %buildroot%target_prefix/share
rm -f %buildroot%target_prefix/bin/*.exe %buildroot%target_prefix/bin/*cygserver-config
rm -f %buildroot%target_prefix/include/iconv.h %buildroot%target_prefix/include/unctrl.h
rm -rf %buildroot%target_prefix/include/rpc

%files -n cygwin64
%doc winsup/COPYING winsup/CYGWIN_LICENSE
%target_prefix/bin/cygwin1.dll
%target_prefix/include/*
%target_prefix/lib/*

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 3.6.12-alt1
- initial build for Sisyphus.

