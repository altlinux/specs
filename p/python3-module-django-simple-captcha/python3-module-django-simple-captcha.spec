%define _unpackaged_files_terminate_build 1
%define pypi_name django-simple-captcha
%define mod_name captcha

Name: python3-module-%pypi_name
Version: 0.7.0
Release: alt2

Summary: A very simple, yet powerful, Django captcha application

License: BSD-3-Clause
Group: Development/Python3
Url: https://pypi.org/project/django-simple-captcha/

BuildArch: noarch

# django-recaptcha before 4.x uses the same captcha Python package.
Conflicts: python3-module-django-recaptcha < 4

# Source-url: https://github.com/mbi/django-simple-captcha/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildRequires(pre): rpm-build-intro
BuildRequires: rpm-build-python3

BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)

%description
Django Simple Captcha is an extremely simple,
yet highly customizable Django application to add captcha images to any Django form.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
%python3_prune

%files
%doc README.rst
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 0.7.0-alt2
- restore automatic Python module provides
- allow installation with python3-module-django-recaptcha >= 4

* Sun Oct 11 2026 Vitaly Lipatov <lav@altlinux.ru> 0.7.0-alt1
- new version 0.7.0

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.6.2-alt1
- new version 0.6.2 (with rpmrb script)

* Fri Jun 28 2024 Vitaly Lipatov <lav@altlinux.ru> 0.6.0-alt1
- initial build for Sisyphus
- disable AutoProv due missed python module alternatives support
