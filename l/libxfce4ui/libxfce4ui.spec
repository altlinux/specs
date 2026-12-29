%def_enable introspection
%def_enable vala
%def_enable libgtop

%if_disabled libgtop
%def_disable epoxy
%def_disable gudev
%else
%def_enable epoxy
%def_enable gudev
%endif

%def_enable docs

%define gtk3_ui_sover 0
%define gtk3_kbd_sover 0

Name: libxfce4ui
Version: 4.21.12
Release: alt1

Summary: Various GTK widgets for Xfce
Summary (ru_RU.UTF-8): Набор виджетов GTK для Xfce
License: LGPLv2+
Group: Graphical desktop/XFce
Url: https://docs.xfce.org/xfce/libxfce4ui/start

Packager: Xfce Team <xfce@packages.altlinux.org>

Vcs: https://gitlab.xfce.org/xfce/libxfce4ui.git
Source: %name-%version.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-build-xfce4 xfce4-dev-tools
BuildRequires(pre): meson rpm-macros-meson >= 1.3.1-alt1
BuildRequires: libxfce4util-devel >= 4.20.0-alt1 libxfconf-devel >= 4.20.0
BuildRequires: libX11-devel libXi-devel libICE-devel libSM-devel
BuildRequires: libxkbcommon-devel
BuildRequires: libgtk+3-devel
BuildRequires: libwayland-client-devel wayland-devel wayland-protocols
%{?_enable_libgtop:BuildRequires: libgtop-devel}
%{?_enable_gudev:BuildRequires: libgudev-devel}
%{?_enable_epoxy:BuildRequires: libepoxy-devel}
%{?_enable_introspection:BuildRequires: gobject-introspection-devel libgtk+3-gir-devel libxfce4util-gir-devel}
%{?_enable_vala:BuildRequires: vala-tools libxfce4util-vala}
%{?_enable_docs:BuildRequires: gtk-doc}

Requires: %name-common = %version-%release

%define libxfce4kbd_name_gtk3 libxfce4kbd-private-3
%define libxfce4ui_name_gtk3 %name-2

%define _unpackaged_files_terminate_build 1

%description
Various GTK widgets for Xfce.

%description -l ru_RU.UTF-8
Набор виджетов GTK для Xfce.

%if_enabled docs
%package devel-doc
Summary: Development documentation for %name
Group: Development/Documentation
BuildArch: noarch
Conflicts: %name-devel < %version-%release

%description devel-doc
This package contains development documentation for %name.
%endif

%package common
Summary: Common files for %name
Group: Graphical desktop/XFce
BuildArch: noarch
Requires: xfce4-common

%description common
This package contains the common files for %name.

%package gtk3
Summary: Various GTK+3 widgets for Xfce
Group: Graphical desktop/XFce
Requires: %name-common = %version-%release

%description gtk3
Various GTK+3 widgets for Xfce.

%package gtk3-devel
Summary: Development files for %name (GTK+3)
Group: Development/C
Requires: %name-gtk3 = %version-%release

%description gtk3-devel
Development files for the %name library (GTK+3 variant).

%if_enabled introspection
%package gtk3-gir
Summary: GObject introspection data for %name-gtk3
Group: System/Libraries
Requires: %name-gtk3 = %EVR

%description gtk3-gir
GObject introspection data for %name-gtk3.

%package gtk3-gir-devel
Summary: GObject introspection devel data for %name-gtk3
Group: System/Libraries
BuildArch: noarch
Requires: %name-gtk3-gir = %EVR
Requires: %name-gtk3-devel = %EVR

%description gtk3-gir-devel
GObject introspection devel data for %name-gtk3.
%endif

%if_enabled vala
%package gtk3-vala
Summary: Vala bindings for %name-gtk3
Group: System/Libraries
Requires: %name-gtk3-devel = %EVR
BuildArch: noarch

%description gtk3-vala
Vala bindings for %name-gtk3.
%endif

%package -n xfce4-about
Summary: Xfce4 'About' dialog
Group: Graphical desktop/XFce
# Due to xfce4-about
Conflicts: xfce-utils < 4.8.3-alt3

%description -n xfce4-about
This package contains the 'About Xfce' dialog.

%package utils
Summary: Utility files for %name
Group: Graphical desktop/XFce

%description utils
This package conteins Xfce utilities for %name.

%prep
%setup
%patch -p1

