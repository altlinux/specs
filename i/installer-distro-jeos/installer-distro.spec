Name: installer-distro-jeos
Version: 0.4
Release: alt1

Summary: Installer configuration for JeOS
License: GPL-2.0-or-later
Group: System/Configuration/Other

Url: http://www.altlinux.org/Installer
Source: %name-%version.tar
BuildArch: noarch

%description
This package contains installer configuration
for minimalistic image JeOS.

It is derived from installer-distro-altlinux-generic.

%package stage2
Summary: Installer configuration and scripts (stage2 part)
License: GPL
Group: System/Configuration/Other
# modules
Requires: alterator-pkg
Requires: alterator-vm
Requires: alterator-notes
Requires: alterator-net-functions

%description stage2
This package contains installer configuration
for minimalistic image JeOS.

The stage2 part is included into live installer system.

%package stage3
Summary: Installer configuration and scripts (stage3 part)
License: GPL
Group: System/Configuration/Other
Requires: installer-common-stage3
# modules
Requires: alterator-net-eth
Requires: alterator-root
Requires: alterator-luks

%description stage3
This package contains installer configuration
for minimalistic image JeOS.

The stage3 part is installed onto the new system's root
and executed off there during installation process.

%prep
%setup

%install
%define install2dir %_datadir/install2
mkdir -p %buildroot%install2dir
cp -a * %buildroot%install2dir/

%files stage2
%install2dir/alterator-menu
%install2dir/installer-steps

%files stage3

%changelog
* Mon Nov 30 2026 Anton Midyukov <antohami@altlinux.org> 0.4-alt1
- Add installer step luks (Closes: 61705).

* Sat Dec 13 2025 Anton Midyukov <antohami@altlinux.org> 0.3-alt2
- stage2: remove dependency on installer-common-stage2

* Thu Jun 12 2025 Anton Midyukov <antohami@altlinux.org> 0.3-alt1
- installer-steps: reorder installer-network and user-root steps
- changelog: correct previous entry

* Tue May 27 2025 Anton Midyukov <antohami@altlinux.org> 0.2-alt1
- installer-steps: add license, installer-network
- stage2:
  + remove dependency on alterator-sysconfig
- stage3:
  + add dependency on alterator-net-eth

* Mon Nov 25 2024 Anton Midyukov <antohami@altlinux.org> 0.1-alt2
- stage2: Add dependency on alterator-net-functions
- stage3: Add dependency on installer-common-stage3
- Fix License
- Drop unnecessary Provides: installer-altlinux-generic-stage3

* Wed Sep 20 2023 Anton Midyukov <antohami@altlinux.org> 0.1-alt1
- Initial build
