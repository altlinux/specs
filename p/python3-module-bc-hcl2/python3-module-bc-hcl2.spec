%define _unpackaged_files_terminate_build 1

%def_with check

Name:    python3-module-bc-hcl2
Version: 0.4.3
Release: alt2

Summary: Python parser for HashiCorp HCL2
License: MIT
Group:   Development/Python3
URL:     https://github.com/bridgecrewio/python-hcl2

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel

%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-lark
%endif

BuildArch: noarch

Source: %name-%version.tar

# Both packages install the hcl2 module and hcl2tojson.
Conflicts: python3-module-python-hcl2
AutoProv: nopython3

%description
bc-python-hcl2 is a Python parser for HashiCorp Configuration Language 2
(HCL2), built using Lark. It can parse HCL2 configuration files such as
Terraform configurations.

This project is a Bridgecrew-maintained fork of python-hcl2.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

# Remove upstream tests from the installed package.
rm -rf %buildroot%python3_sitelibdir/test

%check
%pyproject_run_pytest

%files
%doc *.md LICENSE
%_bindir/hcl2tojson
%python3_sitelibdir/hcl2/
%python3_sitelibdir/%{pyproject_distinfo bc_python_hcl2}

%changelog
* Fri Dec 25 2026 Nikita Shmatko <nash@altlinux.org> 0.4.3-alt2
- Added an explicit build dependency on pytest.

* Tue Dec 01 2026 Nikita Shmatko <nash@altlinux.org> 0.4.3-alt1
- Initial build for Sisyphus.
