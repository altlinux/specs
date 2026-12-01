%def_disable snapshot

%define _name gtk
%define ver_major 4.24
%define api_ver_major 4
%define api_ver %api_ver_major.0
%define binary_ver 4.0.0
%define rdn_name org.gtk.gtk4
%define _libexecdir %_prefix/libexec

%def_enable x11
%def_disable static
%def_enable man
%def_enable introspection
%def_enable gtk_doc
%def_enable colord
# wayland gdk backend
%def_enable wayland
# broadway (HTML5) gdk backend
%def_enable broadway
%def_enable cloudproviders
%def_disable tracker
# enabled by default since 4.13.5
# since 4.16.0 -- default renderer on Wayland
%def_enable vulkan
# media backends
# gstreamer enabled by default
%def_enable gstreamer
# droped in 4.13.7
%def_disable ffmpeg
%def_enable cups
%def_disable accesskit

%def_enable sysprof
%def_enable tests
# fatal: posix_spawn: Resource temporarily unavailable on basalt
%def_disable testsuite
# File box-packing.ltr.nodes does not exist
%def_disable install_tests
%def_disable check

Name: lib%_name%api_ver_major
Version: %ver_major.2
Release: alt2

Summary: The GIMP ToolKit (GTK)
Group: System/Libraries
License: LGPL-2.0-or-later
Url: http://www.gtk.org

Vcs: https://gitlab.gnome.org/GNOME/gtk.git

%if_enabled snapshot
Source: %_name-%version.tar
%else
Source: ftp://ftp.gnome.org/pub/gnome/sources/%_name/%ver_major/%_name-%version.tar.xz
%endif
Source5: gtk4-icon-cache.filetrigger
Patch: gtk+-2.16.5-alt-stop-spam.patch
# https://gitlab.gnome.org/GNOME/gtk/-/work_items/8567
# https://gitlab.gnome.org/GNOME/gtk/-/merge_requests/10780
Patch10: gtk-4.24.2-up-EGL_RENDERABLE_TYPE.patch

%define meson_ver 1.8.0
%define glib_ver 2.90
%define gi_ver 1.84
%define cairo_ver 1.18.2
%define pango_ver 1.58.0
%define atk_ver 2.15.1
%define pixbuf_ver 2.30.0
%define fontconfig_ver 2.2.1-alt2
%define gtk_doc_ver 1.32.1
%define colord_ver 0.1.9
%define cups_ver 2.0
%define wayland_ver 1.24
%define wayland_protocols_ver 1.48
%define xkbcommon_ver 0.2.0
%define epoxy_ver 1.4
%define graphene_ver 1.10
%define cloudproviders_ver 0.2.5
%define vulkan_ver 1.3
%define harfbuzz_ver 8.4.0
%define gst_ver 1.28
%define accesskit_api_ver 0.15

Requires: gtk4-update-icon-cache = %EVR
Requires: at-spi2-core
Requires: icon-theme-adwaita
Requires: iso-codes

%{?_enable_colord:Requires: colord}

