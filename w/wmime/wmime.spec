%define abiversion 4

Name: wmime
Version: 1.3.0
Release: alt1
Summary: C++ library for MIME messages and Internet mail services

License: GPL-3.0-or-later
Group: System/Libraries
Url: https://github.com/grommunio/wmime
# Source-url: https://github.com/grommunio/wmime/archive/refs/tags/wmime-%version.tar.gz
Source: %name-%version.tar

Patch1: fix-datetime-test-time-t-overflow.patch

BuildRequires(pre): rpm-macros-cmake
BuildRequires: rpm-build-cmake gcc-c++ /usr/bin/ctest
BuildRequires: pkgconfig(gnutls) pkgconfig(libgsasl) pkgconfig(cppunit)

%description
wmime is a descendant of VMime, a C++ library for parsing, generating and
modifying MIME messages and accessing IMAP, POP3 and SMTP services.

%package -n lib%name%abiversion
Summary: Shared library for MIME messages and Internet mail services
Group: System/Libraries

%description -n lib%name%abiversion
wmime provides C++ APIs for MIME messages, mail stores and transport services.
This package contains the shared library.

%package -n lib%name-devel
Summary: Development files for the wmime library
Group: Development/C++
Requires: lib%name%abiversion = %EVR

%description -n lib%name-devel
Headers, pkg-config metadata and CMake targets for developing applications
with the wmime library.

%prep
%setup
%patch1 -p1

%build
%cmake \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DVMIME_BUILD_STATIC_LIBRARY=OFF \
    -DVMIME_BUILD_TESTS=ON \
    -DVMIME_BUILD_SAMPLES=OFF \
    -DVMIME_BUILD_DOCUMENTATION=OFF \
    -DVMIME_CHARSETCONV_LIB=iconv \
    -DVMIME_TLS_SUPPORT_LIB=gnutls \
    -DVMIME_SENDMAIL_PATH=%_sbindir/sendmail
%cmake_build

%install
%cmake_install

%check
LC_ALL=C.UTF-8 ctest --test-dir %_cmake__builddir --output-on-failure

%files -n lib%name%abiversion
%_libdir/libwmime.so.%abiversion
%_libdir/libwmime.so.%abiversion.*
%doc README COPYING

%files -n lib%name-devel
%_includedir/vmime/
%_libdir/libwmime.so
%_pkgconfigdir/vmime.pc
%_pkgconfigdir/wmime.pc
%_libdir/cmake/vmime/

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 1.3.0-alt1
- initial build for Sisyphus

