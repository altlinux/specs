Name: polywan
Version: 2.0.0
Release: alt1
Summary: Multi-WAN routing and failover for Linux

License: MIT OR Apache-2.0
Group: Networking/Other
URL: https://github.com/drsound/polywan
# Source-url: https://github.com/drsound/polywan.git
Source: %name-%version.tar
Source1: %name-development-%version.tar
ExcludeArch: %ix86

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc

%description
PolyWAN balances new connections across multiple Internet uplinks and
automatically fails over when a link becomes unhealthy. It is designed for
Linux routers and supports IPv4, IPv6, policy routing, health checks and
nftables-based firewall integration.

%prep
%setup -a1
%rust_prep

%build
%rust_build
cargo run --offline --locked --package xtask -- man .build/generated
cargo run --offline --locked --package xtask -- completions .build/generated
# The Rust stdlib notices are installed under share/doc/rustc by ALT.
cargo run --offline --locked --package xtask -- licenses .build/generated || test -s .build/generated/THIRD-PARTY-LICENSES
rust_sysroot=$(rustc --print sysroot)
install -Dpm0644 "$rust_sysroot/share/doc/rustc/COPYRIGHT-library.html" \
    .build/generated/rust-std-copyright.html

%install
%rust_install
install -Dpm0644 packaging/polywan.service %buildroot%_unitdir/polywan.service
install -Dpm0644 packaging/sysusers.d/polywan.conf %buildroot%_sysusersdir/polywan.conf
install -d %buildroot%_datadir/doc/%name/examples
install -Dpm0644 crates/polywan/src/config/example.toml %buildroot%_datadir/doc/%name/examples/config.toml
install -Dpm0644 .build/generated/polywan.8 %buildroot%_mandir/man8/polywan.8
install -Dpm0644 .build/generated/polywan %buildroot%_datadir/bash-completion/completions/polywan
install -Dpm0644 .build/generated/_polywan %buildroot%_datadir/zsh/site-functions/_polywan
install -Dpm0644 .build/generated/polywan.fish %buildroot%_datadir/fish/vendor_completions.d/polywan.fish

%files
%_bindir/polywan
%_unitdir/polywan.service
%_sysusersdir/polywan.conf
%_mandir/man8/polywan.8*
%_datadir/bash-completion/completions/polywan
%_datadir/zsh/site-functions/_polywan
%_datadir/fish/vendor_completions.d/polywan.fish
%_datadir/doc/%name/examples/config.toml
%doc README.md docs LICENSE-MIT LICENSE-APACHE
%doc .build/generated/THIRD-PARTY-LICENSES
%doc .build/generated/rust-std-copyright.html

%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 2.0.0-alt1
- exclude i586: rustc lacks a compatible LLVM target
- new version (2.0.0)

