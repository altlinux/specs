%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%define appname io.elementary.settings.display

Name: switchboard-plug-display
Version: 9.0.0
Release: alt1

Summary: Switchboard Displays Plug
License: GPL-3.0-or-later
Group: Graphical desktop/Other
Url: https://github.com/elementary/settings-display

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-build-vala

BuildRequires: meson
BuildRequires: cmake
BuildRequires: vala-tools
BuildRequires: pkgconfig(switchboard-3)
BuildRequires: pkgconfig(pantheon-wayland-1)

%description
Settings plugin for display settings.
This plug can be used to change display settings like orientation and
resolution.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%find_lang %appname

%check
%meson_test

%files -f %{appname}.lang
%doc COPYING README.md
%_libdir/switchboard-3/hardware/libdisplay.so
%_datadir/metainfo/io.elementary.settings.display.metainfo.xml
%_datadir/glib-2.0/schemas/io.elementary.settings.display.gschema.xml

%changelog
* Sat Dec 26 2026 Nikolay Strelkov <snk@altlinux.org> 9.0.0-alt1
- New version 9.0.0.

* Sun Aug 16 2026 Nikolay Strelkov <snk@altlinux.org> 8.0.3-alt1
- New version 8.0.3.

* Sun Sep 21 2025 Nikolay Strelkov <snk@altlinux.org> 8.0.2-alt1
- Initial build for Sisyphus
