%define pypi_name json_repair

Name: python3-module-json-repair
Version: 0.64.10
Release: alt1

Summary: A package to repair broken JSON strings

License: MIT
Group: Development/Python3
URL: https://github.com/mangiucugna/json_repair
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel

%description
Python package to repair broken JSON strings.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
PYTHONPATH=src python3 -c 'from json_repair import repair_json; assert repair_json("{answer: 42", return_objects=True) == {"answer": 42}'

%files
%_bindir/json_repair
%python3_sitelibdir/json_repair/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 0.64.10-alt1
- new version 0.64.10

* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 0.64.9-alt1
- initial build for ALT Linux.

