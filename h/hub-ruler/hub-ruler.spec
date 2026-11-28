%define _unpackaged_files_terminate_build 1

Name: hub-ruler
Version: 0.1
Release: alt1

Summary: Tools for working with infra
License: GPL-3.0-or-later
Group: Other
Url: https://altlinux.space/alt-hub/ruler
VCS: https://altlinux.space/alt-hub/ruler.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: vala
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(libserialize-7)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: dbus

%description
%summary.

%prep
%setup

%build
%meson
%meson_build

%install
%meson_install

%files
%_bindir/ruler

%changelog
* Sun Nov 29 2026 Vladimir Romanov <rirusha@altlinux.org> 0.1-alt1
- Initial build.
