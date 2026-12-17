%define _unpackaged_files_terminate_build 1

%define pypi_name dpath

%def_with check

Name:    python3-module-%pypi_name
Version: 2.2.0
Release: alt1

Summary: Python library for accessing nested dictionaries by path
License: MIT
Group:   Development/Python3
Url:	 https://pypi.org/project/dpath/
Vcs:     https://github.com/dpath-maintainers/dpath-python

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel

%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-hypothesis
BuildRequires: python3-module-nose2
%endif

BuildArch: noarch

Source: %name-%version.tar

%description
dpath is a Python library for accessing and manipulating nested
dictionaries and lists using paths similar to filesystem paths.
It supports wildcard searches, filtering, adding and removing values,
and recursive merging of data structures.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.rst LICENSE.txt
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Wed Oct 28 2026 Nikita Shmatko <nash@altlinux.org> 2.2.0-alt1
- Initial build for Sisyphus.
