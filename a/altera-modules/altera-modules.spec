Name: altera-modules
Version: 0.1.0
Release: alt1

Summary: List installed Altera backend3 and backend4 modules
License: GPLv2+
Group: System/Configuration/Other
Url: https://www.altlinux.org/Altera
Vcs: https://altlinux.space/writers/altera-modules.git

BuildArch: noarch

Source0: %name-%version.tar

Requires: altera-common
Requires: altera-sh-functions
Requires: bash
Requires: jq
Requires: polkit

%description
%summary.

%prep
%setup

%build

%install
install -pD -m0755 altera-modules %buildroot%_libexecdir/alterator/backend4/modules
install -pD -m0644 altera-modules.policy %buildroot%_datadir/polkit-1/actions/org.altlinux.altera.backend4.modules.policy

%files
%_libexecdir/alterator/backend4/modules
%_datadir/polkit-1/actions/org.altlinux.altera.backend4.modules.policy

%changelog
* Sun Nov 29 2026 Artyom Sinyugin <writers@altlinux.org> 0.1.0-alt1
- Initial build.
