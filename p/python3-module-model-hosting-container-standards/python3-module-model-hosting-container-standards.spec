%define _unpackaged_files_terminate_build 1
%define pypi_name model-hosting-container-standards
Name: python3-module-model-hosting-container-standards
Version: 0.1.17
Release: alt1
Summary: Python toolkit for standardized model hosting container implementations
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/model-hosting-container-standards/
Vcs: https://github.com/awslabs/model-hosting-container-standards

BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-poetry-core
BuildRequires: python3-module-wheel

%filter_from_requires /^python3(/d

Requires: python3-module-fastapi
Requires: python3-module-httpx
Requires: python3-module-jmespath
Requires: python3-module-pydantic
Requires: python3-module-setuptools
Requires: python3-module-starlette
Requires: python3-module-supervisor

%description
Python toolkit for standardized model hosting container implementations.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md
%python3_sitelibdir/model_hosting_container_standards/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%_bindir/generate-supervisor-config
%_bindir/standard-supervisor

%changelog
* Mon Dec 28 2026 Pavel Shilov <zerospirit@altlinux.org> 0.1.17-alt1
- updated from 0.1.14 to 0.1.17

* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.1.14-alt1
- Initial build for Sisyphus.
