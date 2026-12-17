%define _unpackaged_files_terminate_build 1

%define modulename bc_jsonpath_ng

%def_with check

Name:    python3-module-bc-jsonpath-ng
Version: 1.6.1
Release: alt1

Summary: Extended JSONPath implementation for Python
License: Apache-2.0
Group:   Development/Python3
URL:     https://github.com/bridgecrewio/jsonpath-ng

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel

BuildArch: noarch

%if_with check
BuildRequires: python3-module-ply
BuildRequires: python3-module-oslotest
%endif

Source: %name-%version.tar

%description
bc-jsonpath-ng is Bridgecrew's fork of jsonpath-ng, a Python library
for querying and modifying JSON data using JSONPath expressions.
It supports filters, arithmetic and comparison operators, and provides
an abstract syntax tree for inspecting and constructing expressions.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc CHANGELOG.md README.rst LICENSE
%_bindir/%modulename
%python3_sitelibdir/%modulename/
%python3_sitelibdir/%{pyproject_distinfo %modulename}

%changelog
* Tue Dec 01 2026 Nikita Shmatko <nash@altlinux.org> 1.6.1-alt1
- Initial build for Sisyphus.
