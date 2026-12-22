%define _unpackaged_files_terminate_build 1
%define pypi_name prefab-ui
%define mod_name prefab_ui

%def_with check

Name: python3-module-%pypi_name
Version: 0.22.0
Release: alt1

Summary: The generative UI framework that even humans can use
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/prefab-ui/
Vcs: https://github.com/PrefectHQ/prefab

BuildArch: noarch

Source0: %name-%version.tar
Patch: %name-%version-alt.patch

%pyproject_configure_with_check_filter pdbpp
%pyproject_configure_with_check_filter polars
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
Prefab is a UI framework for building rich, interactive interfaces in Python.
Create MCP Apps, data dashboards, interactive tools, and more with 100+ prebuilt
components. A bundled React renderer turns everything into a self-contained
application.

%prep
%setup
%autopatch -p1
%pyproject_scm_init v%version
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
# tests/test_packaging.py::test_guides_work_in_direct_and_sdist_built_wheels -- requires the Internet connection
%pyproject_run_pytest -vra --deselect tests/test_packaging.py::test_guides_work_in_direct_and_sdist_built_wheels

%files
%_bindir/prefab
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 22 2026 Anton Zhukharev <ancieg@altlinux.org> 0.22.0-alt1
- Updated to 0.22.0.

* Thu Oct 29 2026 Anton Zhukharev <ancieg@altlinux.org> 0.21.1-alt1
- Packaged for ALT Sisyphus.
