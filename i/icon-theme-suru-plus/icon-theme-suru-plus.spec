Name: icon-theme-suru-plus
Version: 30.0
Release: alt1

Summary: Suru++ icon themes for Linux desktops

License: GPL-3.0-only AND LGPL-3.0-only AND MIT
Group: Graphical desktop/Other
URL: https://github.com/suru-plus/suru-plus
# Source-url: https://github.com/suru-plus/suru-plus/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar
Patch0: fix-esuru-devices-section.patch

BuildArch: noarch

%description
Suru++ is a colorful, futuristic icon theme inspired by Suru and Papirus.
This package includes the Suru++, Suru++ Light and eSuru++ variants.

%prep
%setup
%patch0 -p1

%install
%makeinstall_std

%files
%doc AUTHORS COPYING CREDITS LICENSE readme.md
%_iconsdir/Suru++/
%_iconsdir/Suru++-Light/
%_iconsdir/eSuru++/

%changelog
* Mon Nov 30 2026 Vitaly Lipatov <lav@altlinux.ru> 30.0-alt1
- initial build for Sisyphus (closes: #43404)

