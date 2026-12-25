%define _unpackaged_files_terminate_build 1

%define pypi_name jsonschema-rs
%define mod_name jsonschema_rs

Name: %pypi_name
Version: 0.67.0
Release: alt1

Summary: A high-performance JSON Schema validator
License: MIT
Group: Development/Other
Url: https://docs.rs/jsonschema/latest/jsonschema/
Vcs: https://github.com/Stranger6667/jsonschema.git

Source: %name-%version.tar
Source1: vendor.tar
Source2: config.toml
Patch0: %name-%version-alt.patch

BuildRequires(pre): rpm-build-rust
BuildRequires(pre): rpm-build-pyproject
BuildRequires: rust-cargo
BuildRequires: maturin
BuildRequires: cmake

%{?optflags_lto:%global optflags_lto %optflags_lto -ffat-lto-objects}

%description
Jsonschema-rs is a high-performance JSON Schema validator implemented in Rust.

%package -n python3-module-jsonschema-rs
Summary: Python bindings for jsonschema-rs
Group: Development/Python

%description -n python3-module-jsonschema-rs
High-performance JSON Schema validator for Python, implemented in Rust.

%prep
%setup -a1
%autopatch -p1
install -vpD %SOURCE2 .cargo/config.toml

%build
export RUSTFLAGS="${RUSTFLAGS} -g"
export CARGO_PROFILE_RELEASE_STRIP='none'
export AWS_LC_SYS_CMAKE_BUILDER=1

%ifarch %ix86
# Avoid LLVM out-of-memory errors on 32-bit architectures.
export CARGO_PROFILE_RELEASE_LTO=false
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export CARGO_PROFILE_RELEASE_OPT_LEVEL=2
%endif

%rust_build -p jsonschema-cli
pushd crates/jsonschema-py
%pyproject_build
popd

%install
install -Dm755 target/release/jsonschema-cli %buildroot%_bindir/jsonschema
pushd crates/jsonschema-py
%pyproject_install
popd

%files
%_bindir/jsonschema
%doc README.md

%files -n python3-module-jsonschema-rs
%doc crates/jsonschema-py/README.md
%python3_sitelibdir/%mod_name/
%python3_sitelibdir/%{pyproject_distinfo %pypi_name}/

%changelog
* Fri Dec 25 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.67.0-alt1
- New version (0.67.0).

* Fri Dec 18 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.66.1-alt1
- New version (0.66.1).

* Fri Dec 04 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.64.1-alt1
- New version (0.64.1).

* Mon Nov 23 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.63.0-alt1
- New version (0.63.0).

* Mon Nov 16 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.61.2-alt1
- New version (0.61.2).

* Tue Nov 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.61.0-alt1
- New version (0.61.0).

* Wed Oct 28 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.60.3-alt1
- New version (0.60.3).
- Fixed build with --frozen by preserving Cargo.lock matching vendored dependencies.

* Mon Oct 26 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.60.1-alt1
- New version (0.60.1).

* Thu Oct 22 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.60.0-alt1
- New version (0.60.0).

* Mon Oct 19 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.59.0-alt1
- New version (0.59.0).

* Thu Oct 08 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.58.6-alt1
- New version (0.58.6).

* Tue Sep 22 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.57.1-alt1
- New version (0.57.1).

* Thu Sep 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.56.0-alt1
- New version (0.56.0).

* Mon Aug 24 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.51.0-alt1
- New version (0.51.0).

* Fri Aug 07 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.49.6-alt1
- New version (0.49.6).

* Thu Jul 23 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.48.5-alt1
- New version (0.48.5).

* Wed Jul 22 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.48.2-alt1
- New version (0.48.2).

* Wed Jul 08 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.47.0-alt1
- New version (0.47.0).

* Mon Jul 06 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.46.10-alt1
- New version (0.46.10).

* Wed Jun 03 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.46.5-alt1
- New version (0.46.5).

* Wed Apr 08 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.45.1-alt1
- New version (0.45.1).

* Tue Mar 10 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.45.0-alt1
- New version (0.45.0).

* Mon Mar 02 2026 Evgeniy Martynenko <enimalojd@altlinux.org> 0.44.0-alt1
- New version (0.44.0).

* Tue Feb 17 2026 Martynenko Evgeniy <enimalojd@altlinux.org> 0.42.1-alt1
- Initial build for ALT.
