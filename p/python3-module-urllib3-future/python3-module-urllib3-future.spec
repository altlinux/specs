%define pypi_name urllib3_future
%define modname urllib3-future
%define _name urllib3.future

# online / heavy integration tests
%def_disable check

Name: python3-module-%modname
Version: 2.25.909
Release: alt1

Summary: Powerful HTTP 1.1, 2, and 3 client for Python
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/urllib3-future/

Vcs: https://github.com/jawah/urllib3.future.git

Source: https://github.com/jawah/urllib3.future/archive/%version/%pypi_name-%version.tar.gz

#Conflicts: python3-module-urllib3
#Obsoletes: python3-module-urllib3
#Provides: python3-module-urllib3 = %EVR

BuildArch: noarch

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(h11) python3(jh2) python3(qh3)}

%description
urllib3.future is a powerful, user-friendly HTTP client for Python
supporting HTTP/1.1, HTTP/2, and HTTP/3 with automatic protocol
negotiation, multiplexing, connection pooling, and post-quantum TLS.

%prep
%setup -n %_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%python3_sitelibdir_noarch/%pypi_name/
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}/
%exclude %python3_sitelibdir_noarch/urllib3_future.pth
%exclude %python3_sitelibdir_noarch/urllib3/
%doc README* CHANGES*

%changelog
* Wed Dec 09 2026 Yuri N. Sedunov <aris@altlinux.org> 2.25.909-alt1
- 2.25.909

* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 2.25.907-alt1
- first build for Sisyphus



