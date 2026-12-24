%define _unpackaged_files_terminate_build 1
%define pypi_name pytoolconfig
%define mod_name pytoolconfig

%def_with check

Name: python3-module-%pypi_name
Version: 1.4.0
Release: alt1

Summary: Python tool configuration
License: LGPL-3.0
Group: Development/Python3
Vcs: https://github.com/bagel897/pytoolconfig
Url: https://pypi.org/project/pytoolconfig/

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_without_autodiscovery
%pyproject_configure_with_check_deps pdm test
%pyproject_configure_with_check_filter pytest-md
%pyproject_configure_with_check_filter tox-gh
%pyproject_configure_with_check_filter tox-pdm
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%pyproject_configure_pypi_subpackage validation
%pyproject_configure_pypi_subpackage global

%description
The goal of this project is to manage configuration for python tools,
such as black and rope and add support for a pyproject.toml
configuration file.

%prep
%setup
%autopatch -p1
%pyproject_scm_init
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
# sphinx is filtered from dependencies, so disable tests require it
%pyproject_run_pytest -vra \
    --ignore tests/test_documentation.py \
    --ignore tests/test_postponed_annotations.py

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Thu Dec 24 2026 Anton Zhukharev <ancieg@altlinux.org> 1.4.0-alt1
- Updated to 1.4.0.

* Wed Apr 24 2024 Stanislav Levin <slev@altlinux.org> 1.3.1-alt1.1
- NMU: fixed FTBFS (rpm-build-pyproject 0.0.5).

* Fri Feb 09 2024 Anton Zhukharev <ancieg@altlinux.org> 1.3.1-alt1
- Updated to 1.3.1.

* Mon Oct 16 2023 Anton Zhukharev <ancieg@altlinux.org> 1.2.6-alt1
- Updated to 1.2.6.

* Thu Sep 28 2023 Anton Zhukharev <ancieg@altlinux.org> 1.2.5-alt1
- Updated to 1.2.5.

* Tue Oct 25 2022 Stanislav Levin <slev@altlinux.org> 1.2.2-alt2
- Fixed FTBFS (pdm-pep517 1.0.5).

* Thu Oct 06 2022 Anton Zhukharev <ancieg@altlinux.org> 1.2.2-alt1
- initial build for Sisyphus
