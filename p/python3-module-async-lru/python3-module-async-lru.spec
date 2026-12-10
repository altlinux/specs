%define pypi_name async-lru
%define mname async_lru

%def_without check

Name:    python3-module-%pypi_name
Version: 2.5.0
Release: alt1

Summary: Simple LRU cache for asyncio
License: MIT
Group:   Development/Python3
URL:     https://github.com/aio-libs/async-lru

Packager: Andrey Cherepanov <cas@altlinux.org>

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel python3-module-setuptools python3-module-wheel

BuildArch: noarch

Source: %pypi_name-%version.tar

%description
%summary

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
#%%tox_create_default_config
%tox_check_pyproject

%files
%doc README.rst
%python3_sitelibdir/%mname/
%python3_sitelibdir/%{pyproject_distinfo %mname}

%changelog
* Thu Dec 10 2026 Andrey Cherepanov <cas@altlinux.org> 2.5.0-alt1
- New version.

* Mon Oct 12 2026 Andrey Cherepanov <cas@altlinux.org> 2.4.0-alt1
- New version.

* Thu Mar 19 2026 Andrey Cherepanov <cas@altlinux.org> 2.3.0-alt1
- New version.

* Sat Feb 21 2026 Andrey Cherepanov <cas@altlinux.org> 2.2.0-alt1
- New version.

* Mon Jan 19 2026 Andrey Cherepanov <cas@altlinux.org> 2.1.0-alt1
- New version.

* Tue Mar 18 2025 Andrey Cherepanov <cas@altlinux.org> 2.0.5-alt1
- New version.

* Fri Jul 28 2023 Andrey Cherepanov <cas@altlinux.org> 2.0.4-alt1
- New version.

* Sat Jul 08 2023 Andrey Cherepanov <cas@altlinux.org> 2.0.3-alt1
- New version.

* Mon Apr 03 2023 Andrey Cherepanov <cas@altlinux.org> 2.0.2-alt1
- Initial build for Sisyphus
