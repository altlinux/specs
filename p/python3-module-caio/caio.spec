%define _unpackaged_files_terminate_build 1
%def_with check
%define pypi_name caio
%define module_name %pypi_name

Name: python3-module-%pypi_name
Version: 1.0.0
Release: alt1

Summary: Linux AIO c python bindings
License: Apache-2.0
Group: Development/Python3
Url: https://pypi.org/project/caio/
Vcs: https://github.com/mosquito/caio

Source0: %name-%version.tar
Source1: %pyproject_deps_config_name
Source2: crates.tar
Source3: cargo-vendor-config.py
Source4: cargo-config.toml.in
Patch: %name-%version-alt.patch

%pyproject_runtimedeps_metadata
BuildRequires(pre): rpm-build-pyproject
%pyproject_builddeps_build
BuildRequires: python3-module-maturin
BuildRequires: python3-dev
BuildRequires: rust-cargo
BuildRequires: /proc

%if_with check
BuildRequires: python3-module-pytest-timeout
%pyproject_builddeps_metadata_extra develop
%endif

%description
Python bindings for Linux AIO API and simple asyncio wrapper.

%prep
%setup -a2
%autopatch -p1
sed -i '/^version /s/= .*$/= "%version"/' pyproject.toml
%SOURCE3 --in %SOURCE4 --out .cargo/config.toml --root "%buildroot%prefix"

%pyproject_deps_resync_build
%pyproject_deps_resync_metadata

%build
%pyproject_build

%install
%pyproject_install

%check
%pyproject_run_pytest --session-timeout=600

%files
%doc README.md
%python3_sitelibdir/%module_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}

%changelog
* Mon Dec 14 2026 Alexandr Shashkin <dutyrok@altlinux.org> 1.0.0-alt1
- Updated to 1.0.0.

* Wed Oct 28 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.12.10-alt1
- Updated to 0.12.10.

* Wed Sep 30 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.12.9-alt1
- Updated to 0.12.9.

* Fri Sep 18 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.12.4-alt1
- Updated to 0.12.4.

* Thu Jul 09 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.10.2-alt1
- Updated to 0.10.2.

* Tue Jun 16 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.10.1-alt1
- Updated to 0.10.1.

* Tue Mar 17 2026 Alexandr Shashkin <dutyrok@altlinux.org> 0.10.0-alt1
- Updated to 0.10.0.

* Tue Dec 30 2025 Alexandr Shashkin <dutyrok@altlinux.org> 0.9.25-alt1
- Updated to 0.9.25.

* Mon Jun 23 2025 Alexandr Shashkin <dutyrok@altlinux.org> 0.9.24-alt1
- Updated to 0.9.24.

* Wed Apr 02 2025 Alexandr Shashkin <dutyrok@altlinux.org> 0.9.21-alt1
- Initial build for ALT Sisyphus.

