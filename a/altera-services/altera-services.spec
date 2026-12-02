%define _unpackaged_files_terminate_build 1
%ifarch %e2k
%def_with legacy_unix_peer
%else
%def_without legacy_unix_peer
%endif

Name: altera-services
Version: 0.1.0
Release: alt1
Url: https://www.altlinux.org/Altera
Vcs: https://altlinux.space/writers/altera-services.git
Summary: System services configurator for Altera
License: GPLv2
Group: System/Configuration/Other
Source0: %name-%version.tar

%ifarch %e2k
Source1: e2k-%version.tar
%else
Source1: vendor-%version.tar
%endif

BuildRequires(pre): rpm-build-rust
BuildRequires: alterator-service-functions libdbus-devel

Requires: altera
Requires: alterator-service-functions

%description
A Rust rewrite of alterator-services for Altera backend4.

%prep
%setup -a 1
%rust_prep

%ifarch %e2k
bash e2k_revendor.sh
%endif

%build
%rust_build

%install
install -Dm755 target/release/%name %buildroot%_libexecdir/alterator/backend4/services
install -Dm644 polkit/org.altlinux.altera.backend4.services.policy \
    %buildroot%_datadir/polkit-1/actions/org.altlinux.altera.backend4.services.policy

%check
%rust_test

%files
%doc README.md
%_libexecdir/alterator/backend4/services
%_datadir/polkit-1/actions/org.altlinux.altera.backend4.services.policy

%changelog
* Tue Dec 01 2026 Artyom Sinyugin <writers@altlinux.org> 0.1.0-alt1
- Initial build.
