%define target x86_64-pc-cygwin
%define cross_base %_prefix/libexec/cygwin
%define target_prefix %cross_base/%target/sys-root/usr

Name: cygwin-default-manifest
Version: 6.5
Release: alt1

Summary: Default application manifest for Cygwin x86_64

License: FSFAP
Group: Development/C
URL: https://cygwin.com/
BuildArch: noarch
# Source-url: https://cygwin.com/pub/cygwin/src/release/windows-default-manifest/windows-default-manifest-%version-1-src.tar.xz
Source: %name-%version.tar
BuildRequires: autoconf automake cygwin64-filesystem cygwin64-binutils
BuildRequires: cygwin64-gcc-bootstrap
%brp_strip_none %target_prefix/*
%add_verify_elf_skiplist %target_prefix/*

%description
Source-built resource object declaring supported Windows versions and UAC
behaviour for applications compiled with the Cygwin cross compiler.

%package -n cygwin64-default-manifest
Summary: Default manifest resource for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-default-manifest
Default Windows application manifest compiled with the target windres.

%prep
%setup
tar -xf windows-default-manifest-%version.tar.bz2 --strip-components=1
autoreconf -fiv

%build
export PATH=%cross_base/bootstrap-gcc/bin:$PATH
%configure --host=%target --prefix=%target_prefix --libdir=%target_prefix/lib
%make_build

%install
export PATH=%cross_base/bootstrap-gcc/bin:$PATH
%makeinstall_std

%files -n cygwin64-default-manifest
%doc COPYING README
%target_prefix/lib/default-manifest.o

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 6.5-alt1
- initial build for Sisyphus.

