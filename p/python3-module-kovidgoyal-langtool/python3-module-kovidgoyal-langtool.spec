%define pypi_name kovidgoyal-langtool

Name: python3-module-kovidgoyal-langtool
Version: 1.3.0
Release: alt1

Summary: Grammar and style checking based on LanguageTool rules

License: LGPL-2.1-or-later
Group: Development/Python3
Url: https://github.com/kovidgoyal/langtool
# Source-url: https://files.pythonhosted.org/packages/33/b0/7300b97413f0e24804b6becdea2168869bd814647907e6d949d3b70b8755/kovidgoyal_langtool-1.3.0.tar.gz
Source: %name-%version.tar

BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3 gcc
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-lxml python3-module-regex
BuildRequires: python3-module-pytest

%description
Grammar, style and typography checking for more than 30 languages.
A port of the LanguageTool core to Python with a C extension for
performance-critical operations. No Java or server is required.

%prep
%setup

%build
# Static table generation loads external dictionaries; hasher is offline.
export LANGTOOL_NO_RULE_TABLES=1
%pyproject_build

%install
%pyproject_install

%check
# The PyPI sdist omits the Java-regex corpus and demo XML rule fixtures.
LANGTOOL_NO_DOWNLOAD=1 python3 -m pytest -o addopts= -q \
    tests/test_analysis.py tests/test_core_rules.py \
    tests/test_pattern_token.py tests/test_tokenizers.py

%files
%doc README.md LICENSE
%_bindir/langtool
%python3_sitelibdir/langtool/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sun Dec 20 2026 Vitaly Lipatov <lav@altlinux.ru> 1.3.0-alt1
- initial build for Sisyphus.

