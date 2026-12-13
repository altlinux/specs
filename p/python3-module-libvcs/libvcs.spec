%define _unpackaged_files_terminate_build 1
%define pypi_name libvcs
%define module_name %pypi_name
%def_with check

Name: python3-module-%pypi_name
Version: 0.48.0
Release: alt1

Summary: Lite, typed, pythonic utilities for git, svn, mercurial, etc
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/libvcs/
Vcs: https://github.com/vcs-python/libvcs
BuildArch: noarch

Source0: %name-%version.tar
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-macros-pyproject >= 0.3.0
BuildRequires: rpm-build-pyproject
%if_with check
BuildRequires: git
BuildRequires: subversion
BuildRequires: subversion-server-common
BuildRequires: mercurial
BuildRequires: python3-module-pytest-timeout
%endif
%pyproject_configure_pypi_package

# don't add requires found in the pytest plugin to the requirement list
%add_findreq_skiplist %python3_sitelibdir/%module_name/pytest_plugin.py

%description
libvcs is a lite, typed, pythonic tool box for detection and parsing of
URLs, commanding, and syncing with git, hg, and svn. Powers vcspull.

Key Features:
- URL Detection and Parsing: Validate and parse Git, Mercurial, and
  Subversion URLs.
- Command Abstraction: Interact with VCS systems through a Python API.
- Repository Synchronization: Clone and update repositories locally
  via Python API.
- py.test fixtures: Create temporary local repositories and working
  copies for testing for unit tests.

%prep
%setup
%autopatch -p1
%pyproject_setup_deps

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run -- bash -s <<-'ENDTESTS'
# Tests are hardcoded to load source files of this module from the src/. You
# can see that in the pyproject.toml file in the pytest settings section.
# test_process_death_during_native_checkout[git] races the supervisor: it
# reads /proc/<pid>/comm of the native checkout process right after the
# barrier, and in hasher the process is already gone before the read.
PYTHONPATH=src python3 -m pytest src/ tests/ \
	--session-timeout=600 \
	--deselect 'tests/sync/test_preservation_crash.py::test_process_death_during_native_checkout[git]'
ENDTESTS

%files
%doc README.md LICENSE
%python3_sitelibdir/%module_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sat Dec 12 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.48.0-alt1
- Updated to 0.48.0.

* Fri Sep 18 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.46.0-alt1
- Updated to 0.46.0.

* Tue Jul 14 2026 Andrey Kuzma <kuzmaav@altlinux.org> 0.45.1-alt1
- Updated to 0.45.1.

* Tue Mar 03 2026 Andrey Kuzma <kuzmaav@altlinux.org> 0.39.0-alt1
- Updated to 0.39.0.

* Wed Jan 28 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.38.6-alt1
- Updated to 0.38.6.

* Tue Dec 16 2025 Alexandr Shashkin <dutyrok@altlinux.org> 0.38.1-alt1
- Updated to 0.38.1.

* Wed Sep 10 2025 Alexandr Shashkin <dutyrok@altlinux.org> 0.36.0-alt1
- Initial build for ALT Sisyphus.
