%define _unpackaged_files_terminate_build 1
%define pypi_name pydantic-core
%define mod_name pydantic_core

%def_with check

Name: python3-module-%pypi_name
Version: 2.50.5
Release: alt1

Summary: Core validation logic for pydantic written in rust
License: MIT
Group: Development/Python3
Url: https://pypi.org/project/pydantic-core
Vcs: https://github.com/pydantic/pydantic

Source0: %name-%version.tar
Source1: cargo-vendor-config.py
Source2: crates.tar
Patch: %name-%version-alt.patch

%pyproject_configure_without_autodiscovery
%pyproject_configure_with_check_filter pydantic
%pyproject_configure_with_check_filter pytest-examples
%pyproject_configure_with_check_filter pytest-speed
%pyproject_configure_with_check_filter pytest-codspeed
%pyproject_configure_with_check_deps pep735 testing-extra
BuildRequires(pre): rpm-macros-pyproject >= 0.3.0
BuildRequires: rpm-build-pyproject
BuildRequires: rust-cargo
BuildRequires: /proc
BuildRequires: libmimalloc-devel
BuildRequires: python3-dev

%if_with check
BuildRequires: python3-module-pytest-timeout
BuildRequires: python3-module-pytest-benchmark
%endif
%pyproject_configure_pypi_package

%description
This package provides the core functionality for pydantic validation
and serialization.
Pydantic-core is currently around 17x faster than pydantic V1. See
tests/benchmarks/ for details.

%prep
%setup -a2
%autopatch -p1
%SOURCE1 --root "%buildroot%prefix"

%pyproject_setup_deps

%build
export CARGO_HOME=${PWD}/cargo
%ifarch aarch64
# To avoid undefined symbols (start with '__aarch64_') which are specific for
# only aarch64 and which break tests
export CFLAGS="$CFLAGS -mno-outline-atomics"
%endif
%pyproject_build

%install
%pyproject_install

%check
# tests/benchmarks: do not execute benchmark tests
# Deselected tests import pydantic (circular dep) and pytest_examples
# (not in check deps)
%pyproject_run_pytest --session-timeout=600 \
	--ignore='tests/benchmarks' \
	--ignore='tests/test_docstrings.py' \
	--ignore='tests/test_tzinfo.py'

%files
%doc README.md
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Sun Dec 13 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.50.5-alt1
- Updated to 2.50.5.

* Fri Nov 06 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.50.4-alt1
- Updated to 2.50.4.

* Wed Oct 28 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.50.1-alt1
- Updated to 2.50.1.

* Sun Oct 11 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.50.0-alt1
- Updated to 2.50.0.

* Thu Sep 03 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.46.5-alt1
- Updated to 2.46.5.

* Fri May 08 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.46.4-alt1
- Updated to 2.46.4.

* Tue Apr 21 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.46.3-alt1
- Updated to 2.46.3.

* Thu Apr 16 2026 Alexandr Shashkin <dutyrok@altlinux.org> 2.46.1-alt1
- Updated to 2.46.1.

* Wed Nov 12 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.41.5-alt1
- Updated to 2.41.5.

* Thu Nov 06 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.41.4-alt1
- Updated to 2.41.4.

* Tue Oct 14 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.41.3-alt1
- Updated to 2.41.3.

* Thu Sep 25 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.33.2-alt2
- Fixed FTBFS by correcting some tests to pass with pytest >=8.4.

* Tue May 06 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.33.2-alt1
- Updated to 2.33.2.

* Fri Apr 04 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.33.1-alt1
- Updated to 2.33.1.

* Wed Jan 15 2025 Alexandr Shashkin <dutyrok@altlinux.org> 2.27.2-alt1
- Updated to 2.27.2.

* Sat Dec 14 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.27.1-alt1
- Updated to 2.27.1.

* Wed Sep 18 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.23.4-alt1
- Updated to 2.23.4.

* Mon Sep 09 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.23.3-alt1
- Updated to 2.23.3.

* Mon Sep 09 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.23.2-alt1
- Updated to 2.23.2.

* Fri Jul 12 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.20.1-alt1
- 2.20.0 -> 2.20.1.

* Wed Jul 03 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.20.0-alt1
- 2.18.4 -> 2.20.0.

* Thu Jun 06 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.18.4-alt1
- 2.18.3 -> 2.18.4.

* Wed May 29 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.18.3-alt1
- 2.18.2 -> 2.18.3.

* Tue Apr 23 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.18.2-alt1
- 2.18.1 -> 2.18.2.

* Sun Apr 21 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.18.1-alt1
- 2.16.3 -> 2.18.1.

* Mon Mar 04 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.16.3-alt1
- 2.16.2 -> 2.16.3

* Mon Feb 05 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.16.2-alt1
- 2.14.6 -> 2.16.2

* Sat Jan 20 2024 Alexandr Shashkin <dutyrok@altlinux.org> 2.14.6-alt1
- 2.14.5 -> 2.14.6

* Thu Nov 23 2023 Alexandr Shashkin <dutyrok@altlinux.org> 2.14.5-alt1
- 2.10.1 -> 2.14.5

* Fri Sep 29 2023 Alexandr Shashkin <dutyrok@altlinux.org> 2.10.1-alt1
- 2.6.3 -> 2.10.1

* Thu Aug 24 2023 Alexandr Shashkin <dutyrok@altlinux.org> 2.6.3-alt1
- 2.4.0 -> 2.6.3

* Tue Aug 15 2023 Alexandr Shashkin <dutyrok@altlinux.org> 2.4.0-alt1
- Initial build for Sisyphus

