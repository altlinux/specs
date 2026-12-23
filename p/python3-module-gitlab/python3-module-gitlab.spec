%define _unpackaged_files_terminate_build 1
%define module_name gitlab
%define pypi_name python-gitlab
%def_with check

Name: python3-module-%module_name
Version: 9.1.0
Release: alt1
Summary: A python wrapper for the GitLab API
License: LGPL-3.0
Group: Development/Python3
Url: https://pypi.org/project/python-gitlab
VCS: https://github.com/python-gitlab/python-gitlab

Source: %name-%version.tar

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(setuptools)
BuildRequires: python3(wheel)

%if_with check
BuildRequires: python3(gql)
BuildRequires: python3(httpx)
BuildRequires: python3(respx)
BuildRequires: python3(responses)
BuildRequires: python3(requests)
BuildRequires: python3(requests_toolbelt)
BuildRequires: python3(pytest)
BuildRequires: python3(trio)
%endif

Conflicts: gitlab

%py3_provides %pypi_name
Provides: python3-module-%{pep503_name %pypi_name} = %EVR

%description
Python package providing access to the GitLab server API.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
rm -rv tests/{install,functional,smoke}
%pyproject_run_pytest

%files
%_bindir/%module_name
%python3_sitelibdir/%module_name
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Wed Dec 23 2026 Alexander Makeenkov <amakeenk@altlinux.org> 9.1.0-alt1
- Updated to version 9.1.0.

* Fri Dec 04 2026 Alexander Makeenkov <amakeenk@altlinux.org> 9.0.1-alt1
- Updated to version 9.0.1.

* Tue Sep 29 2026 Alexander Makeenkov <amakeenk@altlinux.org> 8.6.0-alt1
- Updated to version 8.6.0.

* Thu Jul 30 2026 Alexander Makeenkov <amakeenk@altlinux.org> 8.5.0-alt1
- Updated to version 8.5.0.

* Thu May 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 8.4.0-alt1
- Updated to version 8.4.0.

* Wed Apr 29 2026 Egor Ignatov <egori@altlinux.org> 8.3.0-alt1
- New version 8.3.0.

* Wed Apr 08 2026 Egor Ignatov <egori@altlinux.org> 8.2.0-alt1
- Updated to version 8.2.0.

* Sun Mar 08 2026 Alexander Makeenkov <amakeenk@altlinux.org> 8.1.0-alt1
- Updated to version 8.1.0.

* Wed Jan 28 2026 Alexander Makeenkov <amakeenk@altlinux.org> 8.0.0-alt1
- Updated to version 8.0.0.

* Sun Jan 18 2026 Alexander Makeenkov <amakeenk@altlinux.org> 7.1.0-alt1
- Updated to version 7.1.0.

* Sat Nov 01 2025 Alexander Makeenkov <amakeenk@altlinux.org> 7.0.0-alt1
- Updated to version 7.0.0.

* Thu Oct 30 2025 Stanislav Levin <slev@altlinux.org> 6.2.0-alt2
- NMU: fixed FTBFS (aiohttp 3.13.2).

* Sun Aug 10 2025 Alexander Makeenkov <amakeenk@altlinux.org> 6.2.0-alt1
- Updated to version 6.2.0.

* Thu Jun 19 2025 Alexander Makeenkov <amakeenk@altlinux.org> 6.0.0-alt1
- Updated to version 6.0.0.

* Mon Feb 17 2025 Alexander Makeenkov <amakeenk@altlinux.org> 5.6.0-alt1
- Updated to version 5.6.0.

* Tue Jan 07 2025 Alexander Makeenkov <amakeenk@altlinux.org> 5.3.1-alt1
- Updated to version 5.3.1.

* Sat Dec 28 2024 Alexander Makeenkov <amakeenk@altlinux.org> 5.3.0-alt1
- Updated to version 5.3.0.

* Wed Dec 25 2024 Alexander Makeenkov <amakeenk@altlinux.org> 5.2.0-alt2
- Added conflict with gitlab package.

* Sat Dec 21 2024 Alexander Makeenkov <amakeenk@altlinux.org> 5.2.0-alt1
- Updated to version 5.2.0.

* Sat Jan 20 2024 Alexander Makeenkov <amakeenk@altlinux.org> 4.4.0-alt1
- Updated to version 4.4.0.

* Thu Dec 28 2023 Alexander Makeenkov <amakeenk@altlinux.org> 4.3.0-alt1
- Updated to version 4.3.0.

* Thu Dec 21 2023 Alexander Makeenkov <amakeenk@altlinux.org> 4.2.0-alt1
- Updated to version 4.2.0.

* Thu Mar 09 2023 Alexander Makeenkov <amakeenk@altlinux.org> 3.13.0-alt2
- Disabled tests

* Wed Feb 08 2023 Alexander Makeenkov <amakeenk@altlinux.org> 3.13.0-alt1
- Updated to version 3.13.0

* Wed Jan 25 2023 Alexander Makeenkov <amakeenk@altlinux.org> 3.12.0-alt1
- Updated to version 3.12.0
- Enabled tests

* Tue Jul 26 2022 Alexander Makeenkov <amakeenk@altlinux.org> 3.6.0-alt1
- Initial build for ALT
