%define pypi_name django_formtools

Name: python3-module-django-formtools
Version: 2.7
Release: alt1

Summary: A set of high-level abstractions for Django forms

License: BSD-3-Clause
Group: Development/Python3
URL: https://github.com/jazzband/django-formtools
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar
Patch: django-formtools-2.7-cookie-test.patch

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-setuptools_scm
BuildRequires: python3-module-django
BuildRequires: python3-module-django-dbbackend-sqlite3

%description
Django's formtools is a set of high-level abstractions for Django forms,
including form previews and multi-step forms.

%prep
%setup
%patch -p1

%build
%pyproject_build

%install
%pyproject_install

%check
PYTHONPATH="$PWD" DJANGO_SETTINGS_MODULE=tests.settings \
    python3 -m django test tests --verbosity 2

%files
%python3_sitelibdir/formtools/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 2.7-alt1
- initial build for Sisyphus
