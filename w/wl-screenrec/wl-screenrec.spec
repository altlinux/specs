%def_disable snapshot
%define ver_major 0.3

%def_disable bootstrap
# wayland display required
%def_disable check

Name: wl-screenrec
Version: %ver_major.3
Release: alt1

Summary: High performance screen recorder for wlroots Wayland
License: Apache-2.0
Group: Video
Url: https://github.com/russelltg/wl-screenrec

Vcs: https://github.com/russelltg/wl-screenrec.git

%if_disabled snapshot
Source: %url/archive/v%version/%name-%version.tar.gz
%else
Source: %name-%version.tar
%endif
Source1: %name-%version-cargo.tar

%ifnarch %ix86 armh
Requires: slurp
%endif

ExcludeArch: %ix86

BuildRequires(pre): rpm-build-rust
BuildRequires: clang-devel
BuildRequires: pkgconfig(libdrm)
BuildRequires: pkgconfig(libavutil)
BuildRequires: pkgconfig(libavformat) >= 61
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libavdevice)
BuildRequires: pkgconfig(libswscale)
BuildRequires: pkgconfig(libswresample)

%description
%summary

%prep
%setup -n %name-%version %{?_disable_bootstrap:-a1}
%{?_enable_bootstrap:
[ ! -d .cargo ] && mkdir .cargo
cargo vendor | sed 's/^directory = ".*"/directory = "vendor"/g' > .cargo/config.toml
tar -cf %_sourcedir/%name-%version-cargo.tar .cargo/ vendor/}

%build
%rust_build

%install
%rust_install

%check
%rust_test

%files
%_bindir/%name
%doc README*

%changelog
* Sat Dec 12 2026 Yuri N. Sedunov <aris@altlinux.org> 0.3.3-alt1
- 0.3.3

* Sat Sep 12 2026 Yuri N. Sedunov <aris@altlinux.org> 0.3.2-alt1
- 0.3.2

* Sat May 30 2026 Yuri N. Sedunov <aris@altlinux.org> 0.2.0-alt2
- updated to v0.2.0-34-g0925290 (fixed for ffmpeg-8.1)

* Tue Sep 09 2025 Yuri N. Sedunov <aris@altlinux.org> 0.2.0-alt1
- 0.2.0

* Mon Mar 24 2025 Yuri N. Sedunov <aris@altlinux.org> 0.1.7-alt1
- 0.1.7

* Thu Dec 12 2024 Yuri N. Sedunov <aris@altlinux.org> 0.1.6-alt1
- updated to v0.1.6-6-gb36991d

* Tue May 21 2024 Yuri N. Sedunov <aris@altlinux.org> 0.1.3-alt2
- updated to v0.1.3-20-gbec19aa

* Fri Feb 16 2024 Yuri N. Sedunov <aris@altlinux.org> 0.1.3-alt1
- 0.1.3

* Mon Dec 04 2023 Yuri N. Sedunov <aris@altlinux.org> 0.1.2-alt1
- 0.1.2

* Sat Nov 25 2023 Yuri N. Sedunov <aris@altlinux.org> 0.1.1-alt1
- first build for Sisyphus (v0.1.1-5-g82622bb)


