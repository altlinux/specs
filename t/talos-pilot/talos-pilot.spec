%define _unpackaged_files_terminate_build 1

Name: talos-pilot
Version: 0.1.11
Release: alt1

Summary: Talos TUI for real-time node monitoring, log streaming, etcd health, and diagnostics
License: MIT
Group: System/Configuration/Other
Url: https://github.com/Handfish/talos-pilot
VCS: https://github.com/Handfish/talos-pilot.git

Source: %name-%version.tar
Source1: vendor.tar

# talosctl is available only on x86_64 and aarch64.
ExclusiveArch: x86_64 aarch64

BuildRequires: rust >= 1.88
BuildRequires: rust-cargo >= 1.88
BuildRequires: gcc-c++ cmake make
BuildRequires: protobuf-compiler libprotobuf-devel

Requires: talosctl

%description
A terminal UI (TUI) for managing and monitoring Talos Linux Kubernetes clusters.
talos-pilot provides real-time cluster visibility, diagnostics, log streaming,
network analysis, and production-ready node operations - all from your terminal.

%prep
%setup -q -a 1

mkdir -p .cargo
cat > .cargo/config.toml <<'CONFIG'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
CONFIG

%build
export PROTOC=/usr/bin/protoc
export PROTOC_INCLUDE=%_includedir

test -f "$PROTOC_INCLUDE/google/protobuf/any.proto"

cargo build --frozen --release %_smp_mflags --bin %name

%install
install -Dm755 target/release/%name %buildroot%_bindir/%name

%check
export PROTOC=/usr/bin/protoc
export PROTOC_INCLUDE=%_includedir

cargo test --frozen --release %_smp_mflags --workspace
target/release/%name --version

%files
%doc LICENSE README.md CHANGELOG.md
%_bindir/%name

%changelog
* Tue Dec 08 2026 Roman Efimenkov <trogjan@altlinux.org> 0.1.11-alt1
- Initial build for Sisyphus.
