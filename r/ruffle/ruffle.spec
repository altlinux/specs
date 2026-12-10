%def_disable snapshot
%define _name ruffle
%define ver_major 2026.12
%define rdn_name rs.ruffle.Ruffle

%def_disable bootstrap
%def_enable check

Name: %_name
Version: %ver_major.10
Release: alt1

Summary: A Flash Player emulator written in Rust
License: Apache-2.0 and MIT
Group: Graphics
Url: https://ruffle.rs/

Vcs: https://github.com/ruffle-rs/ruffle.git

%define git_ver nightly-%(echo %version|tr . -)

%if_disabled snapshot
Source: https://github.com/ruffle-rs/ruffle/archive/%git_ver/%_name-%version.tar.gz
%else
Source: %_name-%version.tar
%endif
Source1: %_name-%version-cargo.tar

ExcludeArch: %ix86

#WARN ruffle_desktop::dbus: Failed to unregister a game with gamemode:
#Portal request failed: org.freedesktop.zbus.Error: Could not get pidns: Could not fstatat ns/pid: Это не каталог
#Requires: gamemode-daemon

BuildRequires(pre): rpm-build-rust
BuildRequires: gcc-c++
BuildRequires: itstool
BuildRequires: libalsa-devel
BuildRequires: pkgconfig(udev)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(openssl)
# for ruffle_core
BuildRequires: java-devel /proc
# mentioned in README but not used
#BuildRequires: pkgconfig(xcb-cursor)
#BuildRequires: pkgconfig(xcb-shape)
#BuildRequires: pkgconfig(xcb-xfixes)
#BuildRequires: pkgconfig(xcb-xinput)
#BuildRequires: pkgconfig(xcb-xkb)
#BuildRequires: pkgconfig(gtk+-3.0)

%description
Ruffle is an Adobe Flash Player emulator written in the Rust programming
language. Ruffle targets both the desktop and the web using WebAssembly.

%package desktop
Summary: %summary
Group: Graphics

%description desktop
Ruffle is an Adobe Flash Player emulator written in the Rust.

This package provides Ruffle for desktop.

%prep
%setup -n %_name-%{?_enable_snapshot:%version}%{?_disable_snapshot:%git_ver} %{?_disable_bootstrap:-a1}
%{?_enable_bootstrap:
[ ! -d .cargo ] && mkdir .cargo
cargo vendor | sed 's/^directory = ".*"/directory = "vendor"/g' >> .cargo/config.toml
tar -cf %_sourcedir/%_name-%version-cargo.tar .cargo/ vendor/}

%build
export VERGEN_GIT_SHA=%version
export VERGEN_GIT_COMMIT_DATE=%(date --iso-8601)
%rust_build --package %{_name}_desktop

pushd desktop/packages/linux
%make
popd

%install
export VERGEN_GIT_SHA=%version
export VERGEN_GIT_COMMIT_DATE=%(date --iso-8601)
%rust_install %{_name}_desktop

pushd desktop/packages/linux
install -v -Dm644 %rdn_name.desktop \
    -t %buildroot%_datadir/applications
install -v -Dm644 %rdn_name.svg \
    -t %buildroot%_iconsdir/hicolor/scalable/apps
install -v -Dm644 %rdn_name.metainfo.xml \
    -t %buildroot%_datadir/metainfo
popd

%find_lang %rdn_name

%check
export VERGEN_GIT_SHA=%version
export VERGEN_GIT_COMMIT_DATE=%(date --iso-8601)
%rust_test

%files desktop -f %rdn_name.lang
%_bindir/%{_name}_desktop
%_desktopdir/%rdn_name.desktop
%_iconsdir/hicolor/scalable/apps/%rdn_name.svg
%_datadir/metainfo/%rdn_name.metainfo.xml
%doc README*

%changelog
* Thu Dec 10 2026 Yuri N. Sedunov <aris@altlinux.org> 2026.12.10-alt1
- 2026.12.10

* Mon Dec 08 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.08.12-alt1
- 2025.08.12

* Sat Jun 21 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.06.21-alt1
- 2025.06.21

* Wed May 28 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.05.28-alt1
- 2025.05.28

* Fri Apr 18 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.04.18-alt1
- 2025.04.18

* Sun Mar 23 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.03.23-alt1
- 2025.03.23

* Thu Feb 27 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.02.26-alt1
- 2025.02.26

* Wed Feb 12 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.02.12-alt1
- 2025.02.12

* Mon Feb 03 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.02.03-alt1
- 2025.02.03

* Thu Jan 23 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.01.23-alt1
- 2025.01.23

* Wed Jan 15 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.01.15-alt1
- nightly-2025-01-15

* Tue Jan 07 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.01.07-alt1
- nightly-2025-01-07

* Thu Jan 02 2025 Yuri N. Sedunov <aris@altlinux.org> 2025.01.02-alt1
- nightly-2025-01-02

* Wed Jan 01 2025 Yuri N. Sedunov <aris@altlinux.org> 2024.12.31-alt1
- first build for Sisyphus (nightly-2024-12-31-1-g1d0576766)


