%define pypi_name rxpy

%def_without check

Name:    python3-module-%pypi_name
Version: 6.2.0
Release: alt1

Summary: ReactiveX for Python
License: MIT
Group:   Development/Python3
URL:     https://github.com/ReactiveX/RxPY

Packager: Andrey Cherepanov <cas@altlinux.org>

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-poetry
BuildRequires: python3-module-hatchling

BuildArch: noarch

Source: %pypi_name-%version.tar

%description
A library for composing asynchronous and event-based programs using observable
collections and query operator functions in Python.

%prep
%setup -n %pypi_name-%version
subst 's/^version.*/version="%version"/' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install

%check
#%%tox_create_default_config
%tox_check_pyproject

%files
%doc *.md
%python3_sitelibdir/reactivex
%python3_sitelibdir/%{pyproject_distinfo reactivex}

%changelog
* Tue Dec 29 2026 Andrey Cherepanov <cas@altlinux.org> 6.2.0-alt1
- New version.

* Sat Dec 12 2026 Andrey Cherepanov <cas@altlinux.org> 6.1.2-alt1
- New version.

* Mon Nov 16 2026 Andrey Cherepanov <cas@altlinux.org> 6.1.1-alt1
- New version.

* Sun Oct 25 2026 Andrey Cherepanov <cas@altlinux.org> 6.1.0-alt1
- New version.

* Fri Oct 16 2026 Andrey Cherepanov <cas@altlinux.org> 6.0.0-alt1
- New version.

* Mon Jul 27 2026 Andrey Cherepanov <cas@altlinux.org> 5.1.0-alt1
- New version.

* Tue Jul 21 2026 Andrey Cherepanov <cas@altlinux.org> 5.0.0-alt1
- New version.

* Thu Nov 06 2025 Andrey Cherepanov <cas@altlinux.org> 4.1.0-alt1
- New version.

* Sat Sep 30 2023 Andrey Cherepanov <cas@altlinux.org> 4.0.4-alt1
- Initial build for Sisyphus
