%define _unpackaged_files_terminate_build 1
%define module_name androidtvremote2

Name: python3-module-%module_name
Version: 0.3.3
Release: alt1
Summary: A Python library implementing the Android TV Remote protocol v2
License: Apache-2.0
Group: Development/Python3
URL: https://pypi.org/project/androidtvremote2
VCS: https://github.com/tronikos/androidtvremote2

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%description
A Python library for interacting with Android TV using
the Android TV Remote protocol v2. This is the same protocol
the Google TV mobile app is using. It doesn't require ADB
or enabling developer tools on the Android TV device. It only
requires the Android TV Remote Service that comes pre-installed
on most Android TV devices.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/%module_name
%python3_sitelibdir/%{pyproject_distinfo %module_name}

%changelog
* Wed Dec 23 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.3-alt1
- Updated to version 0.3.3.

* Fri Sep 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.2-alt1
- Updated to version 0.3.2.

* Sun Apr 12 2026 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.1-alt1
- Updated to version 0.3.1.

* Sat Nov 08 2025 Alexander Makeenkov <amakeenk@altlinux.org> 0.3.0-alt1
- Updated to version 0.3.0.

* Mon Dec 30 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.1.2-alt1
- Updated to version 0.1.2.

* Sun Feb 11 2024 Alexander Makeenkov <amakeenk@altlinux.org> 0.0.14-alt1
- Initial build for ALT.

