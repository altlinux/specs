%def_disable static
%def_enable check

%def_disable bootstrap

%define ver_major 0.4

Name: librice
Version: %ver_major.3
Release: alt1

Summary: Sans-IO implementation of ICE (RFC8445) in Rust
License: MIT or Apache-2.0
Group: System/Libraries
Url: https://github.com/ystreet/librice

Vcs: https://github.com/ystreet/librice.git

Source: https://github.com/ystreet/librice/archive/v%version/%name-%version.tar.gz
%{?_disable_bootstrap:Source1: %name-%version-cargo.tar}

%define rust_ver 1.85.0

BuildRequires(pre): rpm-build-rust
BuildRequires: rust >= %rust_ver rust-cargo rust-cargo-c
BuildRequires: clang-devel
BuildRequires: pkgconfig(openssl)

%description
A sans-IO implementation of the Interactive Connectivity Establishment (ICE)
protocol (RFC 8445) written in Rust, providing a C ABI interface.

%package devel
Summary: Development files for %name
Group: Development/C
Requires: %name = %EVR

%description devel
This package contains header files and pkg-config metadata for developing
with %name.

%if_enabled static
%package devel-static
Summary: Static libraries for %name
Group: Development/C
Requires: %name-devel = %EVR

%description devel-static
This package contains static libraries for developing with %name.
%endif

%prep
%setup %{?_disable_bootstrap:-a1}
%{?_enable_bootstrap:
mkdir -p .cargo
cargo vendor | sed 's/^directory = ".*"/directory = "vendor"/g' > .cargo/config.toml
tar -cf %_sourcedir/%name-%version-cargo.tar .cargo/ vendor/}

%build
%define capi_opts --includedir=%_includedir --pkgconfigdir=%_pkgconfigdir %{?_disable_static:--library-type=cdylib}

%rust_cbuild -p rice-proto %capi_opts
%rust_cbuild -p rice-io %capi_opts

%install
%rust_cinstall -p rice-proto %capi_opts
%rust_cinstall -p rice-io %capi_opts

%check
# skip network-dependent tests (gather_candidates and tests/static_agent.rs),
# which fail or hang in the network-isolated hasher environment.
%rust_test --workspace --lib -- --skip gather_candidates

%files
%_libdir/librice-proto.so.*
%_libdir/librice-io.so.*
%doc README.md LICENSE*

%files devel
%_includedir/rice/
%_libdir/librice-proto.so
%_libdir/librice-io.so
%_pkgconfigdir/rice-proto.pc
%_pkgconfigdir/rice-io.pc

%if_enabled static
%files devel-static
%_libdir/librice-proto.a
%_libdir/librice-io.a
%endif

%changelog
* Sat Dec 26 2026 Yuri N. Sedunov <aris@altlinux.org> 0.4.3-alt1
- first build for Sisyphus
