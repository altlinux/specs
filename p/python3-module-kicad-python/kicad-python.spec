Name: python3-module-kicad-python
Version: 0.9.3
Release: alt1

Summary: KiCad API Python Bindings
License: MIT
Group: Development/Python
URL: https://pypi.org/project/kicad-python/
VCS: https://gitlab.com/kicad/code/kicad-python

Source0: %name-%version.tar
Source1: pyproject_deps.json

Autoreq: yes, nopython3
%pyproject_runtimedeps_metadata

BuildArch: noarch
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata

%description
%summary

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%_bindir/kicad-python-packager
%python3_sitelibdir/kipy
%python3_sitelibdir/kicad_python-%version.dist-info

%changelog
* Fri Dec 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.9.3-alt1
- 0.9.3 released

