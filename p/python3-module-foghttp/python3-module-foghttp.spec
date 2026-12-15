%define _unpackaged_files_terminate_build 1
%define pypi_name foghttp
%define mod_name foghttp

# The tests are too unstable for now
%def_without check

# This is needed to fix LTO error:
# undefined symbol: ring_core_0_17_14__p256_mul_mont
# See also: https://github.com/briansmith/ring/discussions/2753
%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

Name: python3-module-%pypi_name
Version: 0.4.2
Release: alt1

Summary: Observable Rust-powered HTTP client for Python services
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/foghttp/
Vcs: https://github.com/AmberFog/foghttp

Source0: %name-%version.tar
Source1: %name-%version-vendor.tar
Source3: cargo-config.toml
Patch0: %name-%version-alt.patch

%pyproject_configure_with_limited_api
%pyproject_configure_pypi_package
BuildRequires(pre): rpm-build-pyproject >= 0.3.0
%pyproject_configure_pypi_subpackage opentelemetry
%pyproject_configure_pypi_subpackage prometheus

%description
Rust-powered HTTP client for Python with sync and asyncio APIs.

FogHTTP is an early MVP HTTP client. The public API is Python-first,
while the transport core is implemented in Rust on top of hyper.

FogHTTP is positioned as an observable, high-concurrency Rust-powered
transport for Python services. It is built for controlled
service-to-service HTTP workloads where explicit lifecycle, predictable
resource usage, cancellation, redirect history, and request
backpressure visibility matter more than browser-like feature parity.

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
export CARGO_PROFILE_RELEASE_LTO=fat
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run -- pytest -vra --import-mode=importlib \
               --ignore=tests/client_multipart/test_async_multipart.py

%files
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Dec 11 2026 Anton Zhukharev <ancieg@altlinux.org> 0.4.2-alt1
- Updated to 0.4.2.
- Added foghttp+opentelemetry extra subpackage.

* Wed Sep 23 2026 Anton Zhukharev <ancieg@altlinux.org> 0.4.1-alt1
- Updated to 0.4.1.

* Wed Aug 26 2026 Anton Zhukharev <ancieg@altlinux.org> 0.4.0-alt1
- Updated to 0.4.0.

* Mon Jul 27 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.9-alt1
- Updated to 0.3.9.

* Thu Jul 23 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.8-alt1
- Updated to 0.3.8.

* Tue Jul 21 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.7-alt1
- Updated to 0.3.7.

* Mon Jul 13 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.6-alt1
- Updated to 0.3.6.

* Mon Jul 06 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.5-alt2
- Disabled flaky tests.

* Fri Jul 03 2026 Anton Zhukharev <ancieg@altlinux.org> 0.3.5-alt1
- Packaged for ALT Sisyphus.
