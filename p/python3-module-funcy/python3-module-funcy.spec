%define _unpackaged_files_terminate_build 1
%define pypi_name funcy
%define mod_name funcy

%def_with check

Name: python3-module-%pypi_name
Version: 2.1
Release: alt1

Summary: A fancy and practical functional tools
License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/funcy/
Vcs: https://github.com/Suor/funcy

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
A collection of fancy functional tools focused on practicality.

Inspired by clojure, underscore and my own abstractions.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -vra

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 23 2026 Anton Zhukharev <ancieg@altlinux.org> 2.1-alt1
- Updated to 2.1.

* Sun May 07 2023 Anton Zhukharev <ancieg@altlinux.org> 2.0-alt1
- New version.

* Sat Oct 01 2022 Anton Zhukharev <ancieg@altlinux.org> 1.17-alt1
- initial build for Sisyphus
