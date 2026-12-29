%define pypi_name mkdocs-literate-nav
%define mod_name mkdocs_literate_nav

%def_with check

Name:    python3-module-%pypi_name
Version: 0.6.3
Release: alt1

Summary: MkDocs plugin to specify the navigation in Markdown instead of YAML
License: MIT
Group:   Development/Python3
URL:     https://github.com/oprypin/mkdocs-literate-nav

BuildRequires(pre): rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-hatchling

%if_with check
BuildRequires: python3-module-pytest
BuildRequires: python3-module-mkdocs
BuildRequires: python3-module-pytest-golden
BuildRequires: python3-module-testfixtures
%endif

BuildArch: noarch

Source: %pypi_name-%version.tar

%description
%summary.

%prep
%setup -n %pypi_name-%version
sed -i 's/\[\\__init__\](d\.md)/[\\_\\_init\\_\\_](d.md)/' tests/nav/test_special_chars.yml

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc *.md
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Fri Oct 30 2026 Alexander Burmatov <thatman@altlinux.org> 0.6.3-alt1
- New 0.6.3 version.

* Wed Oct 25 2023 Alexander Burmatov <thatman@altlinux.org> 0.6.1-alt1
- Initial build for Sisyphus.
