%define _unpackaged_files_terminate_build 1

Name: xfce4-indicator-plugin
Version: 2.5.1
Release: alt1

Summary: Plugin to display information from applications in the Xfce panel
License: GPL-2.0-or-later
Group: Graphical desktop/XFce
VCS: https://github.com/xfce-mirror/xfce4-indicator-plugin
Url: https://docs.xfce.org/panel-plugins/xfce4-indicator-plugin

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: cmake
BuildRequires: pkgconfig(libxfce4panel-2.0)
BuildRequires: pkgconfig(libxfce4ui-2)
BuildRequires: pkgconfig(libxfconf-0)
BuildRequires: pkgconfig(ayatana-indicator3-0.4)

Requires: xfce4-panel >= 4.18

%description
A small plugin to display information from various applications
consistently in the Xfce panel as described in
Ubuntu's MessagingMenu design specification.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%find_lang %name

%check
%meson_test

%files -f %name.lang
%doc README.md AUTHORS COPYING* NEWS
%_libdir/xfce4/panel/plugins/libindicator-plugin.so
%_iconsdir/hicolor/*/apps/%name.*
%_datadir/xfce4/panel/plugins/indicator.desktop

%changelog
* Thu Dec 24 2026 Nikolay Strelkov <snk@altlinux.org> 2.5.1-alt1
- New version 2.5.1.

* Thu Jan 22 2026 Nikolay Strelkov <snk@altlinux.org> 2.5.0-alt2
- Fix FTBFS by adding libxfce4util-devel and libxfconf-devel buildreqs.

* Wed May 28 2025 Nikolay Strelkov <snk@altlinux.org> 2.5.0-alt1
- New version 2.5.0.

* Fri Jan 17 2025 Nikolay Strelkov <snk@altlinux.org> 2.4.3-alt1
- Dropped %%xfce4_drop_gitvtag macro.
- New version 2.4.3.

* Sat Nov 23 2024 Nikolay Strelkov <snk@altlinux.org> 2.4.2-alt1
- New version 2.4.2.

* Sat Oct 12 2024 Nikolay Strelkov <snk@altlinux.org> 2.4.1-alt3
- fix FTBFS by adding intltool build dependency

* Sun Nov 12 2023 Nikolay Strelkov <snk@altlinux.org> 2.4.1-alt2
- Handle review issues:
  + removed obsolete Packager tag
  + break BuildRequires to multiple lines
  + renamed patch

* Fri Feb 10 2023 Nikolay Strelkov <snk@altlinux.org> 2.4.1-alt1
- initial build for ALT Sisyphus

