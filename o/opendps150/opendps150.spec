Name: opendps150
Version: 0.2.1
Release: alt1

Summary: Host-side tools for FNIRSI DPS-150 running the open firmware
License: MIT or Apache-2.0
Group: Engineering
URL: https://github.com/nerdmaennchen/opendps150
VCS: https://github.com/nerdmaennchen/opendps150

Source0: %name-%version.tar
Source1: crates.tar

BuildRequires: rust-cargo /proc
BuildRequires: pkgconfig(libudev)

%description
Host-side tooling for the FNIRSI DPS-150 programmable DC power supply running
the opendps150 open firmware. The dps150 utility drives any number of supplies
over the USB CDC SCPI interface: setpoints and output control, measurements,
presets and protection limits, a terminal UI, a browser UI with a JSON API,
an MCP server for AI assistants, a calibration helper and a firmware updater.

%prep
%setup -a1
%ifdef bootstrap
cargo vendor
tar cf %SOURCE1 .cargo vendor
%endif

%build
cargo build --release --offline -p dps-host

%check
cargo test --offline -p dps-host

%install
install -pm0755 -D target/release/dps150 %buildroot%_bindir/dps150
cp -p dps-host/README.md README.dps150.md

%files
%doc README.md README.dps150.md LICENSE-APACHE LICENSE-MIT
%_bindir/dps150

%changelog
* Fri Dec 25 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.2.1-alt1
- initial build

