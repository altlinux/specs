%define pypi_name python-pptx

Name: python3-module-pptx
Version: 1.0.2
Release: alt2

Summary: Create, read and update PowerPoint presentations

License: MIT
Group: Development/Python3
URL: https://github.com/scanny/python-pptx
# Source-url: https://files.pythonhosted.org/packages/52/a9/0c0db8d37b2b8a645666f7fd8accea4c6224e013c42b1d5c17c93590cd06/python_pptx-1.0.2.tar.gz
Source: %name-%version.tar
Patch: pytest-class-fixtures.patch

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-pytest python3-module-pyparsing
BuildRequires: python3-module-lxml python3-module-Pillow
BuildRequires: python3-module-xlsxwriter python3-module-typing_extensions

%description
python-pptx is a Python library for creating, reading and updating
PowerPoint (.pptx) files. It supports text, images, tables and charts
without requiring Microsoft PowerPoint to be installed.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -ra tests -W ignore::pyparsing.warnings.PyparsingDeprecationWarning

%files
%doc LICENSE README.rst HISTORY.rst
%python3_sitelibdir/pptx/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 22 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.2-alt2
- fix class-scoped test fixtures for pytest 9

* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.2-alt1
- initial build for ALT Sisyphus

