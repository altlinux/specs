Name: python3-module-pynng
Version: 0.9.0
Release: alt1

Summary: Networking made simply using nng
License: MIT
Group: Development/Python
URL: https://pypi.org/project/pynng
VCS: https://github.com/codypiersall/pynng

Source0: %name-%version.tar
Source1: pyproject_deps.json

# link against the system nng instead of cloning nng and mbedtls from git
Patch0: use-system-nng.patch

Autoreq: yes, nopython3
%pyproject_runtimedeps_metadata

BuildRequires(pre): rpm-build-pyproject
# cmake and build are only needed for the vendored nng/mbedtls builds
%add_pyproject_deps_build_filter 'cmake$' 'build$'
%pyproject_builddeps_build
%pyproject_builddeps_metadata
%pyproject_builddeps_metadata_extra dev
BuildRequires: libnng-devel

# cffi builds the extension with the limited C API (pynng/_nng.abi3.so)
%python3_set_limited_api 3.9

%description
%summary

%prep
%setup
%patch0 -p1
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%version
%pyproject_build

%install
%pyproject_install

%check
# do not let the source tree shadow the installed package: the test venv
# carries the wheel with the compiled module, the source tree does not
export PYTHONSAFEPATH=1
# the system libnng is built without TLS support, so the TLS transport
# (and these two tests) cannot work with it
%pyproject_run_pytest -o addopts= --ignore=test/test_tls.py

%files
%python3_sitelibdir/pynng
%python3_sitelibdir/pynng-%version.dist-info

%changelog
* Fri Dec 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.9.0-alt1
- 0.9.0 released

