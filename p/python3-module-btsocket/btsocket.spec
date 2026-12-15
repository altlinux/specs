Name: python3-module-btsocket
Version: 0.3.1
Release: alt1

Summary: A Python library to interact with Bluez Bluetooth Management API on Linux.
License: MIT
Group: Development/Python
URL: https://pypi.org/project/btsocket
VCS: https://github.com/ukBaz/python-btsocket.git

Source0: %name-%version.tar
Source1: pyproject_deps.json

AutoReq: yes, nopython3
%pyproject_runtimedeps_metadata

BuildArch: noarch
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata

%description
%summary

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_unittest discover -v tests

%files
%python3_sitelibdir/btsocket
%python3_sitelibdir/btsocket-%version.dist-info

%changelog
* Tue Dec 15 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.3.1-alt1
- 0.3.1 released

* Fri Jul 05 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 0.3.0-alt1
- 0.3.0 released

* Thu Sep 15 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.2.0-alt1
- 0.2.0 released
