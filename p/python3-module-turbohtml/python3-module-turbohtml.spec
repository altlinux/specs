%define oname turbohtml

%def_without check

Name: python3-module-turbohtml
Version: 1.16.5
Release: alt1

Summary: C-accelerated HTML toolkit for Python
License: MIT AND Apache-2.0 AND BSD-3-Clause
Group: Development/Python3
Url: https://turbohtml.readthedocs.io/
Vcs: https://github.com/tox-dev/turbohtml

Source: %name-%version.tar

BuildRequires(pre): rpm-build-python3
BuildRequires: gcc
BuildRequires: meson
BuildRequires: ninja-build
BuildRequires: patchelf
BuildRequires: python3-dev
BuildRequires: python3-module-mesonpy
BuildRequires: python3-module-python-sbom

%description
TurboHTML is a typed Python toolkit for parsing, querying, sanitizing, and
serializing HTML and XML. It includes a C extension and a command-line
interface.

%prep
%setup
# for meson version detection
%__python3 tools/generate_version.py --write src/turbohtml/_version.py --version %version

%build
%pyproject_build

%install
%pyproject_install

%files
%doc README.md LICENSE
%_bindir/turbohtml
%python3_sitelibdir/%oname/
%python3_sitelibdir/%{pyproject_distinfo %oname}

%changelog
* Sat Dec 12 2026 Anton Vyatkin <toni@altlinux.org> 1.16.5-alt1
- Initial build for Sisyphus.
