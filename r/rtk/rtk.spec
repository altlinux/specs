%define _unpackaged_files_terminate_build 1

Name: rtk
Version: 1.4.0
Release: alt1

Summary: CLI proxy that reduces LLM token consumption on common dev commands
License: Apache-2.0
Group: Development/Tools
Url: https://www.rtk-ai.app
Vcs: https://github.com/rtk-ai/rtk

Source0: %name-%version.tar
Source1: vendor.tar
Source2: config.toml
BuildRequires(pre): rpm-build-rust
BuildRequires: rust-cargo
BuildRequires: rust

%description
High-performance CLI proxy that reduces LLM token consumption.
rtk filters and compresses command outputs before they reach your LLM context.
This package builds the upstream OSS edition.

%prep
%setup -a 1
install -Dm 644 %SOURCE2 .cargo/config.toml

%build
export RUSTFLAGS="${RUSTFLAGS} -g"
cargo build --release %{?_smp_mflags} --offline --locked --no-default-features

%install
%rust_install

%files
%doc README.md LICENSE
%_bindir/%name

%changelog
* Tue Dec 22 2026 Vladislav Glinkin <smasher@altlinux.org> 1.4.0-alt1
- New version 1.4.0.

* Thu Dec 03 2026 Vladislav Glinkin <smasher@altlinux.org> 1.3.0-alt1
- New version 1.3.0 (Closes: #61746).
- Build the OSS edition and exclude BUSL-licensed components from the sources.

* Mon Sep 14 2026 Vladislav Glinkin <smasher@altlinux.org> 0.49.0-alt1
- New version 0.49.0 (Closes: 60423).

* Thu Aug 13 2026 Vladislav Glinkin <smasher@altlinux.org> 0.45.0-alt1
- New version 0.45.0.

* Fri Jul 31 2026 Vladislav Glinkin <smasher@altlinux.org> 0.44.1-alt1
- New version 0.44.1.

* Fri Jun 05 2026 Vladislav Glinkin <smasher@altlinux.org> 0.42.1-alt1
- New version 0.42.1.

* Tue Mar 31 2026 Vladislav Glinkin <smasher@altlinux.org> 0.34.2-alt1
- New version 0.34.2.

* Thu Mar 26 2026 Vladislav Glinkin <smasher@altlinux.org> 0.33.1-alt1
- Initial build for ALT.

