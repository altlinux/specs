%define _unpackaged_files_terminate_build 1
%define pypi_name mail-parser
%define mod_name mailparser

%def_with check

Name: python3-module-%pypi_name
Version: 4.16.0
Release: alt1

Summary: Improved wrapper for email standard library
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/mail-parser/
Vcs: https://github.com/SpamScope/mail-parser

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_with_check_filter pytest-ordering
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
mail-parser is not only a wrapper for email Python Standard Library.
It give you an easy way to pass from raw mail to Python object that
you can use in your code. It's the key module of SpamScope.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -vra -o=addopts= \
    --deselect tests/test_mail_parser.py::test_outlook_backend_parity

%files
%_bindir/mail-parser
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 23 2026 Anton Zhukharev <ancieg@altlinux.org> 4.16.0-alt1
- Updated to 4.16.0.

* Wed Dec 16 2026 Anton Zhukharev <ancieg@altlinux.org> 4.15.0-alt1
- Updated to 4.15.0 (fixes CVE-2026-129296, CVE-2026-129297, CVE-2026-129299,
  CVE-2026-129300).

* Fri Mar 06 2026 Anton Zhukharev <ancieg@altlinux.org> 4.1.4-alt1
- Packaged for ALT Sisyphus.