BuildRequires(pre): rpm-macros-meson rpm-build-gir rpm-build-xdg
BuildRequires: meson >= %meson_ver gcc-c++ sassc
BuildRequires: glib2-devel >= %glib_ver libgio-devel
BuildRequires: libcairo-devel >= %cairo_ver
BuildRequires: libcairo-gobject-devel >= %cairo_ver
BuildRequires: libpango-devel >= %pango_ver
BuildRequires: libatk-devel >= %atk_ver
BuildRequires: libgdk-pixbuf-devel >= %pixbuf_ver
BuildRequires: libtiff-devel libjpeg-devel
BuildRequires: fontconfig-devel >= %fontconfig_ver
BuildRequires: libepoxy-devel >= %epoxy_ver
BuildRequires: libgraphene-devel >= %graphene_ver
BuildRequires: iso-codes-devel
BuildRequires: libfribidi-devel
BuildRequires: docbook-utils zlib-devel
BuildRequires: pkgconfig(libdrm)
BuildRequires: bash-completion
%if_enabled x11
BuildRequires: libXdamage-devel libX11-devel libXcursor-devel
BuildRequires: libXext-devel libXfixes-devel libXi-devel libXinerama-devel libXrandr-devel
BuildRequires: libXrender-devel libXt-devel
%endif
%{?_enable_gtk_doc:BuildRequires: gi-docgen}
%{?_enable_man:BuildRequires: python3-module-docutils}
%{?_enable_introspection:BuildRequires: gobject-introspection-devel >= %gi_ver libpango-gir-devel libatk-gir-devel >= %atk_ver libgdk-pixbuf-gir-devel libgraphene-gir-devel}
%{?_enable_colord:BuildRequires: libcolord-devel >= %colord_ver}
%{?_enable_wayland:BuildRequires: libwayland-client-devel >= %wayland_ver libwayland-cursor-devel libEGL-devel libwayland-egl-devel libxkbcommon-devel >= %xkbcommon_ver wayland-protocols >= %wayland_protocols_ver}
%{?_enable_cloudproviders:BuildRequires: libcloudproviders-devel >= %cloudproviders_ver}
%{?_enable_tracker:BuildRequires: pkgconfig(tracker-sparql-3.0)}
%{?_enable_vulkan:BuildRequires: /usr/bin/glslc vulkan-devel >= %vulkan_ver}
%{?_enable_cups:BuildRequires: libcups-devel >= %cups_ver}
%{?_enable_accesskit:BuildRequires: pkgconfig(accesskit-c-%accesskit_api_ver)}
# for examples
BuildRequires: libcanberra-gtk3-devel libharfbuzz-devel >= %harfbuzz_ver python3-module-pygobject3
%{?_enable_sysprof:BuildRequires: pkgconfig(sysprof-capture-4)}
%{?_enable_check:BuildRequires: /proc dbus-tools-gui icon-theme-hicolor gnome-icon-theme-symbolic}
# since 3.94.0 for media backends
%{?_enable_gstreamer:BuildRequires: pkgconfig(gstreamer-player-1.0) >= %gst_ver}
%{?_enable_ffmpeg:
BuildRequires: libavfilter-devel libavformat-devel libavdevice-devel
BuildRequires: libavcodec-devel libavutil-devel libswscale-devel libswresample-devel}

%description
GTK is a multi-platform toolkit for creating graphical user interfaces.
Offering a complete set of widgets, GTK is suitable for projects
ranging from small one-off projects to complete application suites.

This package provides GTK%api_ver_major shared libraries.

%package devel
Summary: Development files and tools for GTK%api_ver_major applications
Group: Development/C
Requires: %name = %EVR
Requires: gtk-builder-convert

%description devel
This package contains development files for GTK%api_ver_major. Use this to
build programs that use GTK%api_ver_major.

%package -n gtk4-update-icon-cache
Summary: Icon theme caching utility for GTK
Group: System/Libraries
# last release of gtk-update-icon-cache is 3.24.32
Obsoletes: gtk-update-icon-cache < %version
Provides: gtk-update-icon-cache = %EVR

%description -n gtk4-update-icon-cache
gtk-update-icon-cache creates mmap()able cache files for icon themes.
GTK can use the cache files created by gtk-update-icon-cache to avoid
a lot of system call and disk seek overhead when the application starts.

%package -n gtk4-demo
Summary: GTK+ widgets demonstration program
Group: Development/GNOME and GTK+
Requires: %name = %EVR

%description -n gtk4-demo
GTK+ is a multi-platform toolkit for creating graphical user interfaces.
This package contains a program, along with its source code, that
demonstrates GTK%api_ver_major variety of all its widgets.

%package -n %name-devel-doc
Summary: Development documentation for GTK%api_ver_major
Group: Development/Documentation
Conflicts: %name < %version, %name > %version
BuildArch: noarch

%description -n %name-devel-doc
GTK+ is a multi-platform toolkit for creating graphical user interfaces.
This package contains documentation needed for developing GTK+ applications.

%package -n %name-devel-doc-examples
Summary: Examples for developing applications which will use GTK%api_ver_major
Group: Development/GNOME and GTK+
Conflicts: %name < %version-%release
BuildArch: noarch

%description -n %name-devel-doc-examples
GTK+ is a multi-platform toolkit for creating graphical user interfaces.
This package contains sources for example programs.

%package -n %name-devel-static
Summary: Static libraries for GTK+ (GIMP ToolKit) applications
Group: Development/GNOME and GTK+
Requires: %name = %EVR

