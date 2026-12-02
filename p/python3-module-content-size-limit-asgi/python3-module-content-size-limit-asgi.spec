%define modulename content_size_limit_asgi

%def_with check

Name:    python3-module-content-size-limit-asgi
Version: 0.1.5
Release: alt1

Summary: ASGI middleware for limiting HTTP request body size
License: MIT
Group:   Development/Python3
URL:     https://github.com/steinnes/content-size-limit-asgi

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-poetry-core

%if_with check
BuildRequires: python3-module-starlette
BuildRequires: python3-module-httpx2
%endif

BuildArch: noarch

Source: %name-%version.tar
# License added upstream after the 0.1.5 release.
# https://github.com/steinnes/content-size-limit-asgi/commit/0bcc19f35fd67555b519ad2388290074ad9655e2
Source1: content-size-limit-asgi-LICENSE

Patch0: content-size-limit-asgi-0.1.5-alt-build-and-tests.patch
Patch1: content-size-limit-asgi-0.1.5-public-api.patch
Patch2: content-size-limit-asgi-0.1.5-poetry-metadata.patch

%description
content-size-limit-asgi provides middleware for ASGI applications to limit
the size of HTTP request bodies. It counts incoming bytes as the body is
received and raises an exception when the configured limit is exceeded.

Applications can supply a custom exception class to integrate oversized
request handling with their own error responses.

%prep
%setup
%autopatch -p1
cp -p %SOURCE1 LICENSE

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.md LICENSE
%python3_sitelibdir/%modulename/
%python3_sitelibdir/%{pyproject_distinfo %modulename}

%changelog
* Wed Dec 02 2026 Nikita Shmatko <nash@altlinux.org> 0.1.5-alt1
- Initial build for Sisyphus.
