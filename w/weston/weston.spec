%define ver_major 16.0
%define api_ver_major 16
%define api_ver %api_ver_major
%define clientsdir %_libdir/%name/clients
%define soname 1
%define exec_soname 0

# Weston backend: DRM/KMS
%def_enable backend_drm

# DRM/KMS backend support for VA-API screencasting
%def_enable backend_drm_screencast_vaapi

# Weston backend: headless (testing)
%def_enable backend_headless

# Weston backend: RDP remote screensharing
%def_enable backend_rdp

# PipeWire backend: screencasting via PipeWire
%def_enable backend_pipewire

# Compositor: RDP screen-sharing support (deprecated)
%def_disable screenshare

# Weston backend: Wayland (nested)
%def_enable backend_wayland

# Weston backend: X11 (nested)
%def_enable backend_x11

# VNC remote screensharing
%def_enable backend_vnc

# Default backend when no parent display server detected
# 'auto', 'drm', 'wayland', 'x11', 'fbdev', 'headless'
%define backend_default drm

# Weston renderer: EGL / OpenGL ES 2.x
%def_enable renderer_gl

# Weston renderer: Vulkan
%def_enable renderer_vulkan

# Compositor: support libseat (enabled by default)
%def_enable launcher_libseat

# Xwayland: support for X11 clients inside Weston
%def_enable xwayland

# systemd service plugin: state notify, watchdog, socket activation
%def_enable systemd

# Virtual remote output with GStreamer on DRM backend (deprecated since 16.0.0)
%def_disable remoting

# Virtual remote output with Pipewire on DRM backend (deprecated since 16.0.0)
%def_disable pipewire

# Weston shell UI: traditional desktop
%def_enable shell_desktop

# Weston shell UI: fullscreen/kiosk (deprecated)
%def_disable shell_fullscreen

# Weston shell UI: IVI (automotive)
%def_enable shell_ivi

# Weston shell UI: kiosk (desktop apps)
%def_enable shell_kiosk

# Weston shell UI: Lua (programmable)
%def_enable shell_lua

# Weston desktop shell: default helper client selection
%define desktop_shell_client_default weston-desktop-shell

# Compositor color management: lcms
%def_enable color_management_lcms

# JPEG loading support
%def_enable image_jpeg

# WebP loading support
%def_enable image_webp

# Sample clients: toytoolkit demo programs
%def_enable demo_clients

# Sample clients: simple test programs
%define simple_clients all
# choices: [ 'all', 'damage', 'im', 'egl', 'shm', 'touch', 'dmabuf-v4l', 'dmabuf-egl' ],

# Sample clients: optimize window resize performance
%def_enable resize_pool

# Tests: output JUnit XML results
%def_enable test_junit_xml

# Tests: allow running with GL-renderer
%def_enable test_gl_renderer

# disabled by default
%def_disable doc

# running logind or seatd required
%def_disable check

Name: weston
Version: %ver_major.2
Release: alt2

Summary: Reference compositor for Wayland
Group: Graphical desktop/Other
License: MIT
Url: http://wayland.freedesktop.org/

Vcs: https://gitlab.freedesktop.org/wayland/weston.git
#Source: https://gitlab.freedesktop.org/wayland/weston/-/archive/%version/%name-%version.tar.gz
Source: %name-%version.tar
#Source1: %name.ini
Patch: %name-%version-%release.patch

Requires: lib%name = %EVR
Requires: xkeyboard-config
Requires: xorg-dri-swrast

%define pw_api_ver 0.3
%define pw_ver 0.3
%define gst_api_ver 1.0
%define drm_ver 2.4.130
%define mesa_ver 21.3
%define wl_ver 1.24
%define wp_ver 1.46