%build
%meson \
	-Dx11=enabled \
	-Dwayland=enabled \
	%{subst_enable_meson_feature libgtop libgtop} \
	%{subst_enable_meson_feature gudev gudev} \
	%{subst_enable_meson_feature epoxy epoxy} \
	%{subst_enable_meson_bool introspection introspection} \
	%{subst_enable_meson_feature vala vala} \
	%{subst_enable_meson_bool docs gtk-doc}

%meson_build -v

%install
%meson_install
%find_lang %name

%check
%meson_test

%if_enabled docs
%files devel-doc
%doc %_datadir/gtk-doc/html/%name
%endif

%files common -f %name.lang
%doc README.md NEWS AUTHORS
%_iconsdir/hicolor/*/apps/*
%_pixmapsdir/%name/
%config(noreplace) %_sysconfdir/xdg/xfce4/xfconf/xfce-perchannel-xml/*.xml

%files gtk3
%_libdir/%libxfce4kbd_name_gtk3.so.%gtk3_kbd_sover
%_libdir/%libxfce4kbd_name_gtk3.so.%gtk3_kbd_sover.*
%_libdir/%libxfce4ui_name_gtk3.so.%gtk3_ui_sover
%_libdir/%libxfce4ui_name_gtk3.so.%gtk3_ui_sover.*

%files gtk3-devel
%_includedir/xfce4/%libxfce4kbd_name_gtk3
%_includedir/xfce4/%libxfce4ui_name_gtk3
%_pkgconfigdir/%libxfce4kbd_name_gtk3.pc
%_pkgconfigdir/%libxfce4ui_name_gtk3.pc
%_libdir/%libxfce4kbd_name_gtk3.so
%_libdir/%libxfce4ui_name_gtk3.so

%if_enabled introspection
%files gtk3-gir
%_libdir/girepository-1.0/*.typelib

%files gtk3-gir-devel
%_datadir/gir-1.0/*.gir
%endif

%if_enabled vala
%files gtk3-vala
%_datadir/vala/vapi/%name-*
%endif

%files -n xfce4-about
%_bindir/xfce4-about
%_desktopdir/xfce4-about.desktop

%files utils
%_bindir/xfce-desktop-item-edit
%_bindir/xfce-open

%changelog
* Tue Dec 29 2026 Mikhail Efremov <sem@altlinux.org> 4.21.12-alt1
- Updated to 4.21.12.

* Thu Dec 17 2026 Mikhail Efremov <sem@altlinux.org> 4.21.11-alt1
- Updated to 4.21.11.

* Mon Nov 30 2026 Mikhail Efremov <sem@altlinux.org> 4.21.10-alt1
- Check soname during build.
- Updated to 4.21.10.

* Mon Jul 13 2026 Mikhail Efremov <sem@altlinux.org> 4.21.9-alt1
- Updated to 4.21.9 (closes: #59486).

* Mon Jun 08 2026 Mikhail Efremov <sem@altlinux.org> 4.21.8-alt1
- Updated to 4.21.8.

* Tue Mar 10 2026 Mikhail Efremov <sem@altlinux.org> 4.21.7-alt1
- Returned devel-doc subpackage.
- Updated to 4.21.7.

* Mon Jan 12 2026 Mikhail Efremov <sem@altlinux.org> 4.21.3-alt1
- Renamed build options to match meson options.
- Added utils subpackage.
- Switched to meson build.
- Dropped shortcut for xfce4-popup-menu.
- Updated to 4.21.3.

* Thu Aug 14 2025 Mikhail Efremov <sem@altlinux.org> 4.20.2-alt1
- Updated to 4.20.2.

* Thu Aug 07 2025 Anton Midyukov <antohami@altlinux.org> 4.20.1-alt2
- NMU: Disable gladeui2 (closes: #55535).

* Mon Mar 24 2025 Mikhail Efremov <sem@altlinux.org> 4.20.1-alt1
- Updated to 4.20.1.

* Wed Jan 22 2025 Mikhail Efremov <sem@altlinux.org> 4.20.0-alt2
- Enabled libgtop support (closes: #46132).

* Mon Dec 16 2024 Mikhail Efremov <sem@altlinux.org> 4.20.0-alt1
- Updated to 4.20.0.

* Mon Dec 02 2024 Mikhail Efremov <sem@altlinux.org> 4.19.7-alt1
- Updated to 4.19.7.

* Fri Oct 25 2024 Mikhail Efremov <sem@altlinux.org> 4.19.6-alt1
- Updated to 4.19.6.

* Wed Jun 19 2024 Mikhail Efremov <sem@altlinux.org> 4.19.5-alt2
- Fixed screensaver lock.

* Tue May 28 2024 Mikhail Efremov <sem@altlinux.org> 4.19.5-alt1
- Dropped html documentation.
- Updated to 4.19.5.

* Fri Mar 08 2024 Mikhail Efremov <sem@altlinux.org> 4.18.6-alt1
- Updated to 4.18.6.

* Mon Feb 05 2024 Mikhail Efremov <sem@altlinux.org> 4.18.5-alt1
- Updated to 4.18.5.

* Tue May 23 2023 Mikhail Efremov <sem@altlinux.org> 4.18.4-alt1
- Keep xflock4 as last fallback.
- Updated to 4.18.4.

* Wed Mar 29 2023 Mikhail Efremov <sem@altlinux.org> 4.18.3-alt1
- Updated to 4.18.3.

* Thu Feb 09 2023 Mikhail Efremov <sem@altlinux.org> 4.18.2-alt1
- Updated to 4.18.2.

* Fri Jan 06 2023 Mikhail Efremov <sem@altlinux.org> 4.18.1-alt1
- Updated to 4.18.1.

* Thu Dec 15 2022 Mikhail Efremov <sem@altlinux.org> 4.18.0-alt1
- Updated Url tag.
- Updated to 4.18.0.

* Wed Nov 30 2022 Mikhail Efremov <sem@altlinux.org> 4.17.9-alt1
- Updated to 4.17.9.

* Tue Nov 01 2022 Mikhail Efremov <sem@altlinux.org> 4.17.8-alt1
- Updated to 4.17.8.

* Tue Sep 06 2022 Mikhail Efremov <sem@altlinux.org> 4.17.7-alt1
- Updated to 4.17.7.

* Fri Apr 01 2022 Mikhail Efremov <sem@altlinux.org> 4.17.6-alt1
- Updated to 4.17.6.

* Wed Mar 16 2022 Mikhail Efremov <sem@altlinux.org> 4.17.5-alt1
- Updated to 4.17.5.

* Tue Feb 22 2022 Mikhail Efremov <sem@altlinux.org> 4.17.4-alt1
- Updated to 4.17.4.

* Wed Jan 12 2022 Mikhail Efremov <sem@altlinux.org> 4.17.3-alt2
- Disabled libgtop support.

* Mon Dec 27 2021 Mikhail Efremov <sem@altlinux.org> 4.17.3-alt1
- Updated to 4.17.3.

* Fri Dec 10 2021 Mikhail Efremov <sem@altlinux.org> 4.17.2-alt1
- Updated to 4.17.2.

* Mon Sep 06 2021 Mikhail Efremov <sem@altlinux.org> 4.17.1-alt1
- Updated to 4.17.1.

* Thu Jul 22 2021 Mikhail Efremov <sem@altlinux.org> 4.17.0-alt1
- Updated to 4.17.0.

* Wed Dec 23 2020 Mikhail Efremov <sem@altlinux.org> 4.16.0-alt1
- Updated to 4.16.0.

* Thu Dec 17 2020 Mikhail Efremov <sem@altlinux.org> 4.15.8-alt1
- Updated to 4.15.8.

* Wed Dec 16 2020 Mikhail Efremov <sem@altlinux.org> 4.15.7-alt1
- Added libxfce4util-vala to BR for vala bindings.
- Enabled libgudev support.
- Required libxfce4util-devel >= 4.15.6-alt1.
- Updated to 4.15.7.

* Thu Nov 19 2020 Mikhail Efremov <sem@altlinux.org> 4.15.5-alt1
- Enabled libepoxy support.
- Updated to 4.15.5.

* Tue Nov 03 2020 Mikhail Efremov <sem@altlinux.org> 4.15.4-alt1
- Enabled libgtop support.
- Enabled tests.
- common: Require xfce4-common.
- Updated to 4.15.4.

* Wed Sep 02 2020 Mikhail Efremov <sem@altlinux.org> 4.15.3-alt1
- Fixed gtk3-gir requires.
- Enabled libgladeui2.0 support.
- Dropped GTK+2 support.
- Added Vcs tag.
- Don't use rpm-build-licenses.
- Updated to 4.15.3.

* Mon Aug 12 2019 Mikhail Efremov <sem@altlinux.org> 4.14.1-alt1
- Updated to 4.14.1.

* Mon Jul 29 2019 Mikhail Efremov <sem@altlinux.org> 4.13.7-alt1
- Updated to 4.13.7.

* Fri Jul 05 2019 Mikhail Efremov <sem@altlinux.org> 4.13.6-alt2
- Enable vala support.
- Enable GObject introspection support.

* Mon Jul 01 2019 Mikhail Efremov <sem@altlinux.org> 4.13.6-alt1
- Updated to 4.13.6.

* Sat May 18 2019 Mikhail Efremov <sem@altlinux.org> 4.13.5-alt1
- Updated to 4.13.5.

* Mon Aug 06 2018 Mikhail Efremov <sem@altlinux.org> 4.13.4-alt1
- Make devel-doc subpackage noarch.
- Use _unpackaged_files_terminate_build.
- Updated url.
- Enabled debug (minimum level).
- Updated to 4.13.4.

* Mon Mar 16 2015 Mikhail Efremov <sem@altlinux.org> 4.12.1-alt1
- Updated to 4.12.1.

* Thu Mar 12 2015 Mikhail Efremov <sem@altlinux.org> 4.12.0-alt2
- Package GTK+3 variant of the libraries.
- Move libgladeui stuff to the libxfce4ui-devel subpackage.
- Move xfce4-about to the separate subpackage.

* Thu Mar 05 2015 Mikhail Efremov <sem@altlinux.org> 4.12.0-alt1
- Updated to 4.12.0.

* Thu Feb 19 2015 Mikhail Efremov <sem@altlinux.org> 4.11.2-alt1
- Updated to 4.11.2.

* Mon Feb 24 2014 Mikhail Efremov <sem@altlinux.org> 4.11.1-alt1
- Fix Xfce name (XFce,XFCE -> Xfce).
- Updated to 4.11.1.

* Mon Sep 23 2013 Mikhail Efremov <sem@altlinux.org> 4.11.0-alt1
- Updated to 4.11.0.

* Mon May 06 2013 Mikhail Efremov <sem@altlinux.org> 4.10.0-alt3.git20130505
- Upstream git snapshot.

* Tue Dec 04 2012 Mikhail Efremov <sem@altlinux.org> 4.10.0-alt2
- Rebuild against libgladeui-1.so.11.

* Sun Apr 29 2012 Mikhail Efremov <sem@altlinux.org> 4.10.0-alt1
- Updated to 4.10.0.

* Tue Apr 17 2012 Mikhail Efremov <sem@altlinux.org> 4.9.2-alt1
- Updated to 4.9.2.

* Fri Apr 06 2012 Mikhail Efremov <sem@altlinux.org> 4.9.1-alt1
- Updated to 4.9.1.

* Tue Jan 10 2012 Mikhail Efremov <sem@altlinux.org> 4.9.0-alt2
- Add conflict with xfce-utils < 4.8.3-alt3.

* Tue Jan 10 2012 Mikhail Efremov <sem@altlinux.org> 4.9.0-alt1
- Updated to 4.9.0.

* Thu Dec 29 2011 Mikhail Efremov <sem@altlinux.org> 4.8.1-alt1
- Don't build static libraries.
- Use maintainer mode.
- Updated to 4.8.1.

* Tue Nov 08 2011 Mikhail Efremov <sem@altlinux.org> 4.8.0-alt4
- Replace <Primary> shortcut with <Control>.

* Mon Aug 29 2011 Mikhail Efremov <sem@altlinux.org> 4.8.0-alt3
- Updated Russian translation.

* Wed Jan 19 2011 Mikhail Efremov <sem@altlinux.org> 4.8.0-alt2
- Own xfce4-keyboard-shortcuts.xml file.
- Fix group.
- Fix license.
- Added keyboard-shortcuts patch from FC.

* Mon Jan 17 2011 Mikhail Efremov <sem@altlinux.org> 4.8.0-alt1
- Updated to 4.8.0.
- Spec cleanup.

* Sun May 16 2010 Denis Koryavov <dkoryavov@altlinux.org> 4.7.2-alt1
- First build for sisyphus. Spec based on libxfcegui4 spec file.

