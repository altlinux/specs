%define _unpackaged_files_terminate_build 1
%define pypi_name qstylizer
%define mod_name qstylizer

%def_with check

Name: python3-module-%pypi_name
Version: 0.2.5
Release: alt1

Summary: Qt stylesheet generation utility for PyQt/PySide
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/qstylizer/
Vcs: https://github.com/blambright/qstylizer

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_with_check_filter pytest-catchlog
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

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
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 23 2026 Anton Zhukharev <ancieg@altlinux.org> 0.2.5-alt1
- Updated to 0.2.5.

* Thu Nov 21 2024 Anton Vyatkin <toni@altlinux.org> 0.2.4-alt1
- New version 0.2.4.

* Thu Apr 18 2024 Anton Vyatkin <toni@altlinux.org> 0.2.3-alt1
- New version 0.2.3.

* Mon Feb 05 2024 Anton Vyatkin <toni@altlinux.org> 0.2.2-alt2
- (NMU) Fixed building with python3.12.

* Fri Oct 13 2023 Anton Zhukharev <ancieg@altlinux.org> 0.2.2-alt1
- Built for ALT Sisyphus.
