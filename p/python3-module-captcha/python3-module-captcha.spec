%define pypi_name captcha
Name: python3-module-captcha
Version: 0.7.1
Release: alt1

Summary: Image and audio CAPTCHA generator

License: BSD-3-Clause AND Apache-2.0
Group: Development/Python3
URL: https://github.com/lepture/captcha
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
# The shared root capability is provided by django-simple-captcha; this package
# provides the image/audio submodules in the same PEP 420 namespace.
# The legacy initializer requires Django settings even for image/audio imports.
Conflicts: python3-module-django-recaptcha < 4
BuildRequires: rpm-build-python3
BuildRequires: python3-module-pytest python3(PIL)
BuildRequires: python3-module-setuptools python3-module-wheel

%description
Generates image and audio CAPTCHAs from text with customizable fonts and voices.

%prep
%setup

%build
%pyproject_build

%check
%{pyproject_run:} -- python3 -m pytest -q

%install
%pyproject_install
# Share the captcha namespace with Django Simple Captcha. Image/audio code
# does not import the upstream version-only __init__ module (PEP 420).
rm -f %buildroot%python3_sitelibdir/captcha/__init__.py
rm -f %buildroot%python3_sitelibdir/captcha/__pycache__/__init__.*

%files
%doc LICENSE README.rst
%python3_sitelibdir/captcha/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Nov 28 2026 Vitaly Lipatov <lav@altlinux.ru> 0.7.1-alt1
- initial build for Sisyphus
