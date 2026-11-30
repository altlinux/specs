%define _unpackaged_files_terminate_build 1
%define pypi_name hatchling
%define mod_name %pypi_name

Name: python3-module-%pypi_name
Version: 1.33.0
Release: alt2
Summary: Modern, extensible Python build backend
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/hatchling
VCS: https://github.com/pypa/hatch
BuildArch: noarch
Source: %name-%version.tar
Patch: %name-%version-alt.patch
%pyproject_configure_without_autodiscovery
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
%summary.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
# Requires Internet, see tests/downstream/integrate.py

%files
%_bindir/hatchling
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 1.33.0-alt2
- Resynced deps to get Python requirement.

* Fri Nov 13 2026 Stanislav Levin <slev@altlinux.org> 1.33.0-alt1
- 1.32.4 -> 1.33.0

* Thu Oct 01 2026 Stanislav Levin <slev@altlinux.org> 1.32.4-alt1
- 1.32.0 -> 1.32.4

* Tue Aug 18 2026 Stanislav Levin <slev@altlinux.org> 1.32.0-alt1
- 1.31.0 -> 1.32.0

* Wed Jul 08 2026 Stanislav Levin <slev@altlinux.org> 1.31.0-alt1
- 1.30.1 -> 1.31.0

* Tue Jun 02 2026 Stanislav Levin <slev@altlinux.org> 1.30.1-alt1
- 1.29.0 -> 1.30.1

* Tue Feb 24 2026 Stanislav Levin <slev@altlinux.org> 1.29.0-alt1
- 1.28.0 -> 1.29.0.

* Thu Nov 27 2025 Stanislav Levin <slev@altlinux.org> 1.28.0-alt1
- 1.27.0 -> 1.28.0.

* Mon Dec 16 2024 Stanislav Levin <slev@altlinux.org> 1.27.0-alt1
- 1.26.3 -> 1.27.0.

* Wed Nov 13 2024 Stanislav Levin <slev@altlinux.org> 1.26.3-alt1
- 1.26.1 -> 1.26.3.

* Mon Nov 11 2024 Stanislav Levin <slev@altlinux.org> 1.26.1-alt1
- 1.25.0 -> 1.26.1.

* Mon Jun 24 2024 Stanislav Levin <slev@altlinux.org> 1.25.0-alt1
- 1.24.2 -> 1.25.0.

* Mon Apr 22 2024 Stanislav Levin <slev@altlinux.org> 1.24.2-alt1
- 1.24.1 -> 1.24.2.

* Thu Apr 18 2024 Stanislav Levin <slev@altlinux.org> 1.24.1-alt1
- 1.24.0 -> 1.24.1.

* Tue Apr 16 2024 Stanislav Levin <slev@altlinux.org> 1.24.0-alt1
- 1.23.0 -> 1.24.0.

* Mon Apr 15 2024 Stanislav Levin <slev@altlinux.org> 1.23.0-alt1
- 1.22.5 -> 1.23.0.

* Fri Apr 05 2024 Stanislav Levin <slev@altlinux.org> 1.22.5-alt1
- 1.22.4 -> 1.22.5.

* Tue Mar 26 2024 Stanislav Levin <slev@altlinux.org> 1.22.4-alt1
- 1.22.3 -> 1.22.4.

* Tue Mar 19 2024 Stanislav Levin <slev@altlinux.org> 1.22.3-alt1
- 1.22.2 -> 1.22.3.

* Mon Mar 18 2024 Stanislav Levin <slev@altlinux.org> 1.22.2-alt1
- 1.21.1 -> 1.22.2.

* Wed Feb 21 2024 Stanislav Levin <slev@altlinux.org> 1.21.1-alt1
- 1.21.0 -> 1.21.1.

* Wed Dec 20 2023 Stanislav Levin <slev@altlinux.org> 1.21.0-alt1
- 1.18.0 -> 1.21.0.

* Tue Jun 13 2023 Stanislav Levin <slev@altlinux.org> 1.18.0-alt1
- 1.17.0 -> 1.18.0.

* Fri May 12 2023 Stanislav Levin <slev@altlinux.org> 1.17.0-alt1
- 1.16.0 -> 1.17.0.

* Thu May 11 2023 Stanislav Levin <slev@altlinux.org> 1.16.0-alt1
- 1.15.0 -> 1.16.0.

* Wed May 10 2023 Stanislav Levin <slev@altlinux.org> 1.15.0-alt1
- 1.14.1 -> 1.15.0.

* Tue Apr 25 2023 Stanislav Levin <slev@altlinux.org> 1.14.1-alt1
- 1.14.0 -> 1.14.1.

* Tue Apr 18 2023 Stanislav Levin <slev@altlinux.org> 1.14.0-alt1
- 1.13.0 -> 1.14.0.

* Mon Feb 20 2023 Stanislav Levin <slev@altlinux.org> 1.13.0-alt1
- 1.12.2 -> 1.13.0.

* Tue Jan 24 2023 Stanislav Levin <slev@altlinux.org> 1.12.2-alt1
- 1.11.1 -> 1.12.2.

* Wed Oct 19 2022 Stanislav Levin <slev@altlinux.org> 1.11.1-alt1
- 1.11.0 -> 1.11.1.

* Mon Oct 10 2022 Stanislav Levin <slev@altlinux.org> 1.11.0-alt1
- 1.10.0 -> 1.11.0.

* Mon Sep 19 2022 Stanislav Levin <slev@altlinux.org> 1.10.0-alt1
- 1.9.0 -> 1.10.0.

* Mon Sep 12 2022 Stanislav Levin <slev@altlinux.org> 1.9.0-alt1
- 1.8.1 -> 1.9.0.

* Thu Aug 25 2022 Stanislav Levin <slev@altlinux.org> 1.8.1-alt1
- 1.8.0 -> 1.8.1.

* Tue Aug 16 2022 Stanislav Levin <slev@altlinux.org> 1.8.0-alt1
- 1.7.1 -> 1.8.0.

* Mon Aug 15 2022 Stanislav Levin <slev@altlinux.org> 1.7.1-alt1
- 0.22.0 -> 1.7.1.

* Mon Apr 04 2022 Stanislav Levin <slev@altlinux.org> 0.22.0-alt1
- Initial build for Sisyphus.
