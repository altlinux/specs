%define _unpackaged_files_terminate_build 1
%define pypi_name pyproject-api

%def_with check

Name: python3-module-%pypi_name
Version: 1.12.6
Release: alt1
Summary: API to interact with the python pyproject.toml based projects
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/pyproject-api
Vcs: https://github.com/tox-dev/pyproject-api
BuildArch: noarch
Source: %name-%version.tar
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
# requires pytest >= 9.1.1, sisyphus one (9.0.3) needs an update
%pyproject_configure_without_low_version pytest
%pyproject_configure_pypi_package

%description
%summary.

%prep
%setup
%pyproject_scm_init
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -vra tests/

%files
%python3_sitelibdir/pyproject_api/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Nov 24 2026 Stanislav Levin <slev@altlinux.org> 1.12.6-alt1
- 1.6.1 -> 1.12.6

* Wed Sep 27 2023 Alexander Burmatov <thatman@altlinux.org> 1.6.1-alt1
- Initial build for Sisyphus.
