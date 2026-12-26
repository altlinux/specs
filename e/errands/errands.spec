%def_disable snapshot

%define _name Errands
%define ver_major 51
%define rdn_name io.github.mrvladus.List

#No rule to make target 'check'
%def_disable check

Name: errands
Version: %ver_major.3.1
Release: alt1

Summary: Todo application for GNOME
License: MIT
Group: Office
Url: https://github.com/mrvladus/Errands

Vcs: https://github.com/mrvladus/Errands.git

%if_disabled snapshot
Source: %url/archive/%version/%name-%version.tar.gz
%else
Source: %name-%version.tar
%endif

%define adw_ver 1.10

Requires: dconf yelp

BuildRequires: blueprint-compiler yelp-tools
BuildRequires: pkgconfig(libadwaita-1) >= %adw_ver
BuildRequires: pkgconfig(gtksourceview-5)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libportal-gtk4)
BuildRequires: pkgconfig(libedataserver-1.2)
BuildRequires: pkgconfig(libecal-2.0)
BuildRequires: pkgconfig(goa-1.0)
BuildRequires: gir(Adw) = 1 gir(GtkSource) = 5
%{?_enable_check:BuildRequires: desktop-file-utils /usr/bin/appstreamcli}

%description
Todo application for those who prefer simplicity.

%prep
%setup %{?_disable_snapshot:-n %_name-%version}

%build
%make_build prefix=%_prefix

%install
%makeinstall_std prefix=%_prefix
%find_lang --with-gnome --output=%name.lang %name

%check
%make -k check VERBOSE=1

%files -f %name.lang
%_bindir/%name
%_desktopdir/%rdn_name.desktop
%_datadir/dbus-1/services/%rdn_name.service
#%_datadir/glib-2.0/schemas/%rdn_name.gschema.xml
%_iconsdir/hicolor/*/apps/*.svg
%_datadir/metainfo/%rdn_name.metainfo.xml
%doc README*

%changelog
* Sat Dec 26 2026 Yuri N. Sedunov <aris@altlinux.org> 51.3.1-alt1
- 51.3.1

* Tue Dec 08 2026 Yuri N. Sedunov <aris@altlinux.org> 51.3-alt1
- 51.3

* Tue Dec 01 2026 Yuri N. Sedunov <aris@altlinux.org> 51.2.8-alt1
- 51.2.8

* Sat Nov 28 2026 Yuri N. Sedunov <aris@altlinux.org> 51.2.7-alt1
- 51.2.7

* Sat Oct 31 2026 Yuri N. Sedunov <aris@altlinux.org> 51.0-alt1
- 51.0 (ported to C)

* Tue Dec 23 2025 Yuri N. Sedunov <aris@altlinux.org> 46.2.10-alt1
- 46.2.10

* Mon Oct 13 2025 Yuri N. Sedunov <aris@altlinux.org> 46.2.9-alt1
- 46.2.9

* Fri May 16 2025 Yuri N. Sedunov <aris@altlinux.org> 46.2.8-alt1.1
- updated russian translation (ALT #54325)

* Sun Mar 16 2025 Yuri N. Sedunov <aris@altlinux.org> 46.2.8-alt1
- 46.2.8

* Sun Dec 08 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.7-alt1
- 46.2.7

* Fri Oct 11 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.6-alt1
- 46.2.6

* Sat Oct 05 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.5-alt1
- 46.2.5

* Sat Jul 20 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.4-alt1
- 46.2.4

* Thu Jun 20 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.3-alt1
- 46.2.3

* Mon May 27 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.2-alt1
- 46.2.2

* Thu May 23 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2.1-alt1
- 46.2.1

* Sun May 19 2024 Yuri N. Sedunov <aris@altlinux.org> 46.2-alt1
- 46.2

* Thu May 16 2024 Yuri N. Sedunov <aris@altlinux.org> 46.1-alt2
- updated to 46.1-12-g70e474c, fixed (ALT #50375)

* Tue May 14 2024 Yuri N. Sedunov <aris@altlinux.org> 46.1-alt1
- 46.1

* Sun May 12 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0.6-alt1
- 46.0.6

* Sun May 12 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0.5-alt1
- 46.0.5

* Wed May 08 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0.4-alt1
- 46.0.4

* Mon May 06 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0.3-alt1
- 46.0.3

* Sun May 05 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0.2-alt1
- 46.0.2

* Thu May 02 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0.1-alt1
- 46.0.1

* Thu May 02 2024 Yuri N. Sedunov <aris@altlinux.org> 46.0-alt1
- updated to 46.0-1-g0b8f689

* Tue Feb 27 2024 Yuri N. Sedunov <aris@altlinux.org> 45.1.9-alt1.1
- explicitly required typelib(GtkSource) = 5 (ALT #49507)

* Thu Feb 08 2024 Yuri N. Sedunov <aris@altlinux.org> 45.1.9-alt1
- 45.1.9

* Wed Feb 07 2024 Yuri N. Sedunov <aris@altlinux.org> 45.1.8-alt1
- 45.1.8

* Sat Jan 27 2024 Yuri N. Sedunov <aris@altlinux.org> 45.1.7-alt1
- 45.1.7

* Sat Jan 06 2024 Yuri N. Sedunov <aris@altlinux.org> 45.1.4-alt1
- 45.1.4

* Mon Jan 01 2024 Yuri N. Sedunov <aris@altlinux.org> 45.1.2-alt1
- 45.1.2

* Wed Dec 13 2023 Yuri N. Sedunov <aris@altlinux.org> 45.0.6-alt1
- updated to 45.0.6-15-gde8b47b

* Mon Nov 27 2023 Yuri N. Sedunov <aris@altlinux.org> 45.0.5-alt1
- 45.0.5

* Sun Nov 05 2023 Yuri N. Sedunov <aris@altlinux.org> 45.0.4-alt1
- updated to 45.0.4-27-g01e9d07

* Tue Oct 03 2023 Yuri N. Sedunov <aris@altlinux.org> 44.7.6-alt1
- first build for Sisyphus (44.7.6-7-ge26c812)


