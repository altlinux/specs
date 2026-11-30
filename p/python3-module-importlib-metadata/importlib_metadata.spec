%define _unpackaged_files_terminate_build 1
%define pypi_name importlib-metadata
%define mod_name importlib_metadata

%def_with check

Name: python3-module-%pypi_name
Version: 10.2.0
Release: alt2
Summary: Library to access the metadata for a Python package
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/importlib-metadata/
VCS: https://github.com/python/importlib_metadata.git
BuildArch: noarch
Source: %name-%version.tar
Patch: %name-%version-alt.patch
# legacy, still used
%py3_provides %pypi_name
Provides: python3-module-importlib_metadata = %EVR
Obsoletes: python3-module-importlib_metadata <= 1.5.0-alt1
# pytest-perf is not packaged and perf tests are skipped anyway
%pyproject_configure_with_check_filter pytest-perf
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%if_with check
# internal CPython's test package
BuildRequires: python3(test)
%endif

%description
Library to access the metadata for a Python package.

This package supplies third-party access to the functionality of
importlib.metadata including improvements added to subsequent Python versions.

New features are introduced in this third-party library and later merged into
CPython.

%prep
%setup
%patch -p1
%pyproject_scm_init
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
# skip doctest due to incompatibility of this project with pytest < 9.2
%{expand:%(%__python3 -c 'import pytest; pytest.version_tuple < (9, 2) and print("%%define skip_doctest 1")')}
%pyproject_run_pytest -vra --ignore exercises.py %{?skip_doctest:-o=addopts=}

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 10.2.0-alt2
- Resynced deps to get Python requirement.

* Tue Nov 10 2026 Stanislav Levin <slev@altlinux.org> 10.2.0-alt1
- 10.1.0 -> 10.2.0

* Mon Oct 26 2026 Stanislav Levin <slev@altlinux.org> 10.1.0-alt1
- 9.1.0 -> 10.1.0

* Fri Oct 23 2026 Stanislav Levin <slev@altlinux.org> 9.1.0-alt1
- 9.0.1 -> 9.1.0

* Mon Aug 31 2026 Stanislav Levin <slev@altlinux.org> 9.0.1-alt1
- 9.0.0 -> 9.0.1

* Fri Mar 20 2026 Stanislav Levin <slev@altlinux.org> 9.0.0-alt1
- 8.7.1 -> 9.0.0.

* Mon Dec 22 2025 Stanislav Levin <slev@altlinux.org> 8.7.1-alt1
- 8.7.0 -> 8.7.1.

* Tue May 13 2025 Stanislav Levin <slev@altlinux.org> 8.7.0-alt1
- 8.6.1 -> 8.7.0.

* Tue Jan 21 2025 Stanislav Levin <slev@altlinux.org> 8.6.1-alt1
- 8.5.0 -> 8.6.1.

* Thu Sep 12 2024 Stanislav Levin <slev@altlinux.org> 8.5.0-alt1
- 8.4.0 -> 8.5.0.

* Wed Aug 21 2024 Stanislav Levin <slev@altlinux.org> 8.4.0-alt1
- 8.3.0 -> 8.4.0.

* Tue Aug 20 2024 Stanislav Levin <slev@altlinux.org> 8.3.0-alt1
- 8.2.0 -> 8.3.0.

* Thu Jul 25 2024 Stanislav Levin <slev@altlinux.org> 8.2.0-alt1
- 8.1.0 -> 8.2.0.

* Wed Jul 24 2024 Stanislav Levin <slev@altlinux.org> 8.1.0-alt1
- 8.0.0 -> 8.1.0.

* Wed Jun 26 2024 Stanislav Levin <slev@altlinux.org> 8.0.0-alt1
- 7.2.1 -> 8.0.0.

* Mon Jun 24 2024 Stanislav Levin <slev@altlinux.org> 7.2.1-alt1
- 7.2.0 -> 7.2.1.

* Fri Jun 21 2024 Stanislav Levin <slev@altlinux.org> 7.2.0-alt1
- 7.1.0 -> 7.2.0.

