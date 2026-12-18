Name: fastroute
Version: 0.2.0
Release: alt1

Summary: Command-line PCB autorouter for KiCad and Specctra DSN
License: GPL-3.0-or-later
Group: Development/Other
URL: https://fastroute.baltavista.com/
VCS: https://github.com/parisxmas/fastroute

Source0: %name-%version.tar
Source1: crates.tar

BuildRequires: rust-cargo /proc

%package -n kicad-fastroute
Summary: KiCad PCB editor plugin
Group: Engineering
Requires: fastroute = %EVR
BuildArch: noarch

%description
Command-line PCB autorouter for KiCad and Specctra DSN, a Rust port of
Freerouting: same input/output (Specctra .dsn -> .ses), same command line,
no Java.

%description -n kicad-fastroute
KiCad PCB editor action plugin that autoroutes the board with fastroute:
Tools -> External Plugins -> fastroute autorouter. Uses KiCad's built-in
Specctra exchange (export DSN, route, import SES), keeps copper text and
zone nets in mind, honours the board's track width rules, and refills zones
afterwards. The fastroute binary is taken from PATH.

%prep
%setup -a1
%ifdef bootstrap
cargo vendor
tar cf %SOURCE1 .cargo vendor
%endif

%build
cargo build --release

%install
install -pm0755 -D target/release/fastroute %buildroot%_bindir/fastroute
mkdir -p %buildroot%_datadir/kicad/scripting/plugins
cp -a integrations/kicad/plugins \
  %buildroot%_datadir/kicad/scripting/plugins/fastroute

%files
%doc LICENSE NOTICE README.md
%_bindir/fastroute

%files -n kicad-fastroute
%_datadir/kicad/scripting/plugins/fastroute

%changelog
* Fri Dec 18 2026 Sergey Bolshakov <sbolshakov@altlinux.org> 0.2.0-alt1
- initial
