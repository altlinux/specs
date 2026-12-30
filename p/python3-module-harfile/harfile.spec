%define _unpackaged_files_terminate_build 1
%define pypi_name harfile

%def_with check

Name: python3-module-%pypi_name
Version: 0.8.0
Release: alt1

Summary: This package provides zero dependency writer for building HAR (HTTP Archive) files in Python
License: MIT
Group: Development/Python3
Url: https://github.com/schemathesis/harfile
Vcs: https://github.com/schemathesis/harfile.git

Source: %name-%version.tar
Source1: %pyproject_deps_config_name
Source2: vendor.tar
Source3: config.toml
Patch: %name-%version-alt.patch

BuildRequires(pre): rpm-build-rust
BuildRequires(pre): rpm-build-pyproject
BuildRequires: rust-cargo
%pyproject_builddeps_build
%if_with check
%pyproject_builddeps_metadata_extra tests
%endif

%description
This package provides zero dependency writer for building
HAR (HTTP Archive) files in Python.

%prep
%setup
%autopatch -p1
install -vpD %SOURCE3 .cargo/config.toml
tar xf %SOURCE2
pushd crates/harfile-py
%pyproject_deps_resync_build
%pyproject_deps_resync_metadata
popd

%build
pushd crates/harfile-py
%pyproject_build
popd

%install
pushd crates/harfile-py
%pyproject_install
popd

%check
pushd crates/harfile-py
%pyproject_run_pytest
popd

%files
%doc LICENSE README.*
%python3_sitelibdir/%pypi_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Wed Dec 30 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.8.0-alt1
- New version (0.8.0).
- Switched the build backend to maturin.

* Mon Nov 23 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.7.1-alt1
- New version (0.7.1).

* Thu Nov 19 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.7.0-alt1
- New version (0.7.0).

* Thu Oct 22 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.6.0-alt1
- New version (0.6.0).

* Mon Aug 24 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.5.0-alt2
- Dropped the dependency on hypothesis-jsonschema.

* Wed Jun 03 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.5.0-alt1
- New version (0.5.0).

* Mon Oct 06 2025 Martynenko Evgeniy <enimalojd@altlinux.org> 0.4.0-alt1
- New version (0.4.0).

* Thu Sep 04 2025 Martynenko Evgeniy <enimalojd@altlinux.org> 0.3.1-alt1
- New version (0.3.1).
- Updated dependencies managment.

* Mon Sep 30 2024 Martynenko Evgeniy <enimalojd@altlinux.org> 0.3.0-alt1
  - Initial build for ALT.