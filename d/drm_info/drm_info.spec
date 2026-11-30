%def_enable snapshot
%def_enable man

Name: drm_info
Version: 2.11.0
Release: alt1

Summary: Small utility to dump info about DRM devices
License: MIT
Group: System/Kernel and hardware
Url: https://gitlab.freedesktop.org/emersion/drm_info

Vcs: https://gitlab.freedesktop.org/emersion/drm_info.git

%if_disabled snapshot
Source: https://gitlab.freedesktop.org/emersion/drm_info/-/releases/v%version/downloads/%name-%version.tar.gz
%else
Source: %name-%version.tar
%endif

%define drm_ver 2.4.134

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson libdrm-devel >= %drm_ver
BuildRequires: pkgconfig(json-c) >= 0.14 libpci-devel
%{?_enable_man:BuildRequires: scdoc}

%description
%summary

%prep
%setup

%build
%meson \
%{?_disable_man:-Dman-pages=disabled}
%nil
%meson_build

%install
%meson_install

%check
%__meson_test

%files
%_bindir/%name
%{?_enable_man:%_man1dir/*}
%doc README*

%changelog
* Mon Nov 30 2026 Yuri N. Sedunov <aris@altlinux.org> 2.11.0-alt1
- 2.11.0

* Thu Jun 04 2026 Yuri N. Sedunov <aris@altlinux.org> 2.10.0-alt1
- 2.10.0

* Mon Nov 17 2025 Yuri N. Sedunov <aris@altlinux.org> 2.9.0-alt1
- 2.9.0

* Tue Jun 10 2025 Yuri N. Sedunov <aris@altlinux.org> 2.8.0-alt1
- 2.8.0

* Wed Jul 31 2024 Yuri N. Sedunov <aris@altlinux.org> 2.7.0-alt1
- 2.7.0

* Wed Oct 11 2023 Yuri N. Sedunov <aris@altlinux.org> 2.6.0-alt1
- 2.6.0

* Mon May 29 2023 Yuri N. Sedunov <aris@altlinux.org> 2.5.0-alt1
- first build for Sisyphus (v2.5.0-3-gc18976c)