BuildRequires(pre): meson rpm-build-xdg %{?_enable_shell_lua:rpm-build-lua}
BuildRequires: gcc-c++
%{?_enable_systemd:BuildRequires(pre): rpm-build-systemd}
%{?_enable_launcher_libseat:BuildRequires: pkgconfig(libseat)}
BuildRequires: libGLES-devel libglvnd-devel
BuildRequires: libdrm-devel >= %drm_ver
BuildRequires: libgbm-devel >= %mesa_ver
BuildRequires: libdisplay-info-devel
BuildRequires: libva-devel
BuildRequires: libwayland-client-devel >= %wl_ver
BuildRequires: libwayland-cursor-devel
BuildRequires: libwayland-egl-devel
BuildRequires: libwayland-server-devel
BuildRequires: wayland-protocols >= %wp_ver
BuildRequires: libpixman-devel
BuildRequires: libcairo-devel
BuildRequires: libpango-devel
BuildRequires: libevdev-devel
BuildRequires: libinput-devel
BuildRequires: libxkbcommon-devel
BuildRequires: libdbus-devel
BuildRequires: libpam0-devel
%{?_enable_renderer_vulkan:BuildRequires: pkgconfig(vulkan) glslang}
%{?_enable_image_jpeg:BuildRequires: libjpeg-devel}
%{?_enable_image_webp:BuildRequires: libwebp-devel}
%{?_enable_color_management_lcms:BuildRequires: liblcms2-devel}
%{?_enable_xwayland:
BuildRequires: xorg-xwayland-devel
BuildRequires: pkgconfig(xcb) pkgconfig(xcb-composite)
BuildRequires: pkgconfig(xcb-shape) pkgconfig(xcb-xfixes) pkgconfig(xcb-cursor)
BuildRequires: pkgconfig(xcursor) pkgconfig(cairo-xcb)}
%{?_enable_backend_rdp:BuildRequires: libfreerdp3-devel}
%{?_enable_backend_x11:BuildRequires: pkgconfig(xcb) pkgconfig(xcb-xkb)}
%{?_enable_backend_pipewire:BuildRequires: pkgconfig(libpipewire-%pw_api_ver) >= %pw_ver}
%{?_enable_remoting:
BuildRequires: pkgconfig(gstreamer-%gst_api_ver) pkgconfig(gstreamer-allocators-%gst_api_ver)
BuildRequires: pkgconfig(gstreamer-app-%gst_api_ver) pkgconfig(gstreamer-video-%gst_api_ver)}
%{?_enable_test_junit_xml:BuildRequires: libxml2-devel}
%{?_enable_check:BuildRequires: xkeyboard-config /%_bindir/Xwayland}
%{?_enable_backend_vnc:BuildRequires: pkgconfig(aml1) libneatvnc-devel >= 1.0.0}
%{?_enable_shell_lua:BuildRequires: lua5.4-devel}

%description
Weston is the reference wayland compositor that can run on KMS, under X11
or under another compositor.

%package -n lib%name
Summary: Weston compositor libraries
Group: System/Libraries

%description -n lib%name
This package contains Weston compositor libraries.

%package -n lib%name-devel
Summary: Development libraries for weston
Group: Development/C
Requires: lib%name = %EVR

%description -n lib%name-devel
Header and Library files for doing development with the weston.

%package -n lib%name-protocols
Summary: Development libraries for weston
Group: Development/C
BuildArch: noarch
Requires: lib%name-devel = %EVR

%description -n lib%name-protocols
Header and Library files for doing development with the weston.

%if_enabled backend_rdp
%package backend-rdp
Summary: Weston compositor: RDP remote screensharing backend
Group: System/Libraries
Requires: lib%name = %EVR

%description backend-rdp
This package contains the RDP remote screensharing backend for Weston.
%endif

%if_enabled backend_vnc
%package backend-vnc
Summary: Weston compositor: VNC remote screensharing backend
Group: System/Libraries
Requires: lib%name = %EVR

%description backend-vnc
This package contains the VNC remote screensharing backend for Weston.
%endif

%package devel
Summary: Development files for weston
Group: Development/C
Requires: %name = %EVR
Requires: lib%name-devel = %EVR

%description devel
Header files for doing development with the weston.

%if_enabled demo_clients
%package demo
Summary: Weston demo clients
Group: Graphical desktop/Other
Requires: %name = %EVR

%description demo
This package contains demo clients for the Weston compositor
(weston-flower, weston-editor, weston-simple-* and so on).
%endif

%package session
Summary: Wayland session desktop file for Weston
Group: Graphical desktop/Other
BuildArch: noarch
Requires: %name = %EVR

%description session
This package contains the Wayland session desktop file for Weston.

%prep
%setup
%patch -p1

