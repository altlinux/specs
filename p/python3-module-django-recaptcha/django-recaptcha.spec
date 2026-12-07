%define _unpackaged_files_terminate_build 1
%define oname django-recaptcha
%define pypi_name django-recaptcha

Name: python3-module-%oname
Version: 4.1.0
Release: alt1

Summary: Django recaptcha form field/widget app
License: BSD
Group: Development/Python3
Url: https://github.com/django-recaptcha/django-recaptcha

BuildArch: noarch

# Source-url: %__pypi_url %pypi_name
Source0: %name-%version.tar.gz

BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel

%description
django-recaptcha provides a Django field and widget for Google reCAPTCHA.

%package tests
Summary: Tests for %oname
Group: Development/Python3
Requires: %name = %EVR

%description tests
This package contains tests for %oname.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md CHANGELOG.md
%python3_sitelibdir/django_recaptcha/
%exclude %python3_sitelibdir/django_recaptcha/tests
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%files tests
%python3_sitelibdir/django_recaptcha/tests/

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 4.1.0-alt1
- NMU: new version 4.1.0.
- Module renamed upstream to django_recaptcha
  (no conflict with django-simple-captcha).
- Switched to pyproject build.
- Added BuildRequires: python3-module-setuptools, python3-module-wheel
  (pyproject build backend).

* Thu Nov 26 2020 Grigory Ustinov <grenka@altlinux.org> 2.0.6-alt1
- Automatically updated to 2.0.6.
- Fix packaging tests (Closes: #39264).

* Wed Dec 18 2019 Andrey Bychkov <mrdrew@altlinux.org> 2.0.5-alt1
- Version updated to 2.0.5
- build for python2 disabled

* Wed Jan 11 2017 Igor Vlasenko <viy@altlinux.ru> 1.2.0-alt1
- automated PyPI update

* Sun Mar 13 2016 Ivan Zakharyaschev <imz@altlinux.org> 1.0.2-alt1.git20140916.1
- (NMU) rebuild with rpm-build-python3-0.1.9
  (for common python3/site-packages/ and auto python3.3-ABI dep when needed)

* Wed Oct 01 2014 Eugeny A. Rostovtsev (REAL) <real at altlinux.org> 1.0.2-alt1.git20140916
- Initial build for Sisyphus

