%define _pluginsdir %_libdir/tuner/plugins
%define xdg_name ru.ximperlinux.tuner.Apps

Name: tuner-apps
Version: 0.1.0
Release: alt1
License: GPL-3.0-or-later

Summary: Application settings

Group: Graphical desktop/Other

Url: https://gitlab.eterfund.ru/ximperlinux/tuner-apps
Vcs: https://gitlab.eterfund.ru/ximperlinux/tuner-apps.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson >= 1.0
BuildRequires: vala

BuildRequires: blueprint-compiler
BuildRequires: gettext-tools

BuildRequires: pkgconfig(tuner-1)
BuildRequires: gir(Tuner)

BuildRequires: pkgconfig(libadwaita-1)
BuildRequires: pkgconfig(gio-unix-2.0)

Requires: tuner

%description
Plugin for Tuner that shows installed applications and their details,
configures default applications for files and links, and manages startup
applications.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang %name

%files -f %name.lang
%_pluginsdir/libapps.so
%_pluginsdir/apps.plugin
%_datadir/metainfo/%xdg_name.metainfo.xml

%changelog
* Thu Dec 10 2026 Kirill Unitsaev <fiersik@altlinux.org> 0.1.0-alt1
- Initial build
