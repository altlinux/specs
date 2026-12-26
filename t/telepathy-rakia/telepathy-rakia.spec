%define _name rakia
%def_disable check

Name: telepathy-%_name
Version: 0.8.0
Release: alt3.1

Summary: SIP connection manager for the Telepathy framework
License: LGPL-2.1
Group: Networking/Instant messaging
Url: http://sourceforge.net/projects/tp-sofiasip

Source: http://telepathy.freedesktop.org/releases/%name/%name-%version.tar.gz
Patch: telepathy-rakia-0.8.0-python3.patch

Obsoletes: telepathy-sofiasip
Provides: telepathy-sofiasip = %version-%release

BuildRequires: libdbus-devel libdbus-glib-devel libsofia-sip-glib-devel >= 1.12.11 libgio-devel >= 2.30
BuildRequires: libtelepathy-glib-devel >= 0.17.7
BuildRequires: xsltproc
%{?_enable_check:
BuildRequires: python-module-twisted-words python-module-twisted-core-gui dbus-tools-gui
BuildRequires: python-module-dbus python-module-service-identity}

%description
%name is a SIP connection manager for the Telepathy framework
(http://telepathy.freedesktop.org) based on the SofiaSIP-stack.

%package devel
Summary: Development files for %name
Group: Development/C
BuildArch: noarch
Obsoletes: telepathy-sofiasip-devel
Provides: telepathy-sofiasip-devel = %version-%release
Requires: %name = %version-%release

%description devel
This package provides development files and documentation for telepathy-%name
(SIP connection manager for the Telepathy framework)

%prep
%setup
%patch -p1

%build
%autoreconf
%configure
%make_build

%check
%make check

%install
%makeinstall_std

%files
%_libexecdir/telepathy-%_name
%_datadir/dbus-1/services/org.freedesktop.Telepathy.ConnectionManager.sofiasip.service
%_datadir/telepathy/managers/%_name.manager
%doc AUTHORS NEWS README TODO

%files devel
%_includedir/*
%_man8dir/%name.*

%changelog
* Sat Dec 26 2026 Yuri N. Sedunov <aris@altlinux.org> 0.8.0-alt3.1
- fixed build with python3

* Sun Jun 20 2021 Yuri N. Sedunov <aris@altlinux.org> 0.8.0-alt3
- updated BR

* Thu Nov 29 2018 Yuri N. Sedunov <aris@altlinux.org> 0.8.0-alt2
- disabled broken %%check (ALT #35672)

* Thu Oct 03 2013 Yuri N. Sedunov <aris@altlinux.org> 0.8.0-alt1
- 0.8.0

* Wed Sep 11 2013 Yuri N. Sedunov <aris@altlinux.org> 0.7.5-alt1
- 0.7.5

* Mon May 21 2012 Yuri N. Sedunov <aris@altlinux.org> 0.7.4-alt2
- fixed build

* Mon May 14 2012 Yuri N. Sedunov <aris@altlinux.org> 0.7.4-alt1
- 0.7.4

* Tue Nov 22 2011 Yuri N. Sedunov <aris@altlinux.org> 0.7.3-alt1
- first telepathy-rakia release

* Wed Aug 10 2011 Yuri N. Sedunov <aris@altlinux.org> 0.6.8-alt1
- 0.6.8

* Mon Mar 14 2011 Yuri N. Sedunov <aris@altlinux.org> 0.6.6-alt1
- 0.6.6

* Tue Oct 19 2010 Yuri N. Sedunov <aris@altlinux.org> 0.6.4-alt1
- 0.6.4

* Sun Aug 22 2010 Yuri N. Sedunov <aris@altlinux.org> 0.6.3-alt2
- python-module-twisted-core-gui added to buldreqs

* Tue Jun 22 2010 Yuri N. Sedunov <aris@altlinux.org> 0.6.3-alt1
- 0.6.3
- %%check section

* Mon Mar 29 2010 Yuri N. Sedunov <aris@altlinux.org> 0.6.2-alt1
- 0.6.2

* Mon Feb 22 2010 Yuri N. Sedunov <aris@altlinux.org> 0.6.1-alt1
- 0.6.1

* Wed Aug 26 2009 Yuri N. Sedunov <aris@altlinux.org> 0.5.17-alt1
- 0.5.17
- new devel package

* Wed Jun 03 2009 Yuri N. Sedunov <aris@altlinux.org> 0.5.15-alt1
- 0.5.15 development release

* Wed Mar 25 2009 Igor Zubkov <icesik@altlinux.org> 0.4.5-alt4
- fix rebuild

* Thu May 01 2008 Igor Zubkov <icesik@altlinux.org> 0.4.5-alt3
- fix rebuild
- buildreq

* Tue Jan 08 2008 Igor Zubkov <icesik@altlinux.org> 0.4.5-alt2
- add Url

* Thu Dec 06 2007 Igor Zubkov <icesik@altlinux.org> 0.4.5-alt1
- build for Sisyphus


