Name: python3-module-unicode-rbnf
Version: 2.5.2
Release: alt1

Summary: Pure-python RBNF
License: MIT
Group: Development/Python
URL: https://pypi.org/project/unicode-rbnf
VCS: https://github.com/rhasspy/unicode-rbnf

Source0: %name-%version.tar
Source1: pyproject_deps.json

Autoreq: yes, nopython3
%pyproject_runtimedeps_metadata

BuildArch: noarch
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
%pyproject_builddeps_metadata
%pyproject_builddeps_check

%description
A pure Python implementation of ICU's rule-based number format engine

%prep
%setup
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
%pyproject_deps_resync_check_pipreqfile requirements_dev.txt

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -o addopts= tests

%files
%python3_sitelibdir/unicode_rbnf
%python3_sitelibdir/unicode_rbnf-%version.dist-info

%changelog
* Tue Dec 01 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.5.2-alt1
- 2.5.2 released

* Fri Nov 20 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.5.1-alt1
- 2.5.1 released

* Tue Nov 17 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.5.0-alt1
- 2.5.0 released

* Wed Oct 07 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.4.1-alt1
- 2.4.1 released

* Mon Mar 30 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 2.4.0-alt2
- revert unsolicited packaging changes

* Wed Mar 25 2026 Grigory Ustinov <grenka@altlinux.org> 2.4.0-alt1.1
- Demodernized packaging.

* Wed Oct 15 2025 Sergey Bolshakov <sbolshakov@altlinux.org> 2.4.0-alt1
- 2.4.0 released

* Thu Jul 04 2024 Sergey Bolshakov <sbolshakov@altlinux.org> 1.1.0-alt1
- 1.1.0 released

* Fri Jan 19 2024 Sergey Bolshakov <sbolshakov@altlinux.ru> 1.0.0-alt1
- 1.0.0 released
