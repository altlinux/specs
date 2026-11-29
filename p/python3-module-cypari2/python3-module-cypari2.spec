%define  modulename cypari2

Name:    python3-module-%modulename
Version: 2.2.9
Release: alt1

Summary: Python interface to the number theory library PARI/GP
License: GPL-2.0
Group:   Development/Python3
URL:     https://pypi.org/project/cypari2
VCS:     https://github.com/sagemath/cypari2

Packager: Andrey Cherepanov <cas@altlinux.org>

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-Cython
BuildRequires: python3-module-cysignals >= 1.13.1
BuildRequires: python3-module-mesonpy
BuildRequires: meson
BuildRequires: libpari-devel >= 2.19.1
BuildRequires: pari-gp
BuildRequires: libgmp-devel

Source: %name-%version.tar

# See ALT#57796
Requires: python3-module-cysignals >= 1.13.0

%description
A Python interface to the number theory library PARI/GP.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.rst
%python3_sitelibdir/%modulename
%python3_sitelibdir/%modulename-%version.dist-info

%changelog
* Fri Nov 27 2026 Vitaly Lipatov <lav@altlinux.ru> 2.2.9-alt1
- NMU: new version 2.2.9.
- Replace pari-devel with libpari-devel.
- Require cysignals >= 1.13 at runtime.

* Mon Feb 09 2026 Grigory Ustinov <grenka@altlinux.org> 2.2.4-alt2
- Added runtime dependency on cysignals (Closes: #57796).

* Mon Jan 19 2026 Grigory Ustinov <grenka@altlinux.org> 2.2.4-alt1
- Automatically updated to 2.2.4.

* Mon May 12 2025 Grigory Ustinov <grenka@altlinux.org> 2.2.2-alt1
- Automatically updated to 2.2.2.

* Tue Jan 07 2025 Grigory Ustinov <grenka@altlinux.org> 2.2.1-alt1
- Automatically updated to 2.2.1.

* Sat Oct 26 2024 Grigory Ustinov <grenka@altlinux.org> 2.2.0-alt1
- Automatically updated to 2.2.0.

* Mon Dec 25 2023 Grigory Ustinov <grenka@altlinux.org> 2.1.4-alt1
- Automatically updated to 2.1.4.

* Sat Nov 12 2022 Andrey Cherepanov <cas@altlinux.org> 2.1.3-alt1
- New version.

* Sat May 28 2022 Andrey Cherepanov <cas@altlinux.org> 2.1.2-alt1
- New version.

* Mon Jun 21 2021 Andrey Cherepanov <cas@altlinux.org> 2.1.1-alt1
- Initial build for Sisyphus
