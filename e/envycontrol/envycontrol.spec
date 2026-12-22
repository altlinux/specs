Name: envycontrol
Version: 3.5.2
Release: alt2

Summary: EnvyControl is a program aimed to provide an easy way to switch GPU modes on Nvidia Optimus systems

License: MIT
Group: System/Configuration/Hardware
Url: https://github.com/bayasdev/envycontrol

# Source-url: https://github.com/bayasdev/envycontrol/archive/refs/tags/v%version.tar.gz
Source: envycontrol-%version.tar
Source1: envycontrol-uninstall.py

# ALT has /etc/redhat-release, so dracut was called instead of make-initrd
# https://bugzilla.altlinux.org/48193
Patch: envycontrol-3.5.2-alt-make-initrd.patch

BuildArch: noarch

BuildRequires: rpm-build-python3

BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%description
EnvyControl is a program aimed to provide an easy way to switch GPU modes
on Nvidia Optimus systems (i.e laptops with hybrid Intel + Nvidia or
AMD + Nvidia graphics configurations) under Linux.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install
install -D -m755 %SOURCE1 %buildroot%_libexecdir/%name/uninstall

%preun
[ "$1" != 0 ] || %_libexecdir/%name/uninstall ||:

%files -n envycontrol
%_bindir/envycontrol
%_libexecdir/%name/
%python3_sitelibdir/*

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 3.5.2-alt2
- rebuild the initramfs with make-initrd instead of dracut (closes: #48193)
- revert the system changes when the package is removed (closes: #54441)

* Sat May 24 2025 Vitaly Lipatov <lav@altlinux.ru> 3.5.2-alt1
- new version 3.5.2 (with rpmrb script)

* Mon Dec 02 2024 Vitaly Lipatov <lav@altlinux.ru> 3.5.1-alt1
- new version 3.5.1 (with rpmrb script)

* Sat Apr 06 2024 Vitaly Lipatov <lav@altlinux.ru> 3.4.0-alt1
- new version 3.4.0 (with rpmrb script)

* Mon Dec 25 2023 Vitaly Lipatov <lav@altlinux.ru> 3.3.1-alt1
- new version 3.3.1 (with rpmrb script)

* Mon Oct 23 2023 Vitaly Lipatov <lav@altlinux.ru> 3.3.0-alt1
- initial build for ALT Sisyphus
