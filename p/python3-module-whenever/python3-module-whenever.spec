%define _unpackaged_files_terminate_build 1
%define pypi_name whenever
%define mod_name whenever

%def_with check

Name: python3-module-%pypi_name
Version: 0.11.1
Release: alt1

Summary: Modern datetime library for Python
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/whenever/
Vcs: https://github.com/ariebovenberg/whenever

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source3: cargo-config.toml
Patch0: %name-%version-alt.patch

%pyproject_configure_with_check_filter pytest-benchmark
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%if_with check
BuildRequires: python3-module-tzdata
%endif

%description
Whenever helps you write correct and type checked datetime code, using
well-established concepts from modern libraries in other languages.
It's also way faster than other third-party libraries, and usually the standard
library as well.

%prep
%setup -a1
%autopatch -p1
[ -d .cargo ] || mkdir .cargo
cat %_sourcedir/cargo-config.toml >> .cargo/config.toml
%pyproject_setup_deps

%build
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
export CARGO_PROFILE_RELEASE_OPT_LEVEL=3
export CARGO_PROFILE_RELEASE_DEBUG=true
export CARGO_PROFILE_RELEASE_STRIP=none
export CARGO_PROFILE_RELEASE_LTO=thin
%pyproject_build

%install
%pyproject_install

%check
export TZ=UTC
%pyproject_run_pytest -vra tests -o=addopts=

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Dec 18 2026 Anton Zhukharev <ancieg@altlinux.org> 0.11.1-alt1
- Updated to 0.11.1.

* Wed Dec 16 2026 Anton Zhukharev <ancieg@altlinux.org> 0.11.0-alt1
- Updated to 0.11.0.

* Wed Aug 19 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.5-alt1
- Packaged for ALT Sisyphus.
