%define pypi_name aiohttp_client_middlewares

Name: python3-module-aiohttp-client-middlewares
Version: 0.2.0
Release: alt1

Summary: Reusable client middlewares for aiohttp

License: Apache-2.0
Group: Development/Python3
URL: https://github.com/aio-libs/aiohttp-client-middlewares
# Source-url: %__pypi_url %pypi_name
Source: %name-%version.tar

BuildArch: noarch
BuildRequires(pre): rpm-macros-python3
BuildRequires: rpm-build-python3
BuildRequires: python3-module-setuptools python3-module-wheel
BuildRequires: python3-module-aiohttp python3-module-yarl
BuildRequires: python3-module-pytest python3-module-pytest-aiohttp
BuildRequires: python3-module-pytest-asyncio

%description
Reusable client middlewares for aiohttp. Provides DigestAuthMiddleware
for HTTP Digest authentication through the aiohttp client middleware API.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.rst CHANGES.rst LICENSE
%python3_sitelibdir/aiohttp_client_middlewares/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 30 2026 Vitaly Lipatov <lav@altlinux.ru> 0.2.0-alt1
- new version 0.2.0

* Thu Dec 24 2026 Vitaly Lipatov <lav@altlinux.ru> 0.1.0-alt1
- initial build for Sisyphus.

