%define _unpackaged_files_terminate_build 1
%define oname io.github.tanaybhomia.Whisp

Name: whisp
Version: 1.8.0
Release: alt1

Summary: Spatial canvas for capturing fleeting thoughts
License: GPL-3.0-or-later
Group: Editors

Url: https://tanaybhomia.github.io/Whisp
Vcs: https://github.com/tanaybhomia/Whisp

BuildArch: noarch
AutoProv: nopython3

Source: %name-%version.tar

%add_python3_path %_datadir/%name/%name

Requires: pytesseract
Requires: python3-module-pillow

BuildRequires(pre): rpm-macros-meson rpm-build-python3 rpm-build-gir
BuildRequires: meson pkgconfig(gtk4) pkgconfig(libadwaita-1) typelib(Adw)

%description
Whisp is a fast note-taking application built for the GNOME desktop environment.
It replaces traditional file hierarchies with a spatial, swipeable canvas.
Inspired by the "anti-note" philosophy, it acts as a quick desktop scratchpad with
Markdown editing, built natively with GTK4 and Libadwaita.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%find_lang --all-name %name

%files -f %name.lang
%doc *.md
%_bindir/%name
%_desktopdir/%oname.desktop
%_iconsdir/hicolor/*/apps/*.svg
%_datadir/metainfo/%oname.*
%_datadir/%name
%_datadir/dbus-1/services/*.service
%_datadir/gnome-shell/search-providers/%oname-search-provider.ini

%changelog
* Fri Dec 04 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.8.0-alt1
- 1.7.0 -> 1.8.0

* Sun Nov 15 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.7.0-alt1
- 1.6.1 -> 1.7.0
- changed summary and description

* Wed Oct 07 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.6.1-alt1
- 1.6.0 -> 1.6.1

* Mon Oct 05 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.6.0-alt1
- 1.5.0 -> 1.6.0

* Sat Sep 12 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.5.0-alt1
- 1.4.1 -> 1.5.0

* Fri Aug 21 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.1-alt1
- 1.4.0 -> 1.4.1

* Sat Aug 08 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.4.0-alt1
- 1.3.8 -> 1.4.0
- added dependencies for OCR functions

* Mon Jul 20 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.3.8-alt1
- 1.3.7 -> 1.3.8

* Sun Jul 12 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.3.7-alt1
- 1.3.6 -> 1.3.7

* Tue Jun 30 2026 Aleksandr Shamaraev <shad@altlinux.org> 1.3.6-alt1
- Initial build for ALT Linux.

