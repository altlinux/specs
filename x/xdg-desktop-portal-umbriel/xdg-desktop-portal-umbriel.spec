%define _unpackaged_files_terminate_build 1
%define _stripped_files_terminate_build 1

%define _libexecdir %_prefix/libexec

%def_with check

Name: xdg-desktop-portal-umbriel
Version: 1.1.0
Release: alt1

Summary: XDG Desktop Portal for Umbriel
License: MIT
Group: Graphical desktop/Other
Url: https://github.com/noctalia-dev/xdg-desktop-portal-umbriel

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson

BuildRequires: meson
BuildRequires: cmake
BuildRequires: gcc-c++
BuildRequires: pkgconfig(sdbus-c++)
BuildRequires: pkgconfig(libpipewire-0.3)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(gbm)
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(tomlplusplus)
BuildRequires: pkgconfig(nlohmann_json)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(epoxy)
BuildRequires: pkgconfig(stb)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(wayland-server)
BuildRequires: /usr/bin/dbus-run-session
BuildRequires: pkgconfig(libei-1.0)

%description
An xdg-desktop-portal backend for the Umbriel compositor.

%prep
%setup

%build
%meson \
       -Dpicker=true \
%if_with check
       -Dtests=true
%else
       -Dtests=false
%endif
%meson_build

%install
%meson_install

%check
%meson_test

%files
%doc LICENSE README.md
%_bindir/umbriel-global-shortcuts-editor
%_userunitdir/xdg-desktop-portal-umbriel.service
%_libexecdir/umbriel-share-picker
%_libexecdir/xdg-desktop-portal-umbriel
%_datadir/dbus-1/services/org.freedesktop.impl.portal.desktop.umbriel.service
%_datadir/xdg-desktop-portal-umbriel/assets/fonts/noctalia-tabler.ttf
%_datadir/xdg-desktop-portal-umbriel/assets/fonts/tabler-icons-license.txt
%_datadir/xdg-desktop-portal-umbriel/assets/fonts/tabler.json
%_datadir/xdg-desktop-portal/portals/umbriel.portal
%_datadir/xdg-desktop-portal/umbriel-portals.conf

%changelog
* Wed Dec 16 2026 Nikolay Strelkov <snk@altlinux.org> 1.1.0-alt1
- New version 1.1.0.

* Sun Dec 13 2026 Nikolay Strelkov <snk@altlinux.org> 1.0.0-alt1
- Initial build for Sisyphus
