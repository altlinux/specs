Name: cfspeedtest
Version: 2.3.2
Release: alt1

Summary: CLI for Cloudflare speed test

License: MIT
Group: Networking/Other
Url: https://github.com/code-inflation/cfspeedtest

# Source-url: https://github.com/code-inflation/cfspeedtest.git
Source: %name-%version.tar
Source1: %name-development-%version.tar
Source2: config.toml

BuildRequires(pre): rpm-macros-rust
BuildRequires: rpm-build-rust /proc /dev/pts

%description
An unofficial CLI for speed.cloudflare.com. Measures internet speed
by conducting download and upload tests with various payload sizes.
Supports CSV and JSON output, IPv4/IPv6, verbose boxplots.

%prep
%setup
tar -xf %{SOURCE1} -C .
install -vD %SOURCE2 .cargo/config.toml

%build
%rust_build

%install
%rust_install

%check
# Cloudflare metadata checks require external network access.
%rust_test -- --skip test_fetch_metadata_integration \
    --skip test_fetch_metadata_ipv6_timeout_error

%files
%doc README.md LICENSE.txt
%_bindir/cfspeedtest

%changelog
* Tue Dec 15 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.2-alt1
- new version 2.3.2

* Thu Dec 03 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.1-alt1
- new version 2.3.1

* Tue Dec 01 2026 Vitaly Lipatov <lav@altlinux.ru> 2.3.0-alt1
- new version 2.3.0
- use generated Cargo vendor configuration
- add /proc and /dev/pts to BuildRequires
- enable upstream test suite

* Mon Apr 06 2026 Vitaly Lipatov <lav@altlinux.ru> 2.2.2-alt1
- new version 2.2.2

* Sun Mar 08 2026 Vitaly Lipatov <lav@altlinux.ru> 2.2.0-alt1
- new version 2.2.0

* Fri Feb 14 2026 Vitaly Lipatov <lav@altlinux.ru> 2.1.0-alt1
- initial build for ALT Sisyphus
