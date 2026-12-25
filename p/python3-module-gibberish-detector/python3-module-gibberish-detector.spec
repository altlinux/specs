%define _unpackaged_files_terminate_build 1

%define pypi_name gibberish-detector
%define modulename gibberish_detector

%def_with check

Name:    python3-module-%pypi_name
Version: 0.1.1
Release: alt2

Summary: Python library for detecting gibberish text
License: MIT
Group:   Development/Python3
Url:	 https://pypi.org/project/gibberish-detector
Vcs:     https://github.com/domanchi/gibberish-detector

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools python3-module-wheel

%if_with check
BuildRequires: python3-module-pytest
%endif

BuildArch: noarch

Source: %name-%version.tar

%description
gibberish-detector is a Python library and command-line tool for
identifying gibberish strings using a statistical language model.
It supports training models on text samples and using trained models
to classify new strings.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc *.md LICENSE
%_bindir/%pypi_name
%python3_sitelibdir/%modulename/
%python3_sitelibdir/%{pyproject_distinfo %modulename}

%changelog
* Fri Dec 25 2026 Nikita Shmatko <nash@altlinux.org> 0.1.1-alt2
- Added an explicit build dependency on pytest.

* Wed Oct 28 2026 Nikita Shmatko <nash@altlinux.org> 0.1.1-alt1
- Initial build for Sisyphus.
