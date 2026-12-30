%define _unpackaged_files_terminate_build 1

Name: dusage
Version: 0.4.1
Release: alt2
Summary: A command line disk usage information tool
License: MIT
Group: System/Base
Url: https://github.com/mihaigalos/dusage

ExcludeArch: i586

Source0: %name-%version.tar
Source1: vendor.tar
Patch: %name-%version-%release.patch

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust
BuildRequires: rust-cargo

%description
%summary.

%prep
%setup
%patch -p1
tar -xf %SOURCE1
mkdir -p .cargo
cat > .cargo/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
%rust_build

%install
%rust_install

%check
%rust_test

%files
%doc README.md
%_bindir/%name

%changelog
* Wed Dec 30 2026 Pavel Shilov <zerospirit@altlinux.org> 0.4.1-alt2
- Fix version output for -v/--version

* Sat Dec 19 2026 Pavel Shilov <zerospirit@altlinux.org> 0.4.1-alt1
- 0.4.0 -> 0.4.1

* Thu Jul 10 2025 Pavel Shilov <zerospirit@altlinux.org> 0.4.0-alt1
- Update version to 0.4.0.

* Wed Nov 20 2024 Pavel Shilov <zerospirit@altlinux.org> 0.3.6-alt1
- initial build for Sisyphus
