%define soname_upnp 22
%define soname_ixml 22

Name: libupnp
Version: 22.5.0
Release: alt1

Summary: Linux SDK for UPnP Devices
License: BSD
Group: System/Libraries
URL: https://pupnp.github.io/pupnp
VCS: https://github.com/pupnp/pupnp

Source: %name-%version.tar

BuildRequires: cmake gcc-c++

%define desc \
The Linux SDK for UPnP Devices (libupnp) provides developers with an API \
and open source code for building control points, devices, and bridges that \
are compliant with Version 1.0 of the Universal Plug and Play Device \
Architecture Specification.

%description %desc
UPnP is an architecture that enables discovery, event notification, and
control of devices on a network, independent of operating system, programming
language, or physical network connection. UPnP is based on common Internet
standards and specifications such as TCP/IP, HTTP, and XML. For detailed
information about UPnP, including the UPnP Device Architecture Specification,
please visit the UPnP Forum web site.

%package -n libixml%soname_ixml
Summary: Complementary library for Linux SDK for UPnP Devices
Group: System/Libraries

%package -n libupnp%soname_upnp
Summary: Linux SDK for UPnP Devices
Group: System/Libraries

%package devel
Summary: Development libraries and header files for libupnp
Group: Development/C

%description -n libixml%soname_ixml %desc

%description -n libupnp%soname_upnp %desc

%description devel %desc
This package contains libraries and header files needed to develop
applications using libupnp.

%prep
%setup

%build
%cmake -DUPNP_BUILD_STATIC=OFF
%cmake_build

%install
%cmake_install

%files -n libixml%soname_ixml
%_libdir/libixml.so.*

%files -n libupnp%soname_upnp
%_libdir/libupnp.so.*

%files devel
%doc README.md
%_includedir/*
%_libdir/*.so
%_libdir/cmake/*
%_pkgconfigdir/*

%changelog
* Mon Dec 28 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.5.0-alt1
- 22.5.0

* Mon Dec 14 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.4.1-alt1
- 22.4.1

* Thu Dec 10 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.4.0-alt1
- 22.4.0

* Wed Dec 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.3.0-alt1
- 22.3.0

* Tue Dec 01 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.7-alt1
- 22.2.7

* Mon Nov 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.6-alt1
- 22.2.6

* Fri Nov 27 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.5-alt1
- 22.2.5

* Thu Nov 19 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.4-alt1
- 22.2.4

* Tue Nov 17 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.3-alt1
- 22.2.3

* Wed Nov 11 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.2-alt1
- 22.2.2 released

* Mon Nov 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.1-alt1
- 22.2.1 released

* Thu Nov 05 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.2.0-alt1
- 22.2.0 released

* Mon Nov 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.1.10-alt1
- 22.1.10 released

* Thu Oct 29 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.1.9-alt1
- 22.1.9 released

* Fri Oct 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 22.1.8-alt1
- 22.1.8 released

* Thu Jun 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.0.2-alt1
- 2.0.2 relesed

* Wed Jun 17 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.0.1-alt1
- 2.0.1 released

* Thu Apr 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.18.5-alt1
- 1.18.5 (fixes: CVE-2026-41682)

* Mon Apr 06 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.18.4-alt1
- 1.18.4 released

* Wed Feb 11 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.30-alt1
- 1.14.30 released

* Mon Feb 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.29-alt1
- 1.14.29 released

* Mon Sep 22 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.25-alt1
- 1.14.25 released

* Mon Jun 16 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.24-alt1
- 1.14.24 released

* Mon Jun 09 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.23-alt1
- 1.14.23 released

* Tue Jun 03 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.22-alt1
- 1.14.22 released

* Tue Oct 08 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.20-alt1
- 1.14.20 released

* Tue Apr 23 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.14.19-alt1
- 1.14.19 released

* Mon Aug 28 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.18-alt1
- 1.14.18 released

* Wed May 03 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.17-alt1
- 1.14.17 released

* Fri Mar 31 2023 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.16-alt1
- 1.14.16 released

* Mon Nov 21 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.15-alt1
- 1.14.15 released

* Thu Oct 06 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.14-alt1
- 1.14.14 released

* Tue Aug 09 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.13-alt1
- 1.14.13 released

* Tue Oct 12 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.12-alt1
- 1.14.12 released

* Mon Sep 20 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.10-alt1
- 1.14.10 released

* Fri Jul 23 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.5-alt1
- 1.14.5 released (fixes: CVE-2021-28302)

* Tue Mar 23 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.2-alt1
- 1.14.2 released

* Wed Sep 16 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.14.0-alt1
- 1.14.0 released

* Sun May 24 2020 Alexey Shabalin <shaba@altlinux.org> 1.12.1-alt1
- 1.12.1 released

* Tue Dec 24 2019 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.10.1-alt1
- 1.10.1 released

* Mon Jul 23 2018 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.25-alt1
- 1.6.25 released

* Mon Dec 26 2016 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.21-alt1
- 1.6.21 released

* Mon Sep 05 2016 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.20-alt1
- 1.6.20 released

* Fri Jan 08 2016 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.19-alt2
- updated from git.83f3b34

* Tue Feb 25 2014 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.19-alt1
- 1.6.19 released

* Wed Feb 06 2013 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.18-alt1
- 1.6.18 released

* Sat Jun 23 2012 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.17-alt1
- 1.6.17 released

* Fri Nov 18 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.14-alt1
- 1.6.14 released

* Sat Nov 12 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.13-alt3
- add conflicts: to older libupnp

* Fri Nov 11 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.13-alt2
- package ixml library separately

* Fri Nov 11 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.13-alt1
- 1.6.13

* Fri Nov 11 2011 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.6.6-alt3
- rebuilt as legacy shared lib

* Thu Oct 28 2010 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.6.6-alt2
- Rebuilt for soname set-versions

* Fri Nov 13 2009 Repocop Q. A. Robot <repocop@altlinux.org> 1.6.6-alt1.qa1
- NMU (by repocop): the following fixes applied:
  * post_ldconfig for libupnp
  * postun_ldconfig for libupnp
  * postclean-05-filetriggers for spec file

* Mon Jul 14 2008 Sir Raorn <raorn@altlinux.ru> 1.6.6-alt1
- [1.6.6]

* Tue May 30 2006 Andrei Bulava <abulava@altlinux.ru> 1.3.1-alt1
- initial build for ALT Linux
