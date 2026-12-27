%define _unpackaged_files_terminate_build 1
%define pypi_name depyf
Name: python3-module-depyf
Version: 0.20.0
Release: alt1
Summary: Decompile python functions, from bytecode to source code
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/depyf/
Vcs: https://github.com/thuml/depyf

BuildArch: noarch
Source: %name-%version.tar
Patch0: depyf-no-git-version.patch

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-setuptools
BuildRequires: python3-module-wheel

%filter_from_requires /^python3(/d

Requires: python3-module-astor
Requires: python3-module-dill

%description
Decompile python functions, from bytecode to source code.

%prep
%setup
%autopatch -p1

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%python3_sitelibdir/depyf/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 27 2026 Pavel Shilov <zerospirit@altlinux.org> 0.20.0-alt1
- Initial build for Sisyphus.