%build
%meson \
    --libexecdir=%clientsdir \
    %{subst_enable_meson_bool backend_x11 backend-x11} \
    %{subst_enable_meson_bool renderer_vulkan renderer-vulkan} \
    %{subst_enable_meson_bool backend_rdp backend-rdp} \
    %{subst_enable_meson_bool backend_vnc backend-vnc} \
    %{subst_enable_meson_bool backend_pipewire backend-pipewire} \
    %{subst_enable_meson_bool xwayland xwayland} \
    %{subst_enable_meson_bool shell_ivi shell-ivi} \
    %{subst_enable_meson_bool shell_lua shell-lua} \
    %{subst_enable_meson_bool test_junit_xml test-junit-xml}
%nil
%meson_build -v

%install
%meson_install
mkdir -p -- %buildroot/%_xdgconfigdir/%name
sed \
    -e 's,@clientsdir@,%clientsdir,g' \
    .gear/%name.ini > %buildroot/%_xdgconfigdir/%name/%name.ini

ln -sf %name/libexec_%{name}.so.%exec_soname \
%buildroot%_libdir/libexec_%{name}.so.%exec_soname

%check
%__meson_test

%files
%dir %_xdgconfigdir/%name
%config(noreplace) %_xdgconfigdir/%name/%name.ini
%_bindir/%name
# tools
%_bindir/%name-calibrator
%_bindir/%name-debug
%_bindir/%name-terminal
%_bindir/%name-touch-calibrator
%dir %_libdir/%name
%{?_enable_color_management_colord:%_libdir/%name/cms-colord.so}
%{?_enable_deprecated_color_management_static:%_libdir/%name/cms-static.so}
%{?_enable_shell_desktop:%_libdir/%name/desktop-shell.so}
%{?_enable_shell_ivi:
%_libdir/%name/hmi-controller.so
%_libdir/%name/ivi-shell.so}
%{?_enable_shell_kiosk:%_libdir/%name/kiosk-shell.so}
%{?_enable_shell_lua:%_libdir/%name/lua-shell.so}
%{?_enable_systemd:%_libdir/%name/systemd-notify.so}
# clients
%dir %_libdir/%name/clients
%{?_enable_shell_desktop:%_libdir/%name/clients/%name-desktop-shell}
%{?_enable_shell_ivi:%_libdir/%name/clients/%name-ivi-shell-user-interface}
%{?_enable_shell_lua:%_libdir/%name/clients/shell.lua}
%_libdir/%name/clients/%name-keyboard
%_libdir/%name/clients/%name-simple-im

%_datadir/%name/
%_man1dir/%{name}*
%_man5dir/%{name}*
%_man7dir/%{name}*
%{?_enable_backend_rdp:%exclude %_man7dir/%name-rdp.*}
%{?_enable_backend_vnc:%exclude %_man7dir/%name-vnc.*}

%doc README*

%files devel
%_includedir/%name
%_pkgconfigdir/%name.pc

%files -n lib%name
%_libdir/lib%{name}*.so.*
%dir %_libdir/lib%name-%api_ver
%{?_enable_renderer_gl:%_libdir/lib%name-%api_ver/gl-renderer.so}
%{?_enable_renderer_vulkan:%_libdir/lib%name-%api_ver/vulkan-renderer.so}
%{?_enable_remoting:%_libdir/lib%name-%api_ver/remoting-plugin.so}
%{?_enable_xwayland:%_libdir/lib%name-%api_ver/xwayland.so}
%{?_enable_pipewire:%_libdir/lib%name-%api_ver/pipewire-plugin.so}
%_libdir/%name/libexec_weston.so.*
#  symlink
%_libdir/libexec_%{name}.so.%exec_soname
# backends
%_libdir/lib%name-%api_ver/drm-backend.so
%{?_enable_deprecated_backend_fbdev:%_libdir/lib%name-%api_ver/fbdev-backend.so}
%{?_enable_backend_headless:%_libdir/lib%name-%api_ver/headless-backend.so}
%{?_enable_backend_wayland:%_libdir/lib%name-%api_ver/wayland-backend.so}
%{?_enable_backend_x11:%_libdir/lib%name-%api_ver/x11-backend.so}
%{?_enable_color_management_lcms:%_libdir/lib%name-%api_ver/color-lcms.so}
%{?_enable_backend_pipewire:%_libdir/lib%name-%api_ver/pipewire-backend.so}

