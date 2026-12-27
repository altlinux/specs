%define _unpackaged_files_terminate_build 1

Name: hub-ruler
Version: 0.8
Release: alt1

Summary: Tools for working with infra
License: GPL-3.0-or-later
Group: Other
Url: https://altlinux.space/alt-hub/ruler
VCS: https://altlinux.space/alt-hub/ruler.git

Source: %name-%version.tar

Requires: flatpak
Requires: ostree
Requires: skopeo

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: vala
BuildRequires: vala-tools
BuildRequires: pkgconfig(flatpak)
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(appstream)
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
* Sat Dec 26 2026 Vladimir Romanov <rirusha@altlinux.org> 0.8-alt1
- New version: 0.8.
- Fixed review rules.

* Tue Dec 22 2026 Vladimir Romanov <rirusha@altlinux.org> 0.7-alt1
- New version: 0.7.
- Added `review` command.

* Sun Dec 13 2026 Vladimir Romanov <rirusha@altlinux.org> 0.6-alt1
- New version: 0.6.

* Wed Dec 09 2026 Vladimir Romanov <rirusha@altlinux.org> 0.5-alt1
- New version: 0.5.
- Added sign command.
- Added signing to make-eol command.

* Wed Dec 09 2026 Vladimir Romanov <rirusha@altlinux.org> 0.4-alt1
- New version: 0.4.
- Fixed eol detection.

* Tue Dec 08 2026 Vladimir Romanov <rirusha@altlinux.org> 0.3-alt1
- New version: 0.3.

* Thu Dec 03 2026 Vladimir Romanov <rirusha@altlinux.org> 0.2-alt1
- New version: 0.2.
- Moved infra commands from hub-tools.

* Sun Nov 29 2026 Vladimir Romanov <rirusha@altlinux.org> 0.1-alt1
- Initial build.