%description -n %name-devel-static
GTK+ is a multi-platform toolkit for creating graphical user interfaces.
This package contains the static libraries for GTK%api_ver_major.

%package gir
Summary: GObject introspection data for the GTK+ library
Group: System/Libraries
Requires: %name = %EVR

%description gir
GObject introspection data for the GTK%api_ver_major library

%package gir-devel
Summary: GObject introspection devel data for the GTK%api_ver_major library
Group: System/Libraries
BuildArch: noarch
Requires: %name-gir = %EVR
Requires: %name-devel = %EVR

%description gir-devel
GObject introspection devel data for the GTK+ library

This package contains development documentation for GAIL.

%package tests
Summary: Tests for the GTK%api_ver_major packages
Group: Development/Other
Requires: %name = %EVR

%description tests
This package provides tests programs that can be used to verify
the functionality of the installed GTK+3 packages.


%define fulllibpath %_libdir/gtk-%api_ver/%binary_ver

%prep
%setup -n %_name-%version
%patch -p1
%patch10 -p1

%build
%ifarch %e2k
%add_optflags -mno-sse4.2
%endif
%ifarch %ix86
%add_optflags -Wno-int-conversion
%endif
%meson \
    %{subst_enable_meson_bool x11 x11-backend} \
    %{subst_enable_meson_bool wayland wayland-backend} \
    %{subst_enable_meson_bool broadway broadway-backend} \
    %{subst_enable_meson_feature cloudproviders cloudproviders} \
    %{subst_enable_meson_feature tracker tracker} \
    %{subst_enable_meson_feature introspection introspection} \
    %{subst_enable_meson_bool gtk_doc documentation} \
    %{subst_enable_meson_bool man man-pages} \
    %{subst_enable_meson_feature colord colord} \
    %{subst_enable_meson_feature sysprof sysprof} \
    %{subst_enable_meson_bool tests build-tests} \
    %{subst_enable_meson_bool testsuite build-testsuite} \
    %{subst_enable_meson_feature vulkan vulkan} \
    %{subst_enable_meson_feature gstreamer media-gstreamer} \
    %{subst_enable_meson_feature cups print-cups} \
    %{subst_enable_meson_feature accesskit accesskit}
%nil
%meson_build

%install
%meson_install
install -d %buildroot{%_sysconfdir/gtk-%api_ver,%_libdir/gtk-%api_ver/%binary_ver/engines}

# posttransfiletrigger for update icons cache
install -pD -m755 {%_sourcedir,%buildroot%_rpmlibdir}/gtk4-icon-cache.filetrigger
# backward compatibility symlink
ln -s gtk4-update-icon-cache %buildroot%_bindir/gtk-update-icon-cache

# The license
ln -sf %_licensedir/LGPL-2.0-or-later COPYING

%find_lang --output=gtk40.lang gtk40 gtk40-properties

bzip2 -9kf NEWS

mkdir %buildroot%_libdir/gtk-%api_ver/modules

