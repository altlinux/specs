%define _unpackaged_files_terminate_build 1

%define pypi_name connexion

%def_with check

Name:    python3-module-%pypi_name
Version: 3.3.0
Release: alt1

Summary: Python framework for building APIs from OpenAPI specifications
License: Apache-2.0
Group:   Development/Python3
URL:     https://connexion.readthedocs.io
Vcs:     https://github.com/spec-first/connexion

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-poetry-core

%if_with check
BuildRequires: python3-module-starlette
BuildRequires: python3-module-httpx2
BuildRequires: python3-module-python-multipart
BuildRequires: python3-module-werkzeug
BuildRequires: python3-module-yaml
BuildRequires: python3-module-jsonschema
BuildRequires: python3-module-inflection
BuildRequires: python3-module-jinja2
BuildRequires: python3-module-httpx
BuildRequires: python3-module-asgiref
BuildRequires: python3-module-flask
BuildRequires: python3-module-a2wsgi
BuildRequires: python3-module-pytest-asyncio
BuildRequires: python3-module-swagger-ui-bundle
BuildRequires: python3-module-requests
BuildRequires: python3-module-typing_extensions
%endif

# python-multipart disables automatic Python import provides.
%add_python3_req_skip python_multipart.multipart
Requires: python3-module-python-multipart

# Required by the connexion run command and app.run().
Requires: python3-module-uvicorn

# Uvicorn needs watchfiles to reload when the OpenAPI specification changes.
Requires: python3-module-watchfiles

# Connexion imports Starlette's TestClient at startup.
# TestClient uses httpx2 as its HTTP client.
Requires: python3-module-httpx2

# Required for Swagger UI, which is enabled by default.
Requires: python3-module-swagger-ui-bundle

BuildArch: noarch

Source: %name-%version.tar

%description
Connexion is a Python framework for building HTTP APIs from OpenAPI and
Swagger specifications. It maps API operations to Python functions and
provides parameter handling, request and response validation,
authentication, and response serialization.

Connexion supports asynchronous applications, Flask integration, and
use as middleware for ASGI and WSGI applications.

%prep
%setup
# Upstream sets the release version in its publishing workflow.
sed -i 's/^version = .*/version = "%version"/' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install

%check
# Requires access to raw.githubusercontent.com.
%pyproject_run_pytest -k 'not test_remote_api'

%files
%doc README.md LICENSE NOTICE
%_bindir/%pypi_name
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Fri Nov 20 2026 Nikita Shmatko <nash@altlinux.org> 3.3.0-alt1
- Initial build for Sisyphus.
