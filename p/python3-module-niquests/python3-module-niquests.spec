%define pypi_name niquests
# online tests
%def_disable check

Name: python3-module-%pypi_name
Version: 3.21.3
Release: alt1

Summary: Simple, yet elegant, HTTP library (drop-in replacement for Requests)
License: Apache-2.0
Group: Development/Python3
Url: https://github.com/jawah/niquests

Vcs: https://github.com/jawah/niquests.git

Source: https://github.com/jawah/niquests/archive/v%version/%pypi_name-%version.tar.gz

BuildArch: noarch

Requires: python3(urllib3_future)

%filter_from_requires /niquests.packages/d
%filter_from_requires /wit_world/d
%filter_from_requires /pyodide/d
%add_python3_req_skip componentize_py_async_support componentize_py_types
%add_python3_req_skip js

BuildRequires(pre): rpm-build-python3
BuildRequires: python3(wheel) python3(hatchling)
%{?_enable_check:BuildRequires: python3(pytest)
BuildRequires: python3(charset_normalizer)
BuildRequires: python3(urllib3_future)
BuildRequires: python3(wassima)}

%description
Niquests is a simple, yet elegant, HTTP library for Python and a
drop-in replacement for Requests. It provides out-of-the-box support
for HTTP/2, HTTP/3 over QUIC, multiplexing, async/await, DNS over
HTTPS/QUIC/TLS, OCSP revocation checks, and OS truststore integration.

%prep
%setup -n %pypi_name-%version

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%python3_sitelibdir_noarch/%pypi_name/
%python3_sitelibdir_noarch/%{pyproject_distinfo %pypi_name}/
%doc README* LICENSE* HISTORY*

%changelog
* Fri Nov 27 2026 Yuri N. Sedunov <aris@altlinux.org> 3.21.3-alt1
- first build for Sisyphus

