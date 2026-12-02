%define _unpackaged_files_terminate_build 1
%define pypi_name swagger_ui_bundle

%define upstream_swagger_ui_version 4.15.5
%define swagger_ui_dir %pypi_name/vendor/swagger-ui
%define upstream_swagger_ui_dir %swagger_ui_dir-%upstream_swagger_ui_version

%def_with check

Name:    python3-module-swagger-ui-bundle
Version: 1.1.0
Release: alt1

Summary: Swagger UI static assets for Python applications
License: Apache-2.0 AND MIT AND BSD-2-Clause AND BSD-3-Clause AND ISC AND 0BSD AND Unlicense
Group:   Development/Python3
URL:     https://github.com/spec-first/swagger_ui_bundle

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-poetry-core

%if_with check
BuildRequires: python3-module-jinja2
%endif

# Jinja2 is declared upstream but is not imported by this module.
Requires: python3-module-jinja2

BuildArch: noarch

Source: %name-%version.tar
# Swagger UI 5.34.0 with assets rebuilt using DOMPurify 3.4.17
Source1: swagger-ui-assets.tar

Patch0: swagger-ui-bundle-1.1.0-vendored-assets.patch

%description
This package provides Swagger UI assets for browsing and testing HTTP APIs
described by OpenAPI or Swagger specifications. It exposes the asset directory
to Python applications and includes a Jinja2 template for configuring the UI.

%prep
%setup -a1
%autopatch -p1

# Preserve the Python wrapper's configurable template when replacing assets.
mv swagger-ui-assets %swagger_ui_dir
cp %upstream_swagger_ui_dir/index.j2 %swagger_ui_dir/
rm -r %upstream_swagger_ui_dir
cp %swagger_ui_dir/provenance.json SWAGGER-UI-PROVENANCE.json

# Upstream sets the release version in its publishing workflow.
sed -i 's/^version = .*/version = "%version"/' pyproject.toml

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest

%files
%doc README.rst LICENSE %swagger_ui_dir/NOTICE SWAGGER-UI-PROVENANCE.json
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Mon Nov 30 2026 Nikita Shmatko <nash@altlinux.org> 1.1.0-alt1
- Initial build for Sisyphus.