%files -n lib%name-devel
%_includedir/lib%name-%api_ver/
%_libdir/lib%{name}*.so
%_libdir/%name/libexec_weston.so
%_pkgconfigdir/lib%{name}*.pc

%files -n lib%name-protocols
%_datadir/lib%name-%api_ver/protocols/
%_datadir/pkgconfig/lib%name-%api_ver-protocols.pc

%if_enabled demo_clients
%files demo
%_bindir/*
%exclude %_bindir/%name
%exclude %_bindir/%name-calibrator
%exclude %_bindir/%name-debug
%exclude %_bindir/%name-terminal
%exclude %_bindir/%name-touch-calibrator
%endif

%if_enabled backend_rdp
%files backend-rdp
%_libdir/lib%name-%api_ver/rdp-backend.so
%_man7dir/%name-rdp.*
%endif

%if_enabled backend_vnc
%files backend-vnc
%_sysconfdir/pam.d/%name-remote-access
%_libdir/lib%name-%api_ver/vnc-backend.so
%_man7dir/%name-vnc.*
%endif

%files session
%dir %_datadir/wayland-sessions
%_datadir/wayland-sessions/%name.desktop

%changelog
* Mon Nov 30 2026 Yuri N. Sedunov <aris@altlinux.org> 16.0.2-alt2
- rdp/vnc backends, demo clients and wayland-sessions file
  split out into subpackages (rdp/vnc man pages included) (ALT #61553)
- dropped obsolete weston-launch leftovers (removed upstream since 11.0.0)
- co-authored with Alice AI :)

* Mon Oct 26 2026 Yuri N. Sedunov <aris@altlinux.org> 16.0.2-alt1
- 16.0.2

* Mon Oct 19 2026 Yuri N. Sedunov <aris@altlinux.org> 16.0.1-alt1
- 16.0.1

* Tue Jul 14 2026 Yuri N. Sedunov <aris@altlinux.org> 16.0.0-alt1
- 16.0.0

* Fri May 22 2026 Yuri N. Sedunov <aris@altlinux.org> 15.0.1-alt2
- adopted to aml/neatvnc-1.0.0

* Fri Apr 24 2026 Yuri N. Sedunov <aris@altlinux.org> 15.0.1-alt1
- 15.0.1

* Thu Feb 19 2026 Yuri N. Sedunov <aris@altlinux.org> 15.0.0-alt1
- 15.0.0

* Tue Jan 13 2026 Yuri N. Sedunov <aris@altlinux.org> 14.0.92-alt1
- 14.0.92

* Mon Dec 22 2025 Yuri N. Sedunov <aris@altlinux.org> 14.0.91-alt1
- 14.0.91

* Sat Apr 26 2025 Yuri N. Sedunov <aris@altlinux.org> 14.0.2-alt1
- 14.0.2

* Thu Dec 19 2024 Yuri N. Sedunov <aris@altlinux.org> 14.0.1-alt1.1
- rebuilt with neatvnc-0.9.2

* Tue Oct 22 2024 Yuri N. Sedunov <aris@altlinux.org> 14.0.1-alt1
- 14.0.1

* Wed Sep 04 2024 Yuri N. Sedunov <aris@altlinux.org> 14.0.0-alt1
- 14.0.0

* Wed Jun 05 2024 Yuri N. Sedunov <aris@altlinux.org> 13.0.3-alt1
- 13.0.3

* Tue Apr 23 2024 Yuri N. Sedunov <aris@altlinux.org> 13.0.1-alt1
- 13.0.1

* Wed Nov 29 2023 Yuri N. Sedunov <aris@altlinux.org> 13.0.0-alt1
- 13.0.0

* Wed Nov 29 2023 Yuri N. Sedunov <aris@altlinux.org> 12.0.3-alt1
- 12.0.3

* Sun Aug 06 2023 Yuri N. Sedunov <aris@altlinux.org> 12.0.2-alt1
- 12.0.2

* Fri May 26 2023 Yuri N. Sedunov <aris@altlinux.org> 12.0.1-alt1
- 12.0.1

* Thu May 18 2023 Yuri N. Sedunov <aris@altlinux.org> 12.0.0-alt1
- 12.0.0

* Wed Dec 14 2022 Yuri N. Sedunov <aris@altlinux.org> 11.0.1-alt1
- 11.0.1

* Tue Jul 26 2022 Yuri N. Sedunov <aris@altlinux.org> 10.0.2-alt1
- 10.0.2

* Fri Jun 24 2022 Yuri N. Sedunov <aris@altlinux.org> 10.0.1-alt1
- 10.0.1

* Wed Mar 09 2022 Yuri N. Sedunov <aris@altlinux.org> 10.0.0-alt2
- enabled deprecated weston launcher for systems without logind

* Tue Mar 08 2022 Yuri N. Sedunov <aris@altlinux.org> 10.0.0-alt1.1
- libexec_weston.so.* private libraries moved to libname package

* Tue Mar 08 2022 Yuri N. Sedunov <aris@altlinux.org> 10.0.0-alt1
- 10.0.0

* Sun Oct 31 2021 Vladimir D. Seleznev <vseleznv@altlinux.org> 9.0.0-alt1.2
- weston-launch: changed perms mode, subject of xgrp group (closes #41205)

* Sun Sep 12 2021 Yuri N. Sedunov <aris@altlinux.org> 9.0.0-alt1.1
- tests/ivi-layout-test-plugin.c: fixed for build with LTO

* Thu Mar 25 2021 Yuri N. Sedunov <aris@altlinux.org> 9.0.0-alt1
- 9.0.0

* Sat Mar 02 2019 Alexey Gladkov <legion@altlinux.ru> 5.0.0-alt1
- Version (5.0.0).

* Thu Jul 05 2018 Alexey Gladkov <legion@altlinux.ru> 4.0.0-alt2
- Add rpm-build-xdg to buildrequires.

* Tue Jun 19 2018 Alexey Gladkov <legion@altlinux.ru> 4.0.0-alt1
- Version (4.0.0).

* Wed Feb 14 2018 Alexey Gladkov <legion@altlinux.ru> 3.0.0-alt1
- Version (3.0.0).

* Tue Feb 14 2017 Alexey Gladkov <legion@altlinux.ru> 1.99.92-alt0.5336153
- New upstream snapshot (1.99.92-6-g5336153).

* Thu Sep 29 2016 Alexey Gladkov <legion@altlinux.ru> 1.12.0-alt1
- Version (1.12.0).

* Thu Aug 25 2016 Alexey Gladkov <legion@altlinux.ru> 1.11.0-alt1
- Version (1.11.0).

* Mon Nov 18 2013 Alexey Gladkov <legion@altlinux.ru> 1.3.1-alt1
- Version (1.3.1).

* Wed Jul 17 2013 Alexey Gladkov <legion@altlinux.ru> 1.2.0-alt2
- Add missing directory.
- Remove unnecessary requires.

* Tue Jul 16 2013 Alexey Gladkov <legion@altlinux.ru> 1.2.0-alt1
- Version (1.2.0).

* Tue Apr 02 2013 Alexey Gladkov <legion@altlinux.ru> 1.0.6-alt1
- Version (1.0.6).

* Wed Mar 06 2013 Alexey Gladkov <legion@altlinux.ru> 1.0.5-alt1
- Version (1.0.5).

* Sat Dec 29 2012 Alexey Gladkov <legion@altlinux.ru> 1.0.3-alt1
- Version (1.0.3).

* Mon Sep 24 2012 Alexey Gladkov <legion@altlinux.ru> 0.95.0-alt1
- First build for sisyphus.

* Sun Jul 22 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 0.89-0.5
- Rebuilt for https://fedoraproject.org/wiki/Fedora_18_Mass_Rebuild

* Tue Jun 05 2012 Adam Jackson <ajax@redhat.com> 0.89-0.4
- Rebuild for new libudev
- Conditional buildreq for libudev-devel

* Wed Apr 25 2012 Richard Hughes <richard@hughsie.com> 0.89-0.3
- New package addressing Fedora package review concerns.

* Tue Apr 24 2012 Richard Hughes <richard@hughsie.com> 0.89-0.2
- Initial package for Fedora package review.

