%define _pluginsdir %_libdir/tuner/plugins
%define xdg_name ru.ximperlinux.tuner.Bluetooth

Name: tuner-bluetooth
Version: 0.1.1
Release: alt1
License: GPL-3.0-or-later

Summary: Bluetooth settings

Group: Graphical desktop/Other

Url: https://gitlab.eterfund.ru/ximperlinux/tuner-bluetooth
Vcs: https://gitlab.eterfund.ru/ximperlinux/tuner-bluetooth.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: vala

BuildRequires: blueprint-compiler

BuildRequires: pkgconfig(tuner-1)
BuildRequires: gir(Tuner)

BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(gee-0.8)

Requires: tuner
Requires: bluez

%description
Plugin for Tuner that adds Bluetooth settings and file sending.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang %name

%files -f %name.lang
%_pluginsdir/libbluetooth.so
%_pluginsdir/bluetooth.plugin
%_datadir/metainfo/%xdg_name.metainfo.xml

%changelog
* Sun Nov 08 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.1-alt1
- Display Bluetooth device names as plain text
- Finish PIN display and resume discovery when pairing completes
- Skip page refreshes for signal strength changes
- Preserve rfkill open errors and show general failures as toast notifications

* Thu Oct 08 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.0-alt1
- Initial build
