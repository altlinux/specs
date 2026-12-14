Name: python3-module-pykodi
Version: 0.8.0
Release: alt1

Summary: Python interface for Kodi
License: BSD
Group: Development/Python
URL: https://pypi.org/project/pykodi
VCS: https://github.com/OnFreund/PyKodi

Source0: %name-%version.tar
Source1: pyproject_deps.json

AutoReq: yes, nopython3
%pyproject_runtimedeps_metadata

BuildArch: noarch
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata
%pyproject_builddeps_check

%description
%summary

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
%pyproject_deps_resync_check_pipreqfile requirements_test.txt

%build
%pyproject_build

%install
%pyproject_install

%check
# aiohttp 3.14 changed exception message formats; these two tests assert on
# the old message internals, the errors themselves are still raised correctly.
%pyproject_run_pytest \
    --deselect tests/test_auth.py::test_unknown_host_with_401 \
    --deselect tests/test_connect.py::test_rejected_handshake_does_not_show_login

%files
%python3_sitelibdir/pykodi
%python3_sitelibdir/pykodi-%version.dist-info

%changelog
* Mon Dec 14 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.8.0-alt1
- 0.8.0 released

* Mon Dec 07 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.7.0-alt1
- 0.7.0 released

* Wed Dec 02 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.5.0-alt2
- deselect 2 tests asserting on aiohttp < 3.14 exception message internals

* Mon Nov 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.5.0-alt1
- 0.5.0 released

* Mon Nov 23 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.4.0-alt2
- fixed tests for jsonrpc-async >= 2.2.0

* Thu Nov 19 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.4.0-alt1
- 0.4.0 released

* Mon Nov 09 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.3.0-alt1
- 0.3.0 released

* Mon Mar 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.2.7-alt3
- revert unsolicited packaging changes

* Wed Mar 25 2026 Grigory Ustinov <grenka@altlinux.org> 0.2.7-alt2.1
- Demodernized packaging.

* Tue Oct 28 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 0.2.7-alt2
- v0.2.7-1-gd7c605c

* Thu Feb 10 2022 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.2.7-alt1
- 0.2.7 released

* Mon Oct 04 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.2.6-alt1
- 0.2.6 released

* Tue Apr 13 2021 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.2.5-alt1
- 0.2.5 released

* Mon Nov 23 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.2.1-alt1
- 0.2.1 released

* Mon Sep 21 2020 Sergey Bolshakov <sbolshakov@altlinux.ru> 0.2.0-alt1
- initial
