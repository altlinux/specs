%define _unpackaged_files_terminate_build 1
%define pypi_name pytest-skip
%define mod_name pytest_skip

%def_with check

Name: python3-module-%pypi_name
Version: 0.3.0
Release: alt1

Summary: A pytest plugin which allows to (de-)select or skip tests from a file
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/pytest-skip/
Vcs: https://github.com/vlad-penkin/pytest-skip

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%dnl %pyproject_configure_with_check_filter autodocsumm
%dnl %pyproject_configure_with_check_filter rst2pdf
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%if_with check
%dnl BuildRequires: python3-module-mypy
%endif

%description
This is a pytest plugin which allows to (de-)select or skip tests by name from
a list loaded from a file.

pytest-skip expands upon the capabilities of the original pytest-select plugin
by adding
* --skip-from-file option to skip tests instead of deselecting
* --xfail-from-file option to mark tests as expected to fail (xfail) instead of
  deselecting or skipping
* --xfail-norun-from-file option to mark tests as xfail(run=False): reported as
  xfail without running them
* support to (de-)select, skip or xfail parametrized tests without needing to
  specify test instance qualifiers
* support for blank and comment lines in the selection files
* better integration with the pytest-xdist, plugin warning and error messages
  are passed to the master node with proper stdout or stderr outputs
* sharding functionality to distribute tests across several nodes
* an ability to select/skip parameters combinations matching a certain regular
  expression. Put your regexp in the square brackets as a raw string and end
  the line with @regexp suffix: file.py::test[r"REGEXP"]@regexp


%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -vra

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Sat Dec 12 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.0-alt1
- Packaged for ALT Sisyphus.
