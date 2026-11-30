%define _unpackaged_files_terminate_build 1
%define pypi_name uv-dynamic-versioning
%define mod_name uv_dynamic_versioning

%def_with check

Name: python3-module-%pypi_name
Version: 0.14.1
Release: alt1
Summary: Dynamic versioning based on VCS tags for uv/hatch project
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/uv-dynamic-versioning/
Vcs: https://github.com/ninoseki/uv-dynamic-versioning/
BuildArch: noarch
Source: %name-%version.tar
Patch: %name-%version-alt.patch
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
# requires pytest >= 9.1.1, sisyphus one is 9.0.3
%pyproject_configure_without_low_version pytest
%pyproject_configure_pypi_package

%description
%summary.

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
%pyproject_run_pytest -vra

%files
%_bindir/uv-dynamic-versioning
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %mod_name}/

%changelog
* Tue Nov 24 2026 Stanislav Levin <slev@altlinux.org> 0.14.1-alt1
- 0.8.2 -> 0.14.1.

* Sat Aug 09 2025 Pavel Shilov <zerospirit@altlinux.org> 0.8.2-alt1
- Initial build for Sisyphus.
