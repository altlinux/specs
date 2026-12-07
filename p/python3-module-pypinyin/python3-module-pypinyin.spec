%define pypi_name pypinyin

Name: python3-module-pypinyin
Version: 0.55.0
Release: alt1

Summary: Python library for converting Chinese characters to pinyin

License: MIT
Group: Development/Python3
URL: https://github.com/mozillazg/python-pinyin
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-pytest

%description
pypinyin converts Chinese characters to pinyin and provides tools for
phonetic transliteration.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%{pyproject_run:} -- python3 -m pytest -s

%files
/usr/bin/pypinyin
%python3_sitelibdir/pypinyin/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Oct 31 2026 Vitaly Lipatov <lav@altlinux.ru> 0.55.0-alt1
- initial build for ALT Sisyphus
