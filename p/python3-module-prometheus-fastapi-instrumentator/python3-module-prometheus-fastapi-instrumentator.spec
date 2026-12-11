%define _unpackaged_files_terminate_build 1
%define pypi_name prometheus-fastapi-instrumentator
%define mod_name prometheus_fastapi_instrumentator

%def_with check

Name: python3-module-%pypi_name
Version: 8.1.1
Release: alt1

Summary: Instrument your FastAPI with Prometheus metrics
License: ISC
Group: Development/Python3
Url: https://pypi.org/project/prometheus-fastapi-instrumentator/
Vcs: https://github.com/trallnag/prometheus-fastapi-instrumentator

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_with_check_filter devtools
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%if_with check
BuildRequires: python3-module-httpx
%endif

%description
A configurable and modular Prometheus Instrumentator for your FastAPI.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
# Remove 'devtools' requirement
sed -i 's/^from devtools import debug$/debug = print/' tests/conftest.py
sed -i '/HELP process_cpu_seconds_total/d' tests/test_instrumentation.py
%pyproject_run_pytest -vra

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Dec 11 2026 Anton Zhukharev <ancieg@altlinux.org> 8.1.1-alt1
- Updated to 8.1.1.

* Mon Jul 27 2026 Anton Zhukharev <ancieg@altlinux.org> 8.1.0-alt1
- Updated to 8.1.0.

* Wed Jun 24 2026 Anton Zhukharev <ancieg@altlinux.org> 8.0.2-alt1
- Updated to 8.0.2.

* Mon Jun 08 2026 Anton Zhukharev <ancieg@altlinux.org> 8.0.0-alt1
- Packaged for ALT Sisyphus.
