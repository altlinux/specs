%define _unpackaged_files_terminate_build 1
%define pypi_name devpi-process
%define mod_name devpi_process

%def_with check

Name: python3-module-%pypi_name
Version: 1.3.4
Release: alt2
Summary: Programmatic API to create and use a devpi server process
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/devpi-process
Vcs: https://github.com/tox-dev/devpi-process
BuildArch: noarch
Source: %name-%version.tar
Patch: %name-%version-alt.patch
# requires pytest >= 9.1.1
%pyproject_configure_without_low_version pytest
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
Allows you to create devpi server process with indexes, and upload artifacts to
that programmatically.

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
%pyproject_run_pytest -ra tests

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 1.3.4-alt2
- Resynced deps to get Python requirement.

* Wed Nov 18 2026 Stanislav Levin <slev@altlinux.org> 1.3.4-alt1
- 1.3.2 -> 1.3.4

* Tue Oct 27 2026 Stanislav Levin <slev@altlinux.org> 1.3.2-alt1
- 1.3.1 -> 1.3.2

* Mon Oct 19 2026 Stanislav Levin <slev@altlinux.org> 1.3.1-alt1
- 1.3.0 -> 1.3.1

* Thu Oct 15 2026 Stanislav Levin <slev@altlinux.org> 1.3.0-alt1
- 1.2.0 -> 1.3.0

* Wed Aug 26 2026 Stanislav Levin <slev@altlinux.org> 1.2.0-alt1
- 1.1.1 -> 1.2.0

* Tue Mar 03 2026 Stanislav Levin <slev@altlinux.org> 1.1.1-alt1
- 1.1.0 -> 1.1.1.

* Wed Oct 29 2025 Stanislav Levin <slev@altlinux.org> 1.1.0-alt1
- 1.0.2 -> 1.1.0.

* Sun May 25 2025 Stanislav Levin <slev@altlinux.org> 1.0.2-alt2
- Fixed extra name used for pulling tests dependencies.

* Sat Dec 28 2024 Stanislav Levin <slev@altlinux.org> 1.0.2-alt1
- Initial build for Sisyphus.
