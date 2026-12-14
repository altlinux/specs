%define optflags_lto %nil
%define pypi_name cramjam

%def_with check

Name: python3-module-%pypi_name
Version: 2.15.0
Release: alt1

Summary: A collection of compression algorithms
License: MIT
Group: Development/Python3
URL: https://pypi.org/project/cramjam
VCS: https://github.com/milesgranger/cramjam
Source0: %name-%version.tar
Source1: crates.tar

BuildRequires(pre): rpm-build-python3
BuildRequires(pre): rpm-build-rust

BuildRequires: python3-module-maturin
# XXX: Since v2.8.4 isal and blosc2 subprojects could not be linked with
# system provided libs.
# use-system-isal-shared and use-system-blosc2-shared config opts did not
# produced any result
BuildRequires: gcc-c++ glibc-devel-static cmake nasm
BuildRequires: pkgconfig(libzstd)
BuildRequires: pkgconfig(python3)
BuildRequires: /proc

%if_with check
BuildRequires: python3-module-hypothesis
BuildRequires: python3-module-numpy-testing
BuildRequires: python3-module-pytest
%endif

%description
Your go-to for easy access to a plethora of compression algorithms,
all neatly bundled in one simple installation.

%prep
%setup -a1
%rust_prep

%build
# enable system libraries where supported
export ZSTD_SYS_USE_PKG_CONFIG=1
export PKG_CONFIG_PATH=%_pkgconfigdir
%pyproject_build

%install
%pyproject_install

%check
export PYTHONPATH=%buildroot%python3_sitelibdir
%pyproject_run_pytest --ignore benchmarks -v

%files
%doc README.* LICENSE
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%pypi_name-%version.dist-info

%changelog
* Mon Dec 14 2026 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.15.0-alt1
- 2.14.0 -> 2.15.0.

* Tue Nov 03 2026 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.14.0-alt1
- 2.13.0 -> 2.14.0.

* Mon Oct 12 2026 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.13.0-alt1
- 2.12.0 -> 2.13.0

* Sat Jul 04 2026 Gleb F-Malinovskiy <glebfm@altlinux.org> 2.12.0-alt2
- Patched vendored pyo3-ffi 0.25.0 to fix segfault on import on 32-bit Python
  3.14 (backport of PyO3 PR #5180: gate PyObject refcnt_and_flags union field to
  64-bit targets).

* Thu Apr 16 2026 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.12.0-alt1
- 2.11.0 -> 2.12.0

* Thu Jan 29 2026 Grigory Ustinov <grenka@altlinux.org> 2.11.0-alt1.1
- NMU: spec refactoring

* Fri Aug 29 2025 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.11.0-alt1
- 2.10.0 -> 2.11.0

* Tue Apr 15 2025 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.10.0-alt1
- 2.9.0 -> 2.10.0

* Mon Dec 23 2024 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.9.0-alt2
- fix FTBFS: disable broken tests

* Tue Dec 10 2024 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.9.0-alt1
- 2.8.3 -> 2.9.0

* Thu May 16 2024 Sergey Gvozdetskiy <serjigva@altlinux.org> 2.8.3-alt1
- Initial build for Sisyphus
