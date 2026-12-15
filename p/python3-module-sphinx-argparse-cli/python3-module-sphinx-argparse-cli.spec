%def_disable snapshot
%define modname sphinx-argparse-cli
%define pypi_name sphinx_argparse_cli
%def_enable check

Name: python3-module-%modname
Version: 1.24.6
Release: alt1

Summary: CLI arguments renderer for Sphinx
Group: Development/Python3
License: MIT
Url: https://pypi.org/project/%modname

Vcs: https://github.com/tox-dev/sphinx-argparse-cli.git

%if_disabled snapshot
# test data, README, CHANGELG .. in pypi tarball
#Source: https://pypi.io/packages/source/s/%pypi_name/%pypi_name-%version.tar.gz
Source: https://github.com/tox-dev/sphinx-argparse-cli/archive/%version/%pypi_name-%version.tar.gz
# tar -cf sphinx_argparse_cli-1.21.4-roots.tar roots/
#Source1: %pypi_name-%version-roots.tar
%else
Source: %pypi_name-%version.tar
%endif

BuildArch: noarch
Provides: python3-module-%pypi_name = %EVR

%define sphinx_ver 6.1.3

BuildRequires(pre): rpm-build-python3 >= 0.1.19
BuildRequires: python3(wheel) python3(hatchling) python3-module-hatch-vcs
BuildRequires: python3(hatch-fancy-pypi-readme)
BuildRequires: python3(python_sbom_backend)
# python3-module-python-sbom+hatch
%{?_enable_check:BuildRequires: python3-module-sphinx-tests >= %sphinx_ver python3-module-pytest-cov
BuildRequires: python3-module-covdefaults}

%description
Render CLI arguments (sub-commands friendly) defined by the argparse module.

%prep
%setup -n %modname-%version

%build
export VCS_VERSIONING_PRETEND_VERSION=%version
# to build without installing python-sbom
export PYTHON_SBOM_DISABLE=1
%pyproject_build

%install
%pyproject_install

%check
export PYTHONPATH=%buildroot%python3_sitelibdir_noarch
py.test3

%files
%python3_sitelibdir_noarch/%pypi_name
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}
%doc README* CHANGELOG*


%changelog
* Tue Dec 15 2026 Yuri N. Sedunov <aris@altlinux.org> 1.24.6-alt1
- 1.24.6

* Wed Dec 09 2026 Yuri N. Sedunov <aris@altlinux.org> 1.24.5-alt1
- 1.24.5

* Thu Oct 15 2026 Yuri N. Sedunov <aris@altlinux.org> 1.24.0-alt1
- 1.24.0

* Wed Jul 22 2026 Yuri N. Sedunov <aris@altlinux.org> 1.22.0-alt1
- 1.22.0

* Tue Jul 07 2026 Yuri N. Sedunov <aris@altlinux.org> 1.21.4-alt1
- 1.21.4

* Tue Mar 24 2026 Yuri N. Sedunov <aris@altlinux.org> 1.21.3-alt1
- 1.21.3

* Thu Mar 19 2026 Yuri N. Sedunov <aris@altlinux.org> 1.21.2-alt1
- 1.21.2

* Mon Mar 02 2026 Yuri N. Sedunov <aris@altlinux.org> 1.21.1-alt1
- 1.21.1

* Fri Feb 06 2026 Yuri N. Sedunov <aris@altlinux.org> 1.20.1-alt1.1
- fixed testsuite

* Fri Oct 10 2025 Yuri N. Sedunov <aris@altlinux.org> 1.20.1-alt1
- 1.20.1

* Wed Dec 25 2024 Yuri N. Sedunov <aris@altlinux.org> 1.19.0-alt1
- 1.19.0

* Tue Sep 24 2024 Yuri N. Sedunov <aris@altlinux.org> 1.18.2-alt1
- 1.18.2

* Mon Sep 09 2024 Yuri N. Sedunov <aris@altlinux.org> 1.18.1-alt1
- 1.18.1

* Wed Aug 07 2024 Yuri N. Sedunov <aris@altlinux.org> 1.17.0-alt1
- 1.17.0

* Wed Jun 19 2024 Yuri N. Sedunov <aris@altlinux.org> 1.16.0-alt1
- 1.16.0

* Thu Apr 18 2024 Yuri N. Sedunov <aris@altlinux.org> 1.15.0-alt1
- 1.15.0

* Sat Apr 06 2024 Yuri N. Sedunov <aris@altlinux.org> 1.14.0-alt1
- 1.14.0

* Thu Feb 22 2024 Yuri N. Sedunov <aris@altlinux.org> 1.13.1-alt1
- 1.13.1

* Tue Feb 13 2024 Yuri N. Sedunov <aris@altlinux.org> 1.12.0-alt1
- 1.12.0

* Fri Jun 16 2023 Yuri N. Sedunov <aris@altlinux.org> 1.11.1-alt1
- 1.11.1

* Thu Apr 20 2023 Yuri N. Sedunov <aris@altlinux.org> 1.11.0-alt1
- 1.11.0

* Wed Aug 10 2022 Yuri N. Sedunov <aris@altlinux.org> 1.10.0-alt1
- 1.10.0

* Fri Jun 24 2022 Yuri N. Sedunov <aris@altlinux.org> 1.9.0-alt1
- 1.9.0
- spec ported to %%pyproject/%%tox macros

* Wed Dec 29 2021 Yuri N. Sedunov <aris@altlinux.org> 1.8.3-alt1
- 1.8.3

* Wed Nov 24 2021 Yuri N. Sedunov <aris@altlinux.org> 1.8.2-alt1
- 1.8.2

* Mon Oct 18 2021 Yuri N. Sedunov <aris@altlinux.org> 1.8.0-alt1
- 1.8.0

* Thu Sep 30 2021 Yuri N. Sedunov <aris@altlinux.org> 1.7.0-alt1
- first build for Sisyphus





