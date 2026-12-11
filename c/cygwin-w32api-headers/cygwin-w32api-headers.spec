%define target x86_64-pc-cygwin
%define target_prefix %_prefix/libexec/cygwin/%target/sys-root/usr

Name: cygwin-w32api-headers
Version: 14.0.0
Release: alt1

Summary: Windows API headers for the Cygwin x86_64 target

License: ZPL-2.1 AND LGPL-2.1-or-later AND ALT-Public-Domain
Group: Development/C
URL: https://www.mingw-w64.org/
BuildArch: noarch
# Source-url: https://downloads.sourceforge.net/mingw-w64/mingw-w64-v%version.tar.bz2
Source: %name-%version.tar
BuildRequires: cygwin64-filesystem

%description
Windows API declarations from mingw-w64 configured for the Cygwin ABI.

%package -n cygwin64-w32api-headers
Summary: Windows API headers for x86_64-pc-cygwin
Group: Development/C

%description -n cygwin64-w32api-headers
Windows API headers used to build Cygwin programs and its runtime.

%prep
%setup

%build
mkdir build
cd build
../mingw-w64-headers/configure --build=%_build --host=%target \
    --prefix=%target_prefix --includedir=%target_prefix/include/w32api \
    --enable-w32api

%install
%makeinstall_std -C build

%files -n cygwin64-w32api-headers
%doc COPYING DISCLAIMER DISCLAIMER.PD
%target_prefix/include/w32api/

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 14.0.0-alt1
- initial build for Sisyphus.