# examples
mkdir -p %buildroot/%_docdir/%name-devel-%version/examples
cp -r examples/* %buildroot/%_docdir/%name-devel-%version/examples/

%check
%__meson_test

%files -f gtk40.lang
%{?_enable_broadway:%_bindir/gtk4-broadwayd}
%_bindir/gtk4-query-settings
%_bindir/gtk4-launch
#%_bindir/gtk4-encode-symbolic-svg
%_libdir/libgtk-4.so.*
%dir %_libdir/gtk-%api_ver/modules
%dir %fulllibpath
%dir %fulllibpath/engines
%{?_enable_ffmpeg:%fulllibpath/media/libmedia-ffmpeg.so}
%dir %_datadir/gtk-%api_ver/
%_datadir/gtk-%api_ver/emoji/
%dir %_sysconfdir/gtk-%api_ver
%if_enabled man
%{?_enable_broadway:%_man1dir/gtk4-broadwayd.1.*}
%_man1dir/gtk4-query-settings.1.*
%_man1dir/gtk4-launch.*
#%_man1dir/gtk4-encode-symbolic-svg.1.*
%endif

%_datadir/glib-2.0/schemas/%rdn_name.Settings.ColorChooser.gschema.xml
%_datadir/glib-2.0/schemas/%rdn_name.Settings.Debug.gschema.xml
%_datadir/glib-2.0/schemas/%rdn_name.Settings.EmojiChooser.gschema.xml
%_datadir/glib-2.0/schemas/%rdn_name.Settings.FileChooser.gschema.xml
%_datadir/glib-2.0/schemas/%rdn_name.Inspector.gschema.xml

%_xdgmimedir/packages/gtk-mime.xml

%doc --no-dereference COPYING
%doc AUTHORS NEWS.bz2 README.md

%files devel
%_bindir/gtk4-builder-tool
%_bindir/gtk4-image-tool
%_bindir/gtk4-path-tool
%_bindir/gtk4-rendernode-tool
%_includedir/gtk-%api_ver/
%_libdir/libgtk-%api_ver_major.so
%_pkgconfigdir/gtk%api_ver_major.pc
%_pkgconfigdir/gtk%api_ver_major-x11.pc
%_pkgconfigdir/gtk%api_ver_major-unix-print.pc
%_pkgconfigdir/gtk%api_ver_major-atspi.pc
%_datadir/gtk-%api_ver/gtk%{api_ver_major}builder.rng
%_datadir/gettext/its/gtk%{api_ver_major}builder.its
%_datadir/gettext/its/gtk%{api_ver_major}builder.loc
%_datadir/gtk-%api_ver/valgrind/
%{?_enable_man:%_man1dir/gtk%{api_ver_major}-builder-tool.1*
%_man1dir/gtk4-image-tool.1*
%_man1dir/gtk4-path-tool.1*
%_man1dir/gtk4-rendernode-tool.1*}
%_datadir/bash-completion/completions/gtk4-builder-tool
%_datadir/bash-completion/completions/gtk4-image-tool
%_datadir/bash-completion/completions/gtk4-path-tool
%_datadir/bash-completion/completions/gtk4-rendernode-tool

%if_enabled wayland
%_pkgconfigdir/gtk%api_ver_major-wayland.pc
%endif

%if_enabled broadway
%_pkgconfigdir/gtk%api_ver_major-broadway.pc
%endif

%files -n gtk4-update-icon-cache
%_bindir/gtk4-update-icon-cache
# compatibility symlink
%_bindir/gtk-update-icon-cache
%_man1dir/gtk4-update-icon-cache*
%_rpmlibdir/gtk4-icon-cache.filetrigger

%files -n gtk4-demo
%_desktopdir/org.gtk.Demo4.desktop
%_desktopdir/%rdn_name.NodeEditor.desktop
#%_desktopdir/org.gtk.Shaper.desktop
%_desktopdir/org.gtk.WidgetFactory4.desktop
%_desktopdir/org.gtk.PrintEditor4.desktop
%_bindir/gtk4-demo
%_bindir/gtk4-demo-application
#%_bindir/gtk4-icon-editor
%_bindir/gtk4-widget-factory
%_bindir/gtk4-node-editor
%_bindir/gtk4-print-editor
%_datadir/glib-2.0/schemas/org.gtk.Demo4.gschema.xml
%_iconsdir/hicolor/scalable/apps/org.gtk.Demo4.svg
%_iconsdir/hicolor/scalable/apps/org.gtk.PrintEditor4*.svg
%_iconsdir/hicolor/scalable/apps/org.gtk.WidgetFactory4.svg
%_iconsdir/hicolor/symbolic/apps/org.gtk.Demo4-symbolic.svg
%_iconsdir/hicolor/symbolic/apps/org.gtk.PrintEditor4-symbolic.svg
%_iconsdir/hicolor/symbolic/apps/org.gtk.WidgetFactory4-symbolic.svg
%_iconsdir/hicolor/*/*/%rdn_name.NodeEditor*.svg
#%_iconsdir/hicolor/scalable/apps/org.gtk.Shaper*.svg
#%_iconsdir/hicolor/symbolic/apps/org.gtk.Shaper-symbolic.svg

%_datadir/metainfo/org.gtk.Demo4.appdata.xml
%_datadir/metainfo/org.gtk.PrintEditor4.appdata.xml
%_datadir/metainfo/org.gtk.WidgetFactory4.appdata.xml
%_datadir/metainfo/%rdn_name.NodeEditor.appdata.xml

