%define _unpackaged_files_terminate_build 1

Name: hub-tools
Version: 0.3
Release: alt1

Summary: ALT Hub tools
License: GPL-3.0-or-later
Group: Other
Url: https://altlinux.space/alt-hub/hub-tools
VCS: https://altlinux.space/alt-hub/hub-tools.git

Source: %name-%version.tar

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: vala
BuildRequires: vala-tools
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libserialize-7)
BuildRequires: pkgconfig(yaml-0.1)
BuildRequires: pkgconfig(flatpak)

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
%_bindir/hub
%_bindir/develizer

%changelog
* Tue Dec 01 2026 Vladimir Romanov <rirusha@altlinux.org> 0.3-alt1
- New version: 0.3.
- Improved bullding from sources.

* Sun Nov 29 2026 Vladimir Romanov <rirusha@altlinux.org> 0.2-alt1
- Initial build.