* Thu Mar 21 2024 Stanislav Levin <slev@altlinux.org> 7.1.0-alt1
- 7.0.2 -> 7.1.0.

* Mon Mar 11 2024 Stanislav Levin <slev@altlinux.org> 7.0.2-alt1
- 7.0.1 -> 7.0.2.

* Mon Dec 25 2023 Stanislav Levin <slev@altlinux.org> 7.0.1-alt1
- 7.0.0 -> 7.0.1.

* Fri Dec 08 2023 Stanislav Levin <slev@altlinux.org> 7.0.0-alt1
- 6.8.0 -> 7.0.0.

* Wed Jul 19 2023 Stanislav Levin <slev@altlinux.org> 6.8.0-alt1
- 6.7.0 -> 6.8.0.

* Tue Jun 20 2023 Stanislav Levin <slev@altlinux.org> 6.7.0-alt1
- 6.6.0 -> 6.7.0.

* Tue Apr 25 2023 Stanislav Levin <slev@altlinux.org> 6.6.0-alt1
- 6.5.0 -> 6.6.0.

* Tue Apr 18 2023 Stanislav Levin <slev@altlinux.org> 6.5.0-alt1
- 6.0.0 -> 6.5.0.

* Fri Jan 27 2023 Stanislav Levin <slev@altlinux.org> 6.0.0-alt1
- 5.1.0 -> 6.0.0.

* Fri Nov 25 2022 Stanislav Levin <slev@altlinux.org> 5.1.0-alt1
- 5.0.0 -> 5.1.0.

* Fri Oct 07 2022 Stanislav Levin <slev@altlinux.org> 5.0.0-alt1
- 4.12.0 -> 5.0.0.

* Wed Aug 10 2022 Stanislav Levin <slev@altlinux.org> 4.12.0-alt1
- 4.11.3 -> 4.12.0.

* Mon Mar 21 2022 Stanislav Levin <slev@altlinux.org> 4.11.3-alt1
- 4.11.2 -> 4.11.3.

* Fri Mar 04 2022 Stanislav Levin <slev@altlinux.org> 4.11.2-alt1
- 4.11.1 -> 4.11.2.

* Tue Feb 22 2022 Stanislav Levin <slev@altlinux.org> 4.11.1-alt1
- 4.10.1 -> 4.11.1.

* Wed Jan 19 2022 Stanislav Levin <slev@altlinux.org> 4.10.1-alt1
- 4.8.1 -> 4.10.1.

* Tue Nov 23 2021 Stanislav Levin <slev@altlinux.org> 4.8.1-alt2
- Obsoleted importlib_metadata (closes: #41400).

* Wed Sep 29 2021 Stanislav Levin <slev@altlinux.org> 4.8.1-alt1
- 4.6.1 -> 4.8.1.

* Tue Jul 20 2021 Stanislav Levin <slev@altlinux.org> 4.6.1-alt1
- 1.5.0 -> 4.6.1 (restored for features from Python 3.10).

* Wed Feb 12 2020 Stanislav Levin <slev@altlinux.org> 1.5.0-alt1
- 1.3.0 -> 1.5.0.
- Moved Python3 subpackage to its own package.

* Mon Dec 16 2019 Stanislav Levin <slev@altlinux.org> 1.3.0-alt1
- 0.23 -> 1.3.0.

* Fri Sep 27 2019 Stanislav Levin <slev@altlinux.org> 0.23-alt1
- 0.19 -> 0.23.

* Tue Aug 13 2019 Stanislav Levin <slev@altlinux.org> 0.19-alt1
- 0.17 -> 0.19.

* Wed Jun 05 2019 Stanislav Levin <slev@altlinux.org> 0.17-alt1
- 0.11 -> 0.17.

* Tue May 14 2019 Stanislav Levin <slev@altlinux.org> 0.11-alt1
- 0.9 -> 0.11.

* Mon Apr 22 2019 Stanislav Levin <slev@altlinux.org> 0.9-alt1
- 0.8 -> 0.9.
- Fixed testing.

* Fri Jan 25 2019 Stanislav Levin <slev@altlinux.org> 0.8-alt1
- Initial build.
