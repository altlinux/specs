%define _pluginsdir %_libdir/tuner/plugins
%define xdg_name ru.ximperlinux.tuner.Goa

Name: tuner-goa
Version: 0.1.0
Release: alt1
License: GPL-3.0-or-later

Summary: Online account settings

Group: Graphical desktop/Other

Url: https://gitlab.eterfund.ru/ximperlinux/tuner-goa
Vcs: https://gitlab.eterfund.ru/ximperlinux/tuner-goa.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: vala

BuildRequires: blueprint-compiler

BuildRequires: pkgconfig(tuner-1)
BuildRequires: gir(Tuner)

BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(goa-1.0)
BuildRequires: pkgconfig(goa-backend-1.0)

Requires: tuner
Requires: gnome-online-accounts
Requires: gcr

%description
Plugin for Tuner that adds online account settings
through GNOME Online Accounts.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang %name

%files -f %name.lang
%doc LICENSE
%_pluginsdir/libgoa.so
%_pluginsdir/goa.plugin
%_datadir/metainfo/%xdg_name.metainfo.xml

%changelog
* Sun Nov 01 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.0-alt1
- Initial build
