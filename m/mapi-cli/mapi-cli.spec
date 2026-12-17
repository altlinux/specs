Name: mapi-cli
Version: 0.4.0.20261110
Release: alt1

Summary: Command-line client for MAPI over HTTP

License: MIT OR Apache-2.0
Group: Networking/Mail
Url: https://github.com/allodia-eu/mapi-client-rs
# Source-url: https://github.com/allodia-eu/mapi-client-rs/archive/7a7cf7ebe415bfd612faef6bcfb1d78e701483fa.tar.gz
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc

%description
Inspect mailbox folders, send messages and manage appointments on
MAPI over HTTP servers from the command line.

%prep
%setup -a1
install -vD %SOURCE2 .cargo/config.toml

%build
%rust_build -p mapi-cli

%install
%rust_install mapi-cli

%check
%rust_test -p mapi-cli

%files
%_bindir/mapi-cli
%doc crates/mapi-cli/README.md
%doc LICENSE*

%changelog
* Thu Dec 17 2026 Vitaly Lipatov <lav@altlinux.ru> 0.4.0.20261110-alt1
- initial build for ALT Linux.

