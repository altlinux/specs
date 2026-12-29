%define _unpackaged_files_terminate_build 1
%define pypi_name aio-pika
%define mod_name aio_pika

# tests require running broker service
%def_without check

Name: python3-module-%pypi_name
Version: 10.2.8
Release: alt1

Summary: AMQP 0.9 client designed for asyncio and humans
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/aio-pika/
Vcs: https://github.com/mosquito/aio-pika

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0

%description
A wrapper around aiormq for asyncio and humans.

Features:
* Completely asynchronous API.
* Object oriented API.
* Transparent auto-reconnects with complete state recovery with connect_robust
  (e.g. declared queues or exchanges, consuming state and bindings).
* Python 3.10+ compatible.
* Transparent publisher confirms support.
* Transactions support.
* Completely type-hints coverage.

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
* Tue Dec 29 2026 Anton Zhukharev <ancieg@altlinux.org> 10.2.8-alt1
- Updated to 10.2.8.

* Wed Dec 23 2026 Anton Zhukharev <ancieg@altlinux.org> 10.2.7-alt1
- Updated to 10.2.7.

* Tue Dec 22 2026 Anton Zhukharev <ancieg@altlinux.org> 10.2.6-alt1
- Updated to 10.2.6.

* Mon Nov 23 2026 Stanislav Levin <slev@altlinux.org> 10.2.2-alt2
- Resynced deps to get Python requirement.

* Mon Nov 02 2026 Anton Zhukharev <ancieg@altlinux.org> 10.2.2-alt1
- Updated to 10.2.2.

* Fri Oct 30 2026 Anton Zhukharev <ancieg@altlinux.org> 10.2.1-alt1
- Updated to 10.2.1.

* Tue Jul 14 2026 Anton Zhukharev <ancieg@altlinux.org> 10.0.1-alt1
- Updated to 10.0.1.

* Mon Mar 23 2026 Anton Zhukharev <ancieg@altlinux.org> 9.6.2-alt1
- Updated to 9.6.2.

* Wed Mar 18 2026 Anton Zhukharev <ancieg@altlinux.org> 9.6.1-alt1
- Updated to 9.6.1.

* Fri Feb 20 2026 Anton Zhukharev <ancieg@altlinux.org> 9.5.8-alt1
- Updated to 9.5.8.

* Mon Mar 24 2025 Anton Zhukharev <ancieg@altlinux.org> 9.5.5-alt1
- Updated to 9.5.5.

* Sun Oct 13 2024 Anton Zhukharev <ancieg@altlinux.org> 9.4.3-alt1
- Updated to 9.4.3.

* Mon Jul 08 2024 Anton Zhukharev <ancieg@altlinux.org> 9.4.2-alt1
- Updated to 9.4.2.

* Mon Apr 01 2024 Anton Zhukharev <ancieg@altlinux.org> 9.4.1-alt1
- Updated to 9.4.1.

* Wed Feb 07 2024 Anton Zhukharev <ancieg@altlinux.org> 9.4.0-alt1
- Updated to 9.4.0.

* Wed Dec 27 2023 Anton Zhukharev <ancieg@altlinux.org> 9.3.1-alt1
- Updated to 9.3.1.

* Tue Sep 26 2023 Anton Zhukharev <ancieg@altlinux.org> 9.3.0-alt1
- Updated to 9.3.0.

* Wed Sep 06 2023 Anton Zhukharev <ancieg@altlinux.org> 9.2.2-alt1
- Updated to 9.2.2.

* Thu Aug 03 2023 Anton Zhukharev <ancieg@altlinux.org> 9.2.0-alt1
- Updated to 9.2.0.

* Thu May 11 2023 Anton Zhukharev <ancieg@altlinux.org> 9.0.5-alt1
- Initial build for ALT Sisyphus.
