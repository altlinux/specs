%define _unpackaged_files_terminate_build 1
%define pypi_name lm-format-enforcer
Name: python3-module-lm-format-enforcer
Version: 0.11.3
Release: alt1
Summary: Enforce the output format (JSON Schema, Regex etc) of a language model
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/lm-format-enforcer/
Vcs: https://github.com/noamgat/lm-format-enforcer

BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-poetry-core
BuildRequires: python3-module-wheel

%filter_from_requires /^python3(/d

Requires: python3-module-pydantic
Requires: python3-module-interegular
Requires: python3-module-packaging
Requires: python3-module-yaml

%description
Enforce the output format (JSON Schema, Regex etc) of a language model.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/lmformatenforcer/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.11.3-alt1
- Initial build for Sisyphus.
