%define _unpackaged_files_terminate_build 1
%define pypi_name aiormq
%define mod_name aiormq

# tests require running amql broker
%def_without check

Name: python3-module-%pypi_name
Version: 7.2.8
Release: alt1

Summary: Pure python AMQP 0.9.1 asynchronous client library
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/aiormq/
Vcs: https://github.com/mosquito/aiormq

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch
# requires pamqp >= 5, sisyphus one (3.3.0) needs an update
# https://bugzilla.altlinux.org/61657
%pyproject_configure_without_low_version pamqp
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
%summary.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

# Set version instead of forgetful upstream
sed -i '/^version/s/= .*/= "%version"/' pyproject.toml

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
* Tue Dec 29 2026 Anton Zhukharev <ancieg@altlinux.org> 7.2.8-alt1
- Updated to 7.2.8.

* Tue Dec 22 2026 Anton Zhukharev <ancieg@altlinux.org> 7.2.6-alt1
- Updated to 7.2.6.

* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 7.2.5-alt2
- Resynced deps to get Python requirement.

* Mon Nov 02 2026 Anton Zhukharev <ancieg@altlinux.org> 7.2.5-alt1
- Updated to 7.2.5.

* Fri Oct 30 2026 Anton Zhukharev <ancieg@altlinux.org> 7.2.4-alt1
- Updated to 7.2.4.

* Tue Jul 14 2026 Anton Zhukharev <ancieg@altlinux.org> 7.0.0-alt1
- Updated to 7.0.0.

* Mon Mar 23 2026 Anton Zhukharev <ancieg@altlinux.org> 6.9.4-alt1
- Updated to 6.9.4.

* Wed Mar 18 2026 Anton Zhukharev <ancieg@altlinux.org> 6.9.3-alt1
- Updated to 6.9.3.

* Fri Feb 20 2026 Anton Zhukharev <ancieg@altlinux.org> 6.9.2-alt1
- Updated to 6.9.2.

* Sun Oct 13 2024 Anton Zhukharev <ancieg@altlinux.org> 6.8.1-alt1
- Updated to 6.8.1.

* Wed Feb 07 2024 Anton Zhukharev <ancieg@altlinux.org> 6.8.0-alt1
- Updated to 6.8.0.

* Wed Sep 06 2023 Anton Zhukharev <ancieg@altlinux.org> 6.7.7-alt1
- Updated to 6.7.7.

* Thu May 11 2023 Anton Zhukharev <ancieg@altlinux.org> 6.7.4-alt1
- Initial build for ALT Sisyphus.
