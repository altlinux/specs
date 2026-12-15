%define pypi_name aggdraw

Name: python3-module-aggdraw
Version: 1.5.0
Release: alt1

Summary: High quality drawing interface for PIL

License: MIT
Group: Development/Python3
URL: https://github.com/pytroll/aggdraw
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel python3-module-packaging
BuildRequires: gcc-c++ libfreetype-devel

# NumPy and pytest are used only by the bundled upstream test suite.
%add_python3_req_skip numpy pytest

%description
The aggdraw module implements the basic WCK 2D Drawing Interface on top
of the AGG library. This is a high quality graphics engine with
anti-aliasing and alpha compositing.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%python3_sitelibdir/aggdraw/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 1.5.0-alt1
- new version 1.5.0
- keep upstream test dependencies optional
- move rpm-build-python3 to regular BuildRequires

* Tue Mar 10 2026 Vitaly Lipatov <lav@altlinux.ru> 1.4.1-alt1
- initial build for ALT Sisyphus

