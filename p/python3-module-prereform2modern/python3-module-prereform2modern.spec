%define pypi_name prereform2modern

Name: python3-module-%pypi_name
Version: 1.0.0
Release: alt1

Summary: Pre-reform to contemporary orthography converter for the Russian language

License: MIT
Group: Development/Python3
URL: https://github.com/dhhse/prereform2modern
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-pytest

%description
prereform2modern converts Russian texts written in the pre-1918 (pre-reform)
orthography into the contemporary one: it replaces obsolete letters,
drops the final hard sign, fixes old endings and prefixes using
dictionaries of modern word forms.

%package -n %pypi_name
Summary: Command line pre-reform to contemporary Russian orthography converter
Group: Text tools
Requires: %name = %EVR

%description -n %pypi_name
Command line tool to convert Russian text in the pre-reform orthography
into the contemporary one.

Usage: prereform2modern [-t] TEXT
(-t marks changed parts of the words in the output).

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
# upstream console script name 'translit' is too generic
mv %buildroot%_bindir/translit %buildroot%_bindir/%pypi_name

%check
%__python3 -m pytest -W error::SyntaxWarning tests

%files
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%files -n %pypi_name
%_bindir/%pypi_name

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.0.0-alt1
- initial build for ALT Sisyphus
