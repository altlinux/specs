%define _unpackaged_files_terminate_build 1
%define pypi_name nvdlib
%define mod_name nvdlib

%def_with check

Name: python3-module-%pypi_name
Version: 0.9.0
Release: alt1

Summary: A simple wrapper for the National Vulnerability CVE/CPE API
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/nvdlib/
Vcs: https://github.com/Vehemont/nvdlib

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
NVDlib is a Python library that allows you to interface with the NIST
National Vulnerability Database (NVD), pull vulnerabilities (CVEs),
and Common Platform Enumeration (CPEs) into easily accessible objects.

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
* Tue Dec 22 2026 Anton Zhukharev <ancieg@altlinux.org> 0.9.0-alt1
- Updated to 0.9.0.

* Tue Aug 26 2025 Anton Zhukharev <ancieg@altlinux.org> 0.8.3-alt1
- Updated to 0.8.3.

* Fri Jun 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 0.7.7-alt1
- New version.

* Wed Dec 06 2023 Anton Zhukharev <ancieg@altlinux.org> 0.7.6-alt1
- Built for ALT Sisyphus.
