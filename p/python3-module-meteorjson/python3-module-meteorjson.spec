%define _unpackaged_files_terminate_build 1

Name: python3-module-meteorjson
Version: 3.13.0
Release: alt1
Summary: A fast Python JSON library (Trail of Bits fork of orjson)
License: MPL-2.0 AND (Apache-2.0 OR MIT)
Group: Development/Python3
Url: https://github.com/trailofbits/meteorjson
Vcs: https://github.com/trailofbits/meteorjson

Source: %name-%version.tar

BuildRequires(pre): rpm-build-pyproject
BuildRequires: python3-module-maturin
BuildRequires: rust-cargo
BuildRequires: python3-module-pytest
BuildRequires: python3-module-numpy
BuildRequires: python3-module-pytz

%description
meteorjson is Trail of Bits' temporary fork of orjson, a fast Python JSON
library with security fixes. It provides the meteorjson Python module.

%prep
%setup

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest -o addopts= test/test_api.py

%files
%python3_sitelibdir/meteorjson
%python3_sitelibdir/meteorjson-%version.dist-info

%changelog
* Sat Dec 19 2026 Pavel Shilov <zerospirit@altlinux.org> 3.13.0-alt1
- Initial build for Sisyphus (new dependency for gradio 6.34).
