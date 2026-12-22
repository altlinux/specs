%define _unpackaged_files_terminate_build 1
%define pypi_name dramatiq
%define mod_name dramatiq

# tests require rabbitmq, redis, prometheus running services
%def_without check

Name: python3-module-%pypi_name
Version: 2.2.1
Release: alt1

Summary: A fast and reliable distributed task processing library for Python 3
License: GPL-3.0 or LGPL-3.0
Group: Development/Python3
Url: https://pypi.org/project/dramatiq/
Vcs: https://github.com/Bogdanp/dramatiq

BuildArch: noarch

Source0: %name-%version.tar
Patch0: %name-%version-alt.patch

%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%pyproject_configure_pypi_subpackage all
%pyproject_configure_pypi_subpackage gevent
%pyproject_configure_pypi_subpackage memcached
%pyproject_configure_pypi_subpackage prometheus
%pyproject_configure_pypi_subpackage rabbitmq
%pyproject_configure_pypi_subpackage redis
%pyproject_configure_pypi_subpackage watch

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
%pyproject_run_pytest -vra

%files
%_bindir/dramatiq
%_bindir/dramatiq-gevent
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Tue Dec 22 2026 Anton Zhukharev <ancieg@altlinux.org> 2.2.1-alt1
- Updated to 2.2.1.

* Tue Jul 21 2026 Anton Zhukharev <ancieg@altlinux.org> 2.2.0-alt1
- Updated to 2.2.0.

* Wed Mar 18 2026 Anton Zhukharev <ancieg@altlinux.org> 2.1.0-alt1
- Updated to 2.1.0.

* Wed Jul 16 2025 Anton Zhukharev <ancieg@altlinux.org> 1.18.0-alt1
- Updated to 1.18.0.

* Mon Mar 24 2025 Anton Zhukharev <ancieg@altlinux.org> 1.17.1-alt1
- Updated to 1.17.1.

* Thu May 16 2024 Anton Zhukharev <ancieg@altlinux.org> 1.17.0-alt1
- Updated to 1.17.0.

* Fri Feb 09 2024 Anton Zhukharev <ancieg@altlinux.org> 1.16.0-alt1
- Updated to 1.16.0.

* Thu Nov 02 2023 Anton Zhukharev <ancieg@altlinux.org> 1.15.0-alt1
- Updated to 1.15.0.

* Tue Mar 28 2023 Anton Zhukharev <ancieg@altlinux.org> 1.14.2-alt1
- New version.

* Wed Oct 05 2022 Anton Zhukharev <ancieg@altlinux.org> 1.13.0-alt1
- initial build for Sisyphus
