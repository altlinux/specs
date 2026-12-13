%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%define appname io.elementary.bluetooth

Name: elementary-bluetooth-daemon
Version: 8.0.0
Release: alt1

Summary: Bluetooth daemon for Pantheon
License: GPL-3.0-or-later
Group: Graphical desktop/Other
Url: https://github.com/elementary/bluetooth-daemon

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires(pre): rpm-macros-cmake
BuildRequires(pre): rpm-build-vala

BuildRequires: meson
BuildRequires: cmake
BuildRequires: vala-tools
BuildRequires: pkgconfig(granite-7)
BuildRequires: pkgconfig(systemd)

%description
Provides bluetooth transfer services for Pantheon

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
%_userunitdir/%{appname}.service
%_bindir/%appname
%_desktopdir/%{appname}.desktop
%_iconsdir/hicolor/*/apps/%{appname}.svg
%_datadir/glib-2.0/schemas/%{appname}.gschema.xml
%_datadir/metainfo/%{appname}.metainfo.xml
%exclude %_datadir/locale/zh_HANS/LC_MESSAGES/io.elementary.bluetooth.mo
%exclude %_datadir/locale/zh_HANT/LC_MESSAGES/io.elementary.bluetooth.mo

%changelog
* Sun Dec 13 2026 Nikolay Strelkov <snk@altlinux.org> 8.0.0-alt1
- New version 8.0.0.

* Sat Sep 20 2025 Nikolay Strelkov <snk@altlinux.org> 1.1.0-alt1
- Initial build for Sisyphus
