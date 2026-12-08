%define pypi_name wassima
# online tests
%def_disable check

Name: python3-module-%pypi_name
Version: 2.1.5
Release: alt1

Summary: Access your OS root certificates with utmost ease
Group: Development/Python3
License: MIT
Url: https://pypi.org/project/wassima/

Vcs: https://github.com/jawah/wassima.git

Source: https://github.com/jawah/wassima/releases/download/%version/%pypi_name-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)}

%description
This project offers an alternative to certifi. It allows you to access
your original operating system trust store to verify remote peer
certificates, automatically falling back to an embedded trust store
generated from the CCADB trusted source.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%python3_sitelibdir_noarch/%pypi_name/
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}
%doc README* LICENSE*

%changelog
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 2.1.5-alt1
- first build for Sisyphus


