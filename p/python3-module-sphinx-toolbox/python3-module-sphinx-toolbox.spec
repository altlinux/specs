%define pypi_name sphinx-toolbox

%def_without check

Name:    python3-module-%pypi_name
Version: 4.5.0
Release: alt2

Summary: Box of handy tools for Sphinx
License: MIT
Group:   Development/Python3
URL:     https://github.com/sphinx-toolbox/sphinx-toolbox

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-devel
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-whey

BuildArch: noarch

Source: %pypi_name-%version.tar
Patch: python3-module-sphinx-toolbox-debian-python-3.15.patch

%description
%summary.

%prep
%setup -n %pypi_name-%version
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%check
#%%tox_create_default_config
%tox_check_pyproject

%files
%doc *.rst
%python3_sitelibdir/sphinx_toolbox
%python3_sitelibdir/%{pyproject_distinfo sphinx-toolbox}

%changelog
* Wed Dec 23 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 4.5.0-alt2
- Applied Debian patch to add support of Python 3.15.

* Thu Dec 17 2026 Andrey Cherepanov <cas@altlinux.org> 4.5.0-alt1
- New version.

* Wed Nov 25 2026 Andrey Cherepanov <cas@altlinux.org> 4.4.0-alt1
- New version.

* Tue Sep 15 2026 Andrey Cherepanov <cas@altlinux.org> 4.3.1-alt1
- New version.

* Tue Jul 28 2026 Andrey Cherepanov <cas@altlinux.org> 4.3.0-alt1
- New version.

* Sat Jun 06 2026 Andrey Cherepanov <cas@altlinux.org> 4.2.0-alt1
- Initial build for Sisyphus.
