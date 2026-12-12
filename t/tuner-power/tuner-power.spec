%define _pluginsdir %_libdir/tuner/plugins
%define xdg_name ru.ximperlinux.tuner.Power

Name: tuner-power
Version: 0.1.1
Release: alt1
License: GPL-3.0-or-later

Summary: Power and battery settings

Group: Graphical desktop/Other

Url: https://gitlab.eterfund.ru/ximperlinux/tuner-power
Vcs: https://gitlab.eterfund.ru/ximperlinux/tuner-power.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: vala

BuildRequires: blueprint-compiler

BuildRequires: pkgconfig(tuner-1)
BuildRequires: gir(Tuner)

BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(gio-unix-2.0)

Requires: tuner
Requires: upower
Requires: power-profiles-daemon

%description
Plugin for Tuner that adds power profile and battery charging settings,
battery levels for connected devices, charge history and battery health
information.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang %name

%files -f %name.lang
%_pluginsdir/libpower.so
%_pluginsdir/power.plugin
%_datadir/metainfo/%xdg_name.metainfo.xml

%changelog
* Thu Nov 12 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.1-alt1
- Add a live battery power graph below the charge level
- Read power from sysfs with a UPower fallback

* Mon Nov 09 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.0-alt1
- Initial build
