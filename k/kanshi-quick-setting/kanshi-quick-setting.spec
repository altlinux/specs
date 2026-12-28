Name: kanshi-quick-setting
Version: 0.1.0
Release: alt1

Summary: Kanshi display layout quick setting plugin for Phosh
License: GPL-3.0-or-later
Group: System/Kernel and hardware

Url: https://altlinux.space/arbars/kanshi-quick-setting
Vcs: https://altlinux.space/arbars/kanshi-quick-setting
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: pkgconfig(gobject-2.0) >= 2.76
BuildRequires: pkgconfig(gio-2.0) >= 2.76
BuildRequires: pkgconfig(gtk+-3.0) >= 3.22
BuildRequires: pkgconfig(gtk4) >= 4.12
BuildRequires: pkgconfig(libadwaita-1) >= 1.5
BuildRequires: libphosh-devel
BuildRequires: libjson-glib-devel
BuildRequires: gettext
Requires: kanshi

%description
kanshi display layout quick setting plugin

Quick setting toggle plus a preferences page (per output resolution
and orientation, primary output selection and arrangement) that
generates a kanshi profile and applies it via kanshictl/SIGHUP.
Displays are enumerated via wlr-randr --json.


%prep
%setup

%build
%meson
%meson_build

%install
%meson_install
%find_lang --with-gnome %name

%files -f %name.lang
%_libdir/phosh/plugins/libphosh-plugin-%name.so
%_libdir/phosh/plugins/%name.plugin
%_libdir/phosh/plugins/prefs/libphosh-plugin-prefs-%name.so
%_datadir/glib-2.0/schemas/mobi.phosh.plugins.kanshi-quick-setting.gschema.xml

%changelog
* Thu Nov 26 2026 Artyom Bystrov <arbars@altlinux.org> 0.1.0-alt1
- Initial build
