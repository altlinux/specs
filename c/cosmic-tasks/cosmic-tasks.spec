%def_disable snapshot

%define __name Tasks
%define _name tasks
%define binary_name cosmic-ext-%_name
%define rdn_name dev.edfloreshz.%__name
%define ver_major 0.4
%define beta %nil

%def_disable bootstrap
%def_enable check

Name: cosmic-%_name
Version: %ver_major.2
Release: alt1%beta

Summary: COSMIC Tasks
License: GPL-3.0-only
Group: Graphical desktop/Other
Url: https://github.com/cosmic-utils/tasks

Vcs: https://github.com/cosmic-utils/tasks.git

%if_disabled snapshot
Source: %url/archive/%version/%_name-%version%beta.tar.gz
%else
Source: %_name-%version%beta.tar
%endif
Source1: %_name-%version%beta-cargo.tar

BuildRequires(pre): rpm-build-rust
BuildRequires: just
BuildRequires: pkgconfig(xkbcommon)
BuildRequires: pkgconfig(sqlite3)
BuildRequires: pkgconfig(openssl)

ExcludeArch: %ix86 armh

%description
A simple task management application for the COSMIC desktop.

%prep
%setup -n %binary_name-%version%beta %{?_disable_bootstrap:-a1}
%{?_enable_bootstrap:
[ ! -d .cargo ] && mkdir .cargo
cargo vendor | sed 's/^directory = ".*"/directory = "vendor"/g' > .cargo/config.toml
tar -cf %_sourcedir/%_name-%version%beta-cargo.tar .cargo/ vendor/}

%build
export LOCKSTEP_XML_PATH="${PWD}/vendor/atspi-common/xml"
%rust_build

%install
just rootdir=%buildroot install

%check
export LOCKSTEP_XML_PATH="${PWD}/vendor/atspi-common/xml"
%rust_test

%files
%_bindir/%_name
%_desktopdir/%rdn_name.desktop
%_iconsdir/hicolor/*/*/*.*
%_datadir/metainfo/%rdn_name.metainfo.xml
%doc README*

%changelog
* Sun Nov 29 2026 Yuri N. Sedunov <aris@altlinux.org> 0.4.2-alt1
- 0.4.2

* Thu Nov 26 2026 Yuri N. Sedunov <aris@altlinux.org> 0.4.0-alt1
- 0.4.0

* Sat Jul 18 2026 Yuri N. Sedunov <aris@altlinux.org> 0.3.1-alt1
- 0.3.1

* Thu Jul 16 2026 Yuri N. Sedunov <aris@altlinux.org> 0.3.0-alt1
- 0.3.0

* Fri May 08 2026 Yuri N. Sedunov <aris@altlinux.org> 0.2.4-alt1
- 0.2.4

* Wed May 06 2026 Yuri N. Sedunov <aris@altlinux.org> 0.2.3-alt1
- 0.2.3

* Mon May 04 2026 Yuri N. Sedunov <aris@altlinux.org> 0.2.1-alt1
- 0.2.1

* Thu Dec 25 2025 Yuri N. Sedunov <aris@altlinux.org> 0.2.0-alt1
- first build for Sisyphus


