%define soversion 3
%define libname libintel-ipsec-mb

Name: intel-ipsec-mb
Version: 3.0.1
Release: alt1

Summary: Multi-buffer cryptography library for IPsec
License: BSD-3-Clause AND Apache-2.0
Group: System/Libraries
Url: https://github.com/intel/intel-ipsec-mb
Source: %name-%version.tar
ExclusiveArch: x86_64

BuildRequires: cmake ctest nasm >= 2.14 perl-base

%description
Intel IPsec Multi-Buffer provides optimized implementations of ciphers,
hashes and authenticated encryption for parallel processing on x86-64.

%package -n %libname%soversion
Summary: %summary
Group: System/Libraries

%description -n %libname%soversion
This package contains the shared Intel IPsec Multi-Buffer library.

%package -n %libname-devel
Summary: Development files for the Intel IPsec Multi-Buffer library
Group: Development/C
Requires: %libname%soversion = %EVR

%description -n %libname-devel
This package contains the public C header, linker symlink and manual pages
for developing applications with the Intel IPsec Multi-Buffer library.

%prep
%setup

%build
%cmake -DEXTRA_CFLAGS:STRING="%optflags"
%cmake_build --target imb-kat

%install
%cmake_install

%check
%ctest --no-tests=error -R '^KAT::'

%files -n %libname%soversion
%doc LICENSE LICENSE.OpenSSL
%_libdir/libIPSec_MB.so.%soversion
%_libdir/libIPSec_MB.so.%version

%files -n %libname-devel
%doc README.md ReleaseNotes.md
%_includedir/intel-ipsec-mb.h
%_libdir/libIPSec_MB.so
%_man7dir/libipsec-mb.7*
%_man7dir/libipsec-mb-dev.7*

%changelog
* Sun Dec 06 2026 Anton Farygin <rider@altlinux.org> 3.0.1-alt1
- Initial build for Sisyphus.
