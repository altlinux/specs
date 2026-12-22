%define modname python-sbom-backend
%define pypi_name python_sbom_backend
%def_disable check

Name: python3-module-%modname
Version: 0.1.2
Release: alt1

Summary: PEP 517 build-backend wrapper that embeds PEP 770 CycloneDX SBOMs into wheels and sdists
License: MIT
Group: Development/Python
Url: https://pypi.org/project/python-sbom-backend/

Vcs: https://github.com/tox-dev/python-sbom.git

Source: https://pypi.io/packages/source/p/%pypi_name/%pypi_name-%version.tar.gz

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(flit_core)
%{?_enable_check:BuildRequires: python3(flit-core) python3(pytest)
BuildRequires: python3(pytest-cov) python3(pytest-mock)}

%description
python-sbom-backend is a PEP 517 build-backend wrapper around other
build backends. It writes a CycloneDX SBOM (PEP 770) into every wheel
and source distribution it builds. The wrapper has no runtime
dependencies and supports Python 3.9+. On Python 3.11+ it asks the
build frontend to install python-sbom>=0.6; set PYTHON_SBOM_DISABLE=1
to build without it.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Tue Dec 22 2026 Yuri N. Sedunov <aris@altlinux.org> 0.1.2-alt1
- 0.1.2

* Tue Dec 15 2026 Yuri N. Sedunov <aris@altlinux.org> 0.1.1-alt1
- first build for Sisyphus