%if_enabled man
%_man1dir/gtk4-demo.1.*
%_man1dir/gtk4-demo-application.1.*
%_man1dir/gtk4-widget-factory.1.*
%_man1dir/gtk4-node-editor.1*
%endif

%_datadir/bash-completion/completions/gtk4-demo
%_datadir/bash-completion/completions/gtk4-node-editor
%_datadir/bash-completion/completions/gtk4-print-editor
%_datadir/bash-completion/completions/gtk4-widget-factory

%if_enabled gtk_doc
%files devel-doc
%_datadir/doc/gdk4/
%_datadir/doc/gdk4-wayland/
%_datadir/doc/gdk4-x11/
%_datadir/doc/gsk4/
%_datadir/doc/gtk4/
%endif

%files devel-doc-examples
%doc %_docdir/%name-devel-%version/examples

%if_enabled static
%files -n %name-devel-static
%_libdir/*.a
%fulllibpath/*/*.a
%endif

%if_enabled introspection
%files gir
%_typelibdir/*

%files gir-devel
%_girdir/*
%endif

%if_enabled install_tests
%files tests
%_libexecdir/installed-tests/gtk-%api_ver/
%_datadir/installed-tests/gtk-%api_ver/
%endif


%changelog
* Tue Dec 1 2026 Yuri N. Sedunov <aris@altlinux.org> 4.24.2-alt2
- fixed https://gitlab.gnome.org/GNOME/gtk/-/work_items/8567

* Mon Nov 23 2026 Yuri N. Sedunov <aris@altlinux.org> 4.24.2-alt1
- 4.24.2

* Fri Oct 02 2026 Yuri N. Sedunov <aris@altlinux.org> 4.24.1-alt1
- 4.24.1

* Sat Sep 12 2026 Yuri N. Sedunov <aris@altlinux.org> 4.24.0-alt1
- 4.24.0

* Fri Sep 11 2026 Yuri N. Sedunov <aris@altlinux.org> 4.22.5-alt1
- 4.22.5

* Thu Apr 30 2026 Yuri N. Sedunov <aris@altlinux.org> 4.22.4-alt1
- 4.22.4

* Sun Apr 19 2026 Yuri N. Sedunov <aris@altlinux.org> 4.22.3-alt1
- 4.22.3

* Wed Apr 01 2026 Yuri N. Sedunov <aris@altlinux.org> 4.22.2-alt1
- 4.22.2

* Fri Mar 13 2026 Yuri N. Sedunov <aris@altlinux.org> 4.22.1-alt1
- 4.22.1

* Sat Mar 07 2026 Yuri N. Sedunov <aris@altlinux.org> 4.22.0-alt1
- 4.22.0

* Thu Nov 20 2025 Yuri N. Sedunov <aris@altlinux.org> 4.20.3-alt1
- 4.20.3

* Tue Sep 30 2025 Yuri N. Sedunov <aris@altlinux.org> 4.20.2-alt1
- 4.20.2

* Tue Sep 09 2025 Yuri N. Sedunov <aris@altlinux.org> 4.20.1-alt1
- 4.20.1

* Tue Jun 10 2025 Yuri N. Sedunov <aris@altlinux.org> 4.18.6-alt1
- 4.18.6

* Sun May 04 2025 Yuri N. Sedunov <aris@altlinux.org> 4.18.5-alt1
- 4.18.5

* Mon Apr 07 2025 Yuri N. Sedunov <aris@altlinux.org> 4.18.4-alt1
- 4.18.4

* Sat Mar 29 2025 Yuri N. Sedunov <aris@altlinux.org> 4.18.3-alt1
- 4.18.3

* Mon Mar 17 2025 Yuri N. Sedunov <aris@altlinux.org> 4.18.2-alt1
- 4.18.2

* Sat Mar 15 2025 Yuri N. Sedunov <aris@altlinux.org> 4.18.1-alt1
- 4.18.1

* Sat Jan 04 2025 Yuri N. Sedunov <aris@altlinux.org> 4.16.12-alt1
- 4.16.12

* Sun Nov 24 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.7-alt1
- 4.16.7

* Thu Nov 21 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.6-alt1
- 4.16.6

* Sun Nov 03 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.5-alt1
- 4.16.5

* Fri Nov 01 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.4-alt1
- 4.16.4

* Sat Oct 05 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.3-alt1
- 4.16.3
- gtk4-icon-cache.filetrigger: don't include image data in the cache
  if /etc/gtk-4.0/gtk4-update-icon-cache-no-include-image-data exists
  (ALT #50313)

* Tue Sep 24 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.2-alt1
- 4.16.2

* Fri Sep 13 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.1-alt1
- 4.16.1

* Sat Sep 07 2024 Yuri N. Sedunov <aris@altlinux.org> 4.16.0-alt1
- 4.16.0

* Fri Aug 16 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.5-alt1
- 4.14.5

* Fri May 03 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.4-alt1
- 4.14.4

* Fri Apr 19 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.3-alt1
- 4.14.3

* Wed Apr 03 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.2-alt1
- 4.14.2

* Wed Mar 27 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.1-alt1.1
- E2K: disabled sse-4.2

* Sun Mar 17 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.1-alt1
- 4.14.1

* Tue Mar 12 2024 Yuri N. Sedunov <aris@altlinux.org> 4.14.0-alt1
- 4.14.0

* Thu Jan 18 2024 Yuri N. Sedunov <aris@altlinux.org> 4.12.5-alt1
- 4.12.5

* Sat Nov 18 2023 Yuri N. Sedunov <aris@altlinux.org> 4.12.4-alt1
- 4.12.4

* Thu Sep 28 2023 Yuri N. Sedunov <aris@altlinux.org> 4.12.3-alt1
- 4.12.3

* Thu Sep 21 2023 Yuri N. Sedunov <aris@altlinux.org> 4.12.2-alt1
- 4.12.2

* Thu Sep 07 2023 Yuri N. Sedunov <aris@altlinux.org> 4.12.1-alt1
- 4.12.1

* Thu Sep 07 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.5-alt1.1
- disabled experimental ffmpeg media backend incompatible with 6.0
  (https://gitlab.gnome.org/GNOME/gtk/-/issues/5581)

* Sat Aug 05 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.5-alt1
- 4.10.5

* Mon Jun 05 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.4-alt1
- 4.10.4

* Tue May 02 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.3-alt2
- updated to 4.10.3-10-gd2490c30b1 (fixed ALT #45946)

* Sat Apr 22 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.3-alt1
- 4.10.3

* Tue Mar 14 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.1-alt1
- 4.10.1

* Tue Mar 07 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.0-alt2
- fixed by upstream https://gitlab.gnome.org/GNOME/gtk/-/issues/5644

* Sun Mar 05 2023 Yuri N. Sedunov <aris@altlinux.org> 4.10.0-alt1
- 4.10.0

* Fri Dec 23 2022 Yuri N. Sedunov <aris@altlinux.org> 4.8.3-alt1
- 4.8.3

* Mon Oct 24 2022 Yuri N. Sedunov <aris@altlinux.org> 4.8.2-alt1
- 4.8.2

* Wed Sep 21 2022 Yuri N. Sedunov <aris@altlinux.org> 4.8.1-alt1
- 4.8.1

* Tue Sep 06 2022 Yuri N. Sedunov <aris@altlinux.org> 4.8.0-alt1
- 4.8.0

* Wed Aug 17 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.7-alt1
- 4.6.7

* Sun Jul 03 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.6-alt1
- 4.6.6

* Tue May 31 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.5-alt1
- 4.6.5

* Fri May 13 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.4-alt1
- 4.6.4

* Sat Apr 23 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.3-alt1
- 4.6.3

* Mon Mar 28 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.2-alt2
- new gtk4-update-icon-cache subpackage obsoletes/provides
  gtk-update-icon-cache from libgtk+3

* Sat Mar 19 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.2-alt1
- 4.6.2

* Fri Mar 04 2022 Yuri N. Sedunov <aris@altlinux.org> 4.6.1-alt1
- 4.6.1

* Sun Feb 27 2022 Yuri N. Sedunov <aris@altlinux.org> 4.4.2-alt1
- 4.4.2

* Mon Nov 22 2021 Yuri N. Sedunov <aris@altlinux.org> 4.4.1-alt2
- updated to 4.4.1-14-gb3840c6a0d

* Mon Nov 01 2021 Yuri N. Sedunov <aris@altlinux.org> 4.4.1-alt1
- 4.4.1

* Mon Nov 01 2021 Yuri N. Sedunov <aris@altlinux.org> 4.4.0-alt1.1
- updated BR for "gtk_doc"

* Mon Aug 23 2021 Yuri N. Sedunov <aris@altlinux.org> 4.4.0-alt1
- 4.4.0

* Tue May 04 2021 Yuri N. Sedunov <aris@altlinux.org> 4.2.1-alt1
- 4.2.1

* Thu Apr 08 2021 Yuri N. Sedunov <aris@altlinux.org> 4.2.0-alt1
- 4.2.0

* Mon Mar 15 2021 Yuri N. Sedunov <aris@altlinux.org> 4.1.2-alt1
- 4.1.2-5-g3daad8fe87

* Wed Feb 24 2021 Yuri N. Sedunov <aris@altlinux.org> 4.1.1-alt1
- 4.1.1

* Sun Jan 31 2021 Yuri N. Sedunov <aris@altlinux.org> 4.1.0-alt1
- 4.1.0

* Tue Jan 19 2021 Yuri N. Sedunov <aris@altlinux.org> 4.0.2-alt1
- 4.0.2

* Sat Jan 09 2021 Yuri N. Sedunov <aris@altlinux.org> 4.0.1-alt1
- 4.0.1

* Wed Dec 16 2020 Yuri N. Sedunov <aris@altlinux.org> 4.0.0-alt1
- 4.0.0

* Tue Dec 08 2020 Yuri N. Sedunov <aris@altlinux.org> 3.99.5-alt1
- 3.99.5

* Thu Nov 05 2020 Yuri N. Sedunov <aris@altlinux.org> 3.99.4-alt1
- 3.99.4

* Thu Sep 03 2020 Yuri N. Sedunov <aris@altlinux.org> 3.99.1-alt1
- 3.99.1

* Fri Jul 31 2020 Yuri N. Sedunov <aris@altlinux.org> 3.99.0-alt1
- 3.99.0

* Sat May 30 2020 Yuri N. Sedunov <aris@altlinux.org> 3.98.4-alt1
- 3.98.4

* Tue Apr 21 2020 Yuri N. Sedunov <aris@altlinux.org> 3.98.3-alt1
- 3.98.3

* Wed Apr 01 2020 Yuri N. Sedunov <aris@altlinux.org> 3.98.2-alt1
- 3.98.2

* Sun Mar 22 2020 Yuri N. Sedunov <aris@altlinux.org> 3.98.1-alt1
- 3.98.1

* Tue Feb 11 2020 Yuri N. Sedunov <aris@altlinux.org> 3.98.0-alt1
- 3.98.0

* Tue May 14 2019 Yuri N. Sedunov <aris@altlinux.org> 3.96.0-alt1
- 3.96.0

* Tue Jun 26 2018 Yuri N. Sedunov <aris@altlinux.org> 3.94.0-alt1
- 3.94.0

* Wed Dec 27 2017 Yuri N. Sedunov <aris@altlinux.org> 3.93.0-alt1
- 3.93.0

* Thu Oct 19 2017 Yuri N. Sedunov <aris@altlinux.org> 3.92.1-alt1
- 3.92.1

* Fri Aug 25 2017 Yuri N. Sedunov <aris@altlinux.org> 3.91.2-alt1
- 3.91.2

* Thu Jun 08 2017 Yuri N. Sedunov <aris@altlinux.org> 3.90.0-alt2
- rebuilt for new vulkan release (ALT #33536)

* Fri Mar 31 2017 Yuri N. Sedunov <aris@altlinux.org> 3.90.0-alt1
- 3.90.0

* Tue Jan 24 2017 Yuri N. Sedunov <aris@altlinux.org> 3.89.3-alt1
- 3.89.3

* Wed Dec 28 2016 Yuri N. Sedunov <aris@altlinux.org> 3.89.2-alt1.1
- rebuilt with vulkan support

* Wed Dec 21 2016 Yuri N. Sedunov <aris@altlinux.org> 3.89.2-alt1
- 3.89.2

* Tue Nov 22 2016 Yuri N. Sedunov <aris@altlinux.org> 3.89.1-alt1
- first build for Sisyphus

