%define _unpackaged_files_terminate_build 1
%define pypi_name pipx
%define mod_name pipx

# tests require running pypi-server
%def_without check

Name: python3-module-%pypi_name
Version: 1.18.13
Release: alt2

Summary: Install and Run Python Applications in Isolated Environments
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/pipx/
Vcs: https://github.com/pypa/pipx

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch
# requires filelock >= 4.2, sisyphus one (3.25.2) needs an update
%pyproject_configure_without_low_version filelock
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
%summary.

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
%pyproject_run_pytest -vra

%files
%_bindir/pipx
%_man1dir/pipx.1*
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 1.18.13-alt2
- Resynced deps to get Python requirement.

* Thu Nov 05 2026 Anton Zhukharev <ancieg@altlinux.org> 1.18.13-alt1
- Updated to 1.18.13.

* Fri Oct 30 2026 Anton Zhukharev <ancieg@altlinux.org> 1.18.10-alt1
- Updated to 1.18.10.

* Wed Sep 30 2026 Anton Zhukharev <ancieg@altlinux.org> 1.17.8-alt1
- Updated to 1.17.8.

* Wed Sep 23 2026 Anton Zhukharev <ancieg@altlinux.org> 1.17.6-alt1
- Updated to 1.17.6.

* Tue Aug 11 2026 Anton Zhukharev <ancieg@altlinux.org> 1.16.6-alt1
- Updated to 1.16.6.

* Wed Jul 29 2026 Anton Zhukharev <ancieg@altlinux.org> 1.16.5-alt1
- Updated to 1.16.5.

* Mon Jul 27 2026 Anton Zhukharev <ancieg@altlinux.org> 1.16.3-alt1
- Updated to 1.16.3.

* Thu Jul 23 2026 Anton Zhukharev <ancieg@altlinux.org> 1.16.2-alt1
- Updated to 1.16.2.

* Tue Jul 21 2026 Anton Zhukharev <ancieg@altlinux.org> 1.16.1-alt1
- Updated to 1.16.1.

* Mon Jul 06 2026 Anton Zhukharev <ancieg@altlinux.org> 1.15.0-alt1
- Updated to 1.15.0.

* Tue Mar 31 2026 Anton Zhukharev <ancieg@altlinux.org> 1.11.1-alt1
- Updated to 1.11.1.

* Tue Mar 24 2026 Anton Zhukharev <ancieg@altlinux.org> 1.11.0-alt1
- Updated to 1.11.0.

* Mon Mar 23 2026 Anton Zhukharev <ancieg@altlinux.org> 1.10.1-alt1
- Updated to 1.10.1.

* Thu Mar 19 2026 Anton Zhukharev <ancieg@altlinux.org> 1.10.0-alt1
- Updated to 1.10.0.

* Wed Mar 18 2026 Anton Zhukharev <ancieg@altlinux.org> 1.9.0-alt1
- Updated to 1.9.0.

* Tue Dec 23 2025 Anton Zhukharev <ancieg@altlinux.org> 1.8.0-alt1
- Updated to 1.8.0.

* Tue Feb 04 2025 Anton Zhukharev <ancieg@altlinux.org> 1.7.1-alt1
- Updated to 1.7.1.

* Fri Jun 07 2024 Ajrat Makhmutov <rauty@altlinux.org> 1.6.0-alt1
- Updated to 1.6.0.

* Mon Apr 01 2024 Anton Zhukharev <ancieg@altlinux.org> 1.5.0-alt1
- Updated to 1.5.0.

* Wed Feb 07 2024 Anton Zhukharev <ancieg@altlinux.org> 1.4.3-alt1
- Updated to 1.4.3.

* Tue Jan 09 2024 Anton Zhukharev <ancieg@altlinux.org> 1.4.1-alt1
- Updated to 1.4.1.

* Fri Dec 29 2023 Anton Zhukharev <ancieg@altlinux.org> 1.4.0-alt1
- Updated to 1.4.0.

* Thu Dec 07 2023 Anton Zhukharev <ancieg@altlinux.org> 1.3.3-alt1
- Updated to 1.3.3.

* Thu Nov 23 2023 Anton Zhukharev <ancieg@altlinux.org> 1.2.1-alt1
- Built for ALT Sisyphus.
