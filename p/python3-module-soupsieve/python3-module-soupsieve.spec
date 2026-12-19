%define oname soupsieve
Name: python3-module-%oname
Version: 4.1.5
Release: alt1

Summary: A modern CSS selector implementation for BeautifulSoup

License: MIT
Group: Development/Python
Url: https://github.com/facelessuser/soupsieve

# Source-url: %__pypi_url %oname
Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3 rpm-build-intro
BuildRequires: python3-module-setuptools python3-module-wheel python3-module-hatchling

%py3_use BeautifulSoup4

%description
Soup Sieve is a CSS selector library designed to be used with Beautiful Soup 4.
It aims to provide selecting, matching, and filtering using modern CSS selectors.
Soup Sieve currently provides selectors from the CSS level 1 specifications up
through the latest CSS level 4 drafts and beyond (though some are not yet implemented).

Soup Sieve was written with the intent to replace Beautiful Soup's builtin select feature,
and as of Beautiful Soup version 4.7.0.
Soup Sieve can also be imported in order to use its API directly for more controlled, specialized parsing.

Soup Sieve has implemented most of the CSS selectors up through the latest CSS draft specifications,
though there are a number that don't make sense in a non-browser environment.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

#%check
#%python3_test

%files
%python3_sitelibdir/%oname/
%python3_sitelibdir/*.dist-info

%changelog
* Fri Dec 18 2026 Vitaly Lipatov <lav@altlinux.ru> 4.1.5-alt1
- new version 4.1.5

* Wed Nov 25 2026 Vitaly Lipatov <lav@altlinux.ru> 4.1.3-alt1
- new version 4.1.3

* Wed Oct 28 2026 Vitaly Lipatov <lav@altlinux.ru> 3.0.4-alt1
- new version 3.0.4

* Sun Oct 11 2026 Vitaly Lipatov <lav@altlinux.ru> 3.0.1-alt1
- new version 3.0.1

* Tue Oct 06 2026 Vitaly Lipatov <lav@altlinux.ru> 2.9.2-alt1
- new version 2.9.2

* Fri Jul 17 2026 Vitaly Lipatov <lav@altlinux.ru> 2.8.4-alt1
- new version 2.8.4

* Thu Mar 05 2026 Vitaly Lipatov <lav@altlinux.ru> 2.8.3-alt1
- new version 2.8.3

* Sun Mar 02 2025 Vitaly Lipatov <lav@altlinux.ru> 2.6-alt1
- new version 2.6
- switch to pyproject build

* Tue Apr 05 2022 Vitaly Lipatov <lav@altlinux.ru> 2.3.1-alt1
- new version 2.3.1 (with rpmrb script)

* Sun Aug 15 2021 Vitaly Lipatov <lav@altlinux.ru> 2.2.1-alt1
- new version 2.2.1 (with rpmrb script)

* Tue Jul 06 2021 Vitaly Lipatov <lav@altlinux.ru> 2.2-alt1
- new version 2.2 (with rpmrb script)

* Tue Nov 03 2020 Vitaly Lipatov <lav@altlinux.ru> 2.0.1-alt1
- new version 2.0.1 (with rpmrb script)

* Sun Apr 12 2020 Eugene Omelyanovich <regatio@etersoft.ru> 2.0-alt1
- new version (2.0) with rpmgs script





