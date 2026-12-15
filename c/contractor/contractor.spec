%define _libexecdir %_prefix/libexec
%define _name contractor
%define ver_major 9.0
%define rdn_name io.elementary.%_name

Name: %_name
Version: %ver_major.0
Release: alt1

Summary: D-BUS service for sharing data between apps
License: GPL-3.0-or-later
Group: Graphical desktop/Other
Url: https://github.com/elementary/contractor

Vcs: https://github.com/elementary/contractor.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson vala-tools
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(dbus-1)
BuildRequires: pkgconfig(gee-0.8)

%description
A sharing service that allows source apps to send their data to
registered destination apps. This way, data source apps don't have to
have the destination apps hard coded into them.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%files
%_libexecdir/%_name
%_datadir/dbus-1/services/%rdn_name.service
%doc README*

%changelog
* Tue Dec 15 2026 Yuri N. Sedunov <aris@altlinux.org> 9.0.0-alt1
- 9.0.0

* Mon Jul 19 2021 Yuri N. Sedunov <aris@altlinux.org> 0.3.5-alt1
- 0.3.5

* Fri Aug 10 2018 Yuri N. Sedunov <aris@altlinux.org> 0.3.4-alt1
- 0.3.4

* Sun May 20 2018 Yuri N. Sedunov <aris@altlinux.org> 0.3.3-alt1
- 0.3.3

* Fri Jan 06 2017 Yuri N. Sedunov <aris@altlinux.org> 0.3.2-alt1
- 0.3.2

* Thu Sep 10 2015 Yuri N. Sedunov <aris@altlinux.org> 0.3.1-alt1
- 0.3.1

* Mon Jan 06 2014 Igor Zubkov <icesik@altlinux.org> 0.3-alt4.r132
- r132

* Mon Nov 25 2013 Igor Zubkov <icesik@altlinux.org> 0.3-alt3.r131
- r131

* Mon Sep 16 2013 Igor Zubkov <icesik@altlinux.org> 0.3-alt2.revno130
- Add docs
- Make build verbose

* Wed Sep 11 2013 Igor Zubkov <icesik@altlinux.org> 0.3-alt1.revno130
- build for Sisyphus

