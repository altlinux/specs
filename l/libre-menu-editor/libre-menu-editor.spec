%def_disable snapshot

%define _name libre-menu-editor
%define ver_major 1.11
%define rdn_name page.codeberg.libre_menu_editor.LibreMenuEditor

Name: %_name
Version: %ver_major.0
Release: alt1

Summary: Menu editor
License: GPL-3.0-or-later
Group: Graphical desktop/GNOME
Url: https://codeberg.org/libre-menu-editor/libre-menu-editor
Epoch: 1

Vcs: https://codeberg.org/libre-menu-editor/libre-menu-editor.git

BuildArch: noarch

%if_disabled snapshot
#Source: %url/archive/v%version/%name-%version.tar.gz
Source: %url/archive/v%version.tar.gz
%else
Source: %name-%version.tar
%endif

%add_python3_path %_datadir/%_name

Requires: python3-module-pygobject3
Requires: typelib(Adw) = 1
Requires: xdg-utils

BuildRequires(pre): rpm-build-python3 rpm-build-gir /usr/bin/magick

%description
Menu editor for GNOME.

%prep
%setup -n %name%{?_enable_snapshot:-%version}

%install
%makeinstall_std
%find_lang %name

%files -f %name.lang
%attr(0755,root,root) %_bindir/%name
%_datadir/%name/
%_desktopdir/%rdn_name.desktop
%_datadir/icons/hicolor/*/apps/*
%_datadir/metainfo/%rdn_name.appdata.xml
%doc readme.*

%changelog
* Sun Dec 27 2026 Yuri N. Sedunov <aris@altlinux.org> 1:1.11.0-alt1
- 1.11.0

* Fri Aug 28 2026 Yuri N. Sedunov <aris@altlinux.org> 1:1.10.5-alt1
- 1.10.5

* Tue Jan 20 2026 Yuri N. Sedunov <aris@altlinux.org> 1:1.10.2-alt1
- 1.10.2

* Tue Nov 11 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.10.1-alt1
- 1.10.1

* Tue Oct 28 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.10.0-alt1
- 1.10.0

* Mon Sep 08 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.9.4-alt1
- 1.9.4

* Wed Jun 18 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.9.3-alt1
- 1.9.3

* Sun May 11 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.9.2-alt1
- 1.9.2

* Thu Jan 30 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.9.1-alt1
- 1.9.1

* Thu Jan 23 2025 Yuri N. Sedunov <aris@altlinux.org> 1:1.9.0-alt1
- 1.9.0

* Wed Dec 11 2024 Yuri N. Sedunov <aris@altlinux.org> 1:1.8.2-alt1
- 1.8.2

* Fri Dec 06 2024 Yuri N. Sedunov <aris@altlinux.org> 1:1.8.1-alt1
- 1.8.1

* Thu Nov 28 2024 Yuri N. Sedunov <aris@altlinux.org> 1:1.8.0-alt1
- 1.8.0

* Thu Oct 03 2024 Yuri N. Sedunov <aris@altlinux.org> 1:1.7.2-alt1
- 1.7.2

* Thu Jun 27 2024 Yuri N. Sedunov <aris@altlinux.org> 2024.05.10-alt1
- first build for Sisyphus (2024-05-10)
