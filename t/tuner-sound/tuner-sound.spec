%define _pluginsdir %_libdir/tuner/plugins
%define xdg_name ru.ximperlinux.tuner.Sound

Name: tuner-sound
Version: 0.1.1
Release: alt1
License: GPL-3.0-or-later

Summary: Sound settings

Group: Graphical desktop/Other

Url: https://gitlab.eterfund.ru/ximperlinux/tuner-sound
Vcs: https://gitlab.eterfund.ru/ximperlinux/tuner-sound.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson >= 1.0
BuildRequires: vala

BuildRequires: blueprint-compiler

BuildRequires: pkgconfig(tuner-1)
BuildRequires: gir(Tuner)

BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(libpulse)
BuildRequires: pkgconfig(libpulse-mainloop-glib)
BuildRequires: pkgconfig(gsound)

Requires: tuner

%description
Plugin for Tuner that adds sound settings,
application volume controls and speaker testing.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang %name

%files -f %name.lang
%_pluginsdir/libsound.so
%_pluginsdir/sound.plugin
%_datadir/metainfo/%xdg_name.metainfo.xml

%changelog
* Sun Nov 08 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.1-alt1
- Run level monitors only while visible and cancel pending streams on close
- Reconnect after audio server restarts
- Preserve dropdown items during volume updates and mark the selected device and profile
- Highlight the playing channel in the speaker test
- Include plugin strings in translation updates
- Recreate failed level streams when devices return with the same name

* Thu Oct 22 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.0-alt1
- Initial build
