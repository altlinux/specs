%define _unpackaged_files_terminate_build 1

%def_with check

Name: noctalia
Version: 5.8.0
Release: alt1

Summary: A sleek, customizable desktop shell crafted for Wayland
License: MIT
Group: Graphical desktop/Other

Url: https://docs.noctalia.dev
VCS: https://github.com/noctalia-dev/noctalia

Source: %name-%version.tar
Source2: %name.pam
Patch0: %name-%version-alt.patch

# PACKAGING.md#runtime
Requires: pipewire
Requires: wireplumber
Requires: git-core
# libical 4.0.8 needs zone.tab to resolve calendar TZIDs (ALT #46672).
Requires: tzdata-zonetab-legacy

BuildRequires(pre): rpm-macros-meson
BuildRequires: meson ninja-build gcc-c++
BuildRequires: libpam0-devel
BuildRequires: libstb-devel
BuildRequires: pkgconfig(cairo)
BuildRequires: pkgconfig(cairo-ft)
BuildRequires: pkgconfig(egl)
BuildRequires: pkgconfig(fontconfig)
BuildRequires: pkgconfig(freetype2)
BuildRequires: pkgconfig(gio-2.0)
BuildRequires: pkgconfig(glesv2)
BuildRequires: pkgconfig(glib-2.0)
BuildRequires: pkgconfig(harfbuzz)
BuildRequires: pkgconfig(jemalloc)
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(libical)
BuildRequires: pkgconfig(libjxl)
BuildRequires: pkgconfig(libjxl_threads)
BuildRequires: pkgconfig(libpipewire-0.3)
BuildRequires: pkgconfig(libqalculate)
BuildRequires: pkgconfig(librsvg-2.0)
BuildRequires: pkgconfig(libsecret-1)
BuildRequires: pkgconfig(libsodium)
BuildRequires: pkgconfig(libwebp)
BuildRequires: pkgconfig(libwebpdemux)
BuildRequires: pkgconfig(libxml-2.0)
BuildRequires: pkgconfig(md4c)
BuildRequires: pkgconfig(nlohmann_json)
BuildRequires: pkgconfig(pango)
BuildRequires: pkgconfig(pangocairo)
BuildRequires: pkgconfig(pangoft2)
BuildRequires: pkgconfig(polkit-agent-1)
BuildRequires: pkgconfig(polkit-gobject-1)
BuildRequires: pkgconfig(sdbus-c++)
BuildRequires: pkgconfig(sndfile)
BuildRequires: pkgconfig(tomlplusplus)
BuildRequires: pkgconfig(wayland-client)
BuildRequires: pkgconfig(wayland-egl)
BuildRequires: pkgconfig(wayland-protocols)
BuildRequires: pkgconfig(wayland-scanner)
BuildRequires: pkgconfig(wayland-server)
BuildRequires: pkgconfig(wireplumber-0.5)
BuildRequires: pkgconfig(xkbcommon)

%if_with check
# for tests: polkit_agent and url_open use dbus-run-session
BuildRequires: dbus
# for tests: annotation_raster needs a real "Sans" font
BuildRequires: fonts-ttf-dejavu
BuildRequires: pipewire
BuildRequires: tzdata-zonetab-legacy
%endif

%add_findreq_skiplist %_datadir/noctalia/assets/templates/*/*.sh

%description
Noctalia  is a  native Wayland  desktop shell  for people  who want  a polished,
configurable Linux desktop without stitching  together a separate bar, launcher,
notification daemon, lock screen, wallpaper tool, and settings UI.

It  provides  the shell  layer  around  your  compositor: bars,  widgets,  dock,
launcher,  control  center,  notifications,   wallpaper,  lock  screen,  session
actions, clipboard  history, OSDs,  tray integration,  and desktop  widgets. The
project is built directly on Wayland and OpenGL ES with no Qt or GTK dependency,
so the UI, rendering, configuration, and  IPC model are designed as one cohesive
shell instead of a collection of unrelated panels and scripts.

%prep
%setup
%patch0 -p1

%ifarch %ix86 armh
# libical 3.0 reads only the 32-bit TZif v1 block when time_t is 32-bit,
# and slim tzdata leaves that block empty: every TZID resolves as UTC.
sed -i "/^    'ical_parser',$/d" meson.build
%endif

%build
%meson -Dtests=enabled \
       -Dpam_service=noctalia \
       -Djemalloc=enabled \
       -Db_ndebug=true
%meson_build

%install
%meson_install

%__builddir/noctalia completions bash > noctalia.bash
%__builddir/noctalia completions zsh > _noctalia
%__builddir/noctalia completions fish > noctalia.fish
install -Dm644 noctalia.bash %buildroot%_datadir/bash-completion/completions/noctalia
install -Dm644 _noctalia %buildroot%_datadir/zsh/site-functions/_noctalia
install -Dm644 noctalia.fish %buildroot%_datadir/fish/vendor_completions.d/noctalia.fish

install -Dm644 %__builddir/noctalia.service %buildroot%_userunitdir/noctalia.service
install -Dm640 %SOURCE2 %buildroot%_sysconfdir/pam.d/noctalia

%check
%meson_test

%files
%doc LICENSE README.md
%_bindir/noctalia
%dir %_libexecdir/noctalia
%attr(2711,root,chkpwd) %_libexecdir/noctalia/noctalia-pam-helper
%attr(640,root,chkpwd) %config(noreplace) %_sysconfdir/pam.d/noctalia
%_datadir/noctalia
%_desktopdir/dev.noctalia.Noctalia.desktop
%_desktopdir/dev.noctalia.Noctalia.Annotator.desktop
%_iconsdir/hicolor/scalable/apps/noctalia.svg
%_datadir/bash-completion/completions/noctalia
%_datadir/zsh/site-functions/_noctalia
%_datadir/fish/vendor_completions.d/noctalia.fish
%_userunitdir/noctalia.service

%changelog
* Mon Dec 14 2026 Egor Ignatov <egori@altlinux.org> 5.8.0-alt1
- New version 5.8.0.

* Tue Dec 08 2026 Egor Ignatov <egori@altlinux.org> 5.7.0-alt1
- New version 5.7.0.

* Mon Nov 23 2026 Egor Ignatov <egori@altlinux.org> 5.6.0-alt1
- New version 5.6.0.

* Thu Nov 12 2026 Egor Ignatov <egori@altlinux.org> 5.5.0-alt1
- New version 5.5.0.

* Fri Oct 30 2026 Egor Ignatov <egori@altlinux.org> 5.4.1-alt1
- New version 5.4.1.

* Mon Oct 26 2026 Egor Ignatov <egori@altlinux.org> 5.4.0-alt1
- New version 5.4.0.

* Thu Oct 15 2026 Egor Ignatov <egori@altlinux.org> 5.3.0-alt1
- New version 5.3.0.
- Fix plugin_recommendations test on i586 (x87 float comparison).

* Mon Oct 05 2026 Egor Ignatov <egori@altlinux.org> 5.2.1-alt1
- New version 5.2.1.

* Mon Sep 28 2026 Egor Ignatov <egori@altlinux.org> 5.2.0-alt1
- New version 5.2.0.
- lockscreen: run PAM in a separate setgid chkpwd helper with its own
  "noctalia" PAM service, so pam_tcb can check the password (fixes unlock).

* Thu Sep 17 2026 Egor Ignatov <egori@altlinux.org> 5.1.0-alt1
- First build for ALT.
