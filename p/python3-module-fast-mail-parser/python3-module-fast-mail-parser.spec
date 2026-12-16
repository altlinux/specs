%define _unpackaged_files_terminate_build 1
%define pypi_name fast-mail-parser
%define mod_name fast_mail_parser

%def_with check

Name: python3-module-%pypi_name
Version: 0.10.0
Release: alt1

Summary: Very fast Python library for .eml files parsing
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/fast-mail-parser/
Vcs: https://github.com/namecheap/fast_mail_parser

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source2: cargo-config.toml
Patch: %name-%version-alt.patch

%pyproject_configure_with_limited_api
%pyproject_configure_with_check_filter pytest-benchmark
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
BuildRequires: rust-cargo

%description
%summary.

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
%pyproject_run -- pytest -vra --import-mode=importlib --ignore tests/benchmark

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 16 2026 Anton Zhukharev <ancieg@altlinux.org> 0.10.0-alt1
- Updated to 0.10.0.

* Fri Mar 06 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.0-alt1
- Packaged for ALT Sisyphus.
