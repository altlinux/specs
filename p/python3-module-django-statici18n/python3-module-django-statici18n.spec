%define pypi_name django_statici18n

Name: python3-module-django-statici18n
Version: 2.6.0
Release: alt1

Summary: Collect Django JavaScript translation catalogs into static files

License: BSD-3-Clause
Group: Development/Python3
URL: https://github.com/zyegfryed/django-statici18n
# Source-url: https://github.com/zyegfryed/django-statici18n/archive/refs/tags/v%version.tar.gz
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel
BuildRequires: python3-module-django python3-module-django-appconf
BuildRequires: python3-module-pytest python3-module-pytest-django
BuildRequires: /usr/bin/msgfmt

%description
Django app that collects JavaScript translation catalogs and stores them as
static files for production use.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
# The sdist excludes tests; the release tag includes the upstream pytest suite.
export PYTHONPATH="$PWD/tests/test_project${PYTHONPATH:+:$PYTHONPATH}"
export DJANGO_SETTINGS_MODULE=project.settings
# Rebuild translation fixtures instead of using precompiled upstream catalogs.
rm -f tests/test_project/project/locale/*/LC_MESSAGES/*.mo
%pyproject_run -- python3 -m django compilemessages
%pyproject_run -- python3 -m pytest -q tests

%files
%python3_sitelibdir/statici18n/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 2.6.0-alt1
- initial build for Sisyphus
