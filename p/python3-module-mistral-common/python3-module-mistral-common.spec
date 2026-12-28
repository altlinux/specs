%define _unpackaged_files_terminate_build 1
%define pypi_name mistral-common
Name: python3-module-mistral-common
Version: 1.13.1
Release: alt2
Summary: Mistral-common is a library of common utilities for Mistral AI
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/mistral-common/
Vcs: https://github.com/mistralai/mistral-common

BuildArch: noarch
Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%filter_from_requires /^python3(/d

Requires: python3-module-pydantic
Requires: python3-module-jsonschema
Requires: python3-module-typing_extensions
Requires: python3-module-tiktoken
Requires: python3-module-pillow
Requires: python3-module-requests
Requires: python3-module-numpy
Requires: python3-module-pydantic-extra-types
Requires: python3-module-pycountry
Requires: python3-module-opencv

%description
Mistral-common is a library of common utilities for Mistral AI.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install
rm -f %buildroot%python3_sitelibdir/mistral_common/.DS_Store

%files
%doc README.md
%python3_sitelibdir/mistral_common/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}
%_bindir/mistral_common

%changelog
* Mon Dec 28 2026 Pavel Shilov <zerospirit@altlinux.org> 1.13.1-alt2
- excluded .DS_Store from package

* Mon Dec 28 2026 Pavel Shilov <zerospirit@altlinux.org> 1.13.1-alt1
- updated from 1.11.5 to 1.13.1

* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 1.11.5-alt1
- Initial build for Sisyphus.
