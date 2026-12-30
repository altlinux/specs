%define _unpackaged_files_terminate_build 1
%define pypi_name abi3audit
%define mod_name %pypi_name

%def_with check

Name: python3-module-%pypi_name
Version: 0.0.27
Release: alt1
Summary: Python abi3 consistency scanner
License: MIT
Group: Development/Python
Url: https://pypi.org/project/abi3audit/
VCS: https://github.com/pypa/abi3audit
BuildArch: noarch
Source0: %name-%version.tar
Patch0: %name-%version-alt.patch
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
%summary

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
%_bindir/abi3audit
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 30 2026 Stanislav Levin <slev@altlinux.org> 0.0.27-alt1
- 0.0.26 -> 0.0.27

* Fri Feb 13 2026 Stanislav Levin <slev@altlinux.org> 0.0.26-alt1
- 0.0.24 -> 0.0.26.

* Wed Nov 19 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.0.24-alt1
- 0.0.24 released

* Mon Nov 17 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.0.23-alt1
- 0.0.23 released

* Thu Oct 02 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.0.22-alt1
- initial
