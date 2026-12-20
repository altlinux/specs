%define soname 0
%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}
Name: libfcgi
Version: 2.4.11
Release: alt1

Summary: FastCGI library
License: OML
Group: System/Servers
URL: https://github.com/FastCGI-Archives/fcgi2
Source: %name-%version.tar

BuildRequires: gcc-c++ libstdc++-devel

%description
FastCGI is a language independent, scalable, open extension
to CGI that provides high performance without the limitations
of server specific APIs.

%package devel
Summary: FastCGI library
Group: System/Servers
Requires: %name = %EVR

%description devel
The %name-devel package contains libraries and header files for
developing applications that use %name.


%prep
%setup

%build
%autoreconf
%configure
%make

%install
%makeinstall

%files
%doc LICENSE.md README.md
%_libdir/*.so.%soname
%_libdir/*.so.%soname.*
%exclude %_bindir/cgi-fcgi
%exclude %_man1dir/cgi-fcgi.1.*

%files devel
%_includedir/*.h
%_man3dir/*.3.*
%_libdir/*.so
%_libdir/pkgconfig/*.pc
%exclude %_libdir/*.a

%changelog
* Sun Dec 20 2026 Anton Farygin <rider@altlinux.org> 2.4.11-alt1
- 2.4.7 -> 2.4.11

* Thu Nov 27 2025 Anton Farygin <rider@altlinux.com> 2.4.7-alt1
- 2.4.7

* Tue May 06 2025 Anton Farygin <rider@altlinux.com> 2.4.6-alt1
- 2.4.6 (Fixes: CVE-2025-23016)

* Thu Jan 16 2025 Anton Farygin <rider@altlinux.ru> 2.4.4-alt1
- 2.4.4

* Mon Dec 02 2024 Anton Farygin <rider@altlinux.ru> 2.4.3-alt1
- 2.4.3

* Wed Mar 27 2024 Anton Farygin <rider@altlinux.ru> 2.4.2-alt1
- 2.4.2 (Fixes: CVE-2012-6687)

* Mon Oct 25 2021 Anton Farygin <rider@altlinux.ru> 2.4.0-alt9
- NMU: fixed build with LTO

* Thu Feb 07 2013 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt8
- exclude %_bindir/cgi-fcgi

* Fri Feb 01 2013 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt7
- exclude static libs

* Tue May 22 2012 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt6
- fix build

* Thu Oct 28 2010 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt5.1
- rebuild (with the help of girar-nmu utility)

* Mon Jul 13 2009 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt5
- fix building with new glibc

* Sun Mar 25 2007 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt4
- add patch for recent php compatibility (lakostis@)

* Wed May 03 2006 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt3
- fix build

* Mon Jan 02 2006 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt2
- fixed x86_64 build, bug #8697

* Sun Nov 07 2005 LAKostis <lakostis at altlinux.ru> 2.4.0-alt1.1
- NMU;
- add missing requires for -devel.
- cleanup buildrequires.

* Sun Jun 19 2005 Denis Smirnov <mithraen@altlinux.ru> 2.4.0-alt1
- build

