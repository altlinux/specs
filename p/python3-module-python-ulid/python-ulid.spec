%define _unpackaged_files_terminate_build 1
%def_with check

%define mod_name ulid
%define pypi_name python-ulid

Name: python3-module-%pypi_name
Version: 4.2.0
Release: alt1

Summary: ULID implementation for Python
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/python-ulid/
Vcs: https://github.com/mdomke/python-ulid

BuildArch: noarch

Source0: %name-%version.tar
Patch: %name-%version-alt.patch

%pyproject_configure_with_check_filter '^(pyrefly|prek)$'
%pyproject_configure_with_check_deps metadata_extra pydantic
BuildRequires(pre): rpm-macros-pyproject >= 0.3.0
BuildRequires: rpm-build-pyproject
%if_with check
BuildRequires: python3-module-pytest-timeout
BuildRequires: python3-module-pytest
%endif
%pyproject_configure_pypi_package

%description
A ULID is a universally unique lexicographically sortable identifier.
It is:
- 128-bit compatible with UUID.
- 1.21e+24 unique ULIDs per millisecond.
- Lexicographically sortable!
- Canonically encoded as a 26 character string, as opposed to the 36
  character UUID.
- Uses Crockford's base32 for better efficiency and readability (5
  bits per character).
- Case insensitive.
- No special characters (URL safe).

%pyproject_configure_pypi_subpackage pydantic
%pyproject_configure_pypi_subpackage sqlalchemy

%prep
%setup
%autopatch -p1
%pyproject_scm_init
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest --session-timeout=600

%files
%doc LICENSE README.*
%_bindir/%mod_name
%python3_sitelibdir/%mod_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 13 2026 Alexandr Shashkin <dutyrok@altlinux.org> 4.2.0-alt1
- Updated to 4.2.0.

* Fri Nov 06 2026 Alexandr Shashkin <dutyrok@altlinux.org> 4.1.0-alt1
- Updated to 4.1.0.

* Fri Jul 24 2026 Alexandr Shashkin <dutyrok@altlinux.org> 4.0.1-alt1
- Updated to 4.0.1.

* Wed Sep 03 2025 Alexandr Shashkin <dutyrok@altlinux.org> 3.1.0-alt1
- Updated to 3.1.0.

* Mon Oct 21 2024 Alexandr Shashkin <dutyrok@altlinux.org> 3.0.0-alt1
- Updated to 3.0.0.

* Fri Jun 28 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.7.0-alt1
- 2.6.0 -> 2.7.0.

* Thu May 30 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.6.0-alt1
- 2.5.0 -> 2.6.0.

* Thu May 02 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.5.0-alt1
- Initial build for ALT Sisyphus.

