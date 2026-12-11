%define target x86_64-pc-cygwin
%define bootstrap_sysroot %_prefix/libexec/cygwin/%target/bootstrap

Name: cygwin-bootstrap-headers
Version: 1.0.0
Release: alt1

Summary: Minimal headers for bootstrapping the Cygwin cross compiler

License: GPL-3.0-or-later
Group: Development/C
URL: https://cygwin.com/
BuildArch: noarch
Patch0: fake-cygwin-includes.patch
Patch1: cygwin-bootstrap-headers-strcmp.patch
BuildRequires: cygwin64-filesystem cygwin64-w32api-headers

%description
Minimal source headers used only to bootstrap GCC and the Cygwin runtime.

%package -n cygwin64-bootstrap-headers
Summary: Minimal Cygwin x86_64 headers for compiler bootstrap
Group: Development/C

%description -n cygwin64-bootstrap-headers
Temporary headers in a private bootstrap sysroot, separate from the real
Cygwin runtime headers. The Windows API headers come from w32api-headers.

%prep
%setup -c -T
mkdir headers
%patch0 -p1 -d headers
%patch1 -p1 -d headers

%install
mkdir -p %buildroot%bootstrap_sysroot/usr/include
cp -a headers/. %buildroot%bootstrap_sysroot/usr/include/
ln -s ../../../sys-root/usr/include/w32api %buildroot%bootstrap_sysroot/usr/include/w32api
mkdir -p %buildroot%bootstrap_sysroot/usr/lib

%files -n cygwin64-bootstrap-headers
%_prefix/libexec/cygwin/%target/bootstrap/

%changelog
* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.0-alt1
- initial build for Sisyphus.

