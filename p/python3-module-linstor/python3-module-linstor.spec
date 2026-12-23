%define modulename linstor

Name: python3-module-%modulename
Summary: Linstor Python API
Version: 1.30.2
Release: alt1
Group: Development/Python3
License: GPLv3
URL: https://github.com/LINBIT/linstor-api-py
Source: http://www.linbit.com/downloads/linstor/python-%modulename-%version.tar.gz
BuildArch: noarch
BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)
BuildRequires: python3-dev

%description
This library provides functions to access the Linstor controller
e.g.: add nodes, resources and query object status

%prep
%setup -n python-%modulename-%version
make -C linstor-common cleanpython
make -C linstor-common python

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md
%python3_sitelibdir/*

%changelog
* Wed Dec 23 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.30.2-alt1
- 1.30.2

* Thu Sep 10 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.29.1-alt1
- 1.29.1

* Mon Jul 06 2026 Andrew A. Vasilyev <andy@altlinux.org> 1.28.2-alt1
- 1.28.2

* Thu Dec 11 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.27.1-alt1
- 1.27.1

* Thu Apr 10 2025 Andrew A. Vasilyev <andy@altlinux.org> 1.25.3-alt1
- 1.25.3

* Tue Dec 17 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.24.0-alt1
- 1.24.0

* Wed Sep 25 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.23.1-alt1
- 1.23.1

* Thu Jul 11 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.23.0-alt1
- 1.23.0

* Thu Apr 04 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.22.0-alt1
- 1.22.0

* Thu Feb 22 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.21.1-alt1
- 1.21.1

* Mon Jan 29 2024 Andrew A. Vasilyev <andy@altlinux.org> 1.21.0-alt1
- 1.21.0

* Wed Oct 25 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.20.1-alt1
- 1.20.1

* Wed Oct 18 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.20.0-alt1
- 1.20.0
- remove distutils

* Mon Aug 14 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.19.0-alt1
- 1.19.0
- migrate to pyproject

* Wed May 24 2023 Andrew A. Vasilyev <andy@altlinux.org> 1.18.0-alt1
- 1.18.0

* Tue Nov 01 2022 Andrew A. Vasilyev <andy@altlinux.org> 1.15.1-alt1
- 1.15.1

* Thu Nov 11 2021 Alexey Shabalin <shaba@altlinux.org> 1.10.2-alt1
- 1.10.2

* Sun Nov 15 2020 Alexey Shabalin <shaba@altlinux.org> 1.4.1-alt1
- 1.4.1

* Sat Jun 29 2019 Alexey Shabalin <shaba@altlinux.org> 1.1.2-alt1
- Initial build for ALT
