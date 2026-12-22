# If you want to suggest changes, please send PR on
# https://altlinux.space/alt-hub/hub-tools to altlinux branch

%define _unpackaged_files_terminate_build 1

Name: hub-tools
Version: 0.7
Release: alt1

Summary: Tools for building Flatpak applications, runtimes, etc
License: GPL-3.0-or-later
Group: Other
URL: https://altlinux.space/alt-hub/hub-tools
VCS: https://altlinux.space/alt-hub/hub-tools.git

Source: %name-%version.tar

Requires: hasher
Requires: gear
Requires: apt-repo-tools
Requires: bsdtar
Requires: curl
Requires: flatpak-builder
Requires: ostree
Requires: skopeo
Requires: abigail-tools
Requires: /usr/bin/rpmevrcmp
Requires: /usr/bin/git
Requires: jq

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson
BuildRequires: vala
BuildRequires: bsdtar
BuildRequires: flatpak
BuildRequires: vala-tools
BuildRequires: pkgconfig(gee-0.8)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(flatpak)
BuildRequires: pkgconfig(libsoup-3.0)
BuildRequires: pkgconfig(libarchive)
BuildRequires: pkgconfig(libserialize-7)

%description
Tools for building Flatpak applications, runtimes and extensions from
ALT Linux repositories. Uses YAML specifications and hasher to create rootfs.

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
* Tue Dec 22 2026 Vladimir Romanov <rirusha@altlinux.org> 0.7-alt1
- New version: 0.7.
- Added support for `patch` and `no-rebuild` in extension packages.

* Sun Dec 13 2026 Vladimir Romanov <rirusha@altlinux.org> 0.6-alt1
- New version: 0.6.

* Tue Dec 08 2026 Vladimir Romanov <rirusha@altlinux.org> 0.5-alt1
- New version: 0.5.

* Thu Dec 03 2026 Vladimir Romanov <rirusha@altlinux.org> 0.4-alt1
- New version: 0.4.
- Moved infra commands to ruler.
- Added `check-new-version` command.
- Fixed cleaning up explicit packages.

* Tue Dec 01 2026 Vladimir Romanov <rirusha@altlinux.org> 0.3-alt1
- New version: 0.3.
- Improved bullding from sources.

* Sun Nov 29 2026 Vladimir Romanov <rirusha@altlinux.org> 0.2-alt1
- Initial build.
